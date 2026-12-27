#!/usr/bin/env python3
"""True CTC forced alignment anchors (MMS_FA), replacing Whisper timing.

User verdict 2026-12-25: per-syllable/per-word sync was NOT done --
Whisper word times (~100-150ms class, silence-bleed) plus envelope-
guessed intra-word syllable onsets are not per-syllable sync. This
module does the real thing:

  transcript (known lyrics) + audio -> wav2vec2/MMS_FA CTC emissions
  (ONNX int8, CPU, onnxruntime) -> Viterbi forced alignment of the
  exact character sequence -> every character gets a frame span ->
  word spans and SYLLABLE onsets are read off the aligned character
  spans. No proportional guessing, no envelope refinement: a
  syllable onset is the start frame of its first aligned character.

Model: onnx-community/mms-300m-1130-forced-aligner-ONNX (MMS_FA,
MahmoudAshraf/mms-300m-1130-forced-aligner), CC-BY-NC-4.0.
Link-depot only: download locally, never commit (gitignored *.onnx).
  mkdir -p ~/workspace/models/mms-fa/onnx
  base=https://huggingface.co/onnx-community/mms-300m-1130-forced-aligner-ONNX/resolve/main
  curl -fsSL -o ~/workspace/models/mms-fa/onnx/model_int8.onnx $base/onnx/model_int8.onnx
  curl -fsSL -o ~/workspace/models/mms-fa/vocab.json $base/vocab.json
Override location with --fa-model DIR or $WUBU_MMS_FA_DIR.
Frame shift 320 samples @16kHz = 20ms (wav2vec2 conv stride).
"""
import json, math, os, re, sys
from pathlib import Path

import numpy as np

BLANK = 0
WORD_SEP = 2  # </s> in this model's vocab; verified by greedy decode
FRAME_S = 0.020
DEFAULT_DIRS = [os.environ.get("WUBU_MMS_FA_DIR"),
                str(Path.home() / "workspace/models/mms-fa"),
                str(Path(__file__).resolve().parents[2] / "models/mms-fa")]


def find_model(model_dir=None):
    for d in [model_dir] + DEFAULT_DIRS:
        if d and (Path(d) / "onnx/model_int8.onnx").is_file() \
                and (Path(d) / "vocab.json").is_file():
            return Path(d)
    raise SystemExit(
        "MMS_FA model not found. Download (link-depot, local only):\n"
        "  mkdir -p ~/workspace/models/mms-fa/onnx\n"
        "  base=https://huggingface.co/onnx-community/"
        "mms-300m-1130-forced-aligner-ONNX/resolve/main\n"
        "  curl -fsSL -o ~/workspace/models/mms-fa/onnx/model_int8.onnx"
        " $base/onnx/model_int8.onnx\n"
        "  curl -fsSL -o ~/workspace/models/mms-fa/vocab.json"
        " $base/vocab.json\n"
        "or pass --fa-model DIR / set $WUBU_MMS_FA_DIR, "
        "or use legacy --aligner whisper.")


_SESSION = {}


def emissions(x, sr, model_dir=None):
    """CTC log-probs (frames x vocab) for mono audio x at sr=16000."""
    if sr != 16000:
        raise ValueError(f"forced_align: need 16kHz audio, got {sr}")
    d = find_model(model_dir)
    sess = _SESSION.get(str(d))
    if sess is None:
        import onnxruntime as ort
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = 2
        opts.inter_op_num_threads = 1
        sess = ort.InferenceSession(
            str(d / "onnx/model_int8.onnx"), opts,
            providers=["CPUExecutionProvider"])
        _SESSION[str(d)] = sess
    x = np.asarray(x, dtype=np.float64)
    # Wav2Vec2FeatureExtractor do_normalize: zero mean, unit variance
    x = (x - x.mean()) / math.sqrt(x.var() + 1e-7)
    inp = sess.get_inputs()[0].name
    feeds = {inp: x.astype(np.float32)[None, :]}
    for i in sess.get_inputs()[1:]:
        if "attention" in i.name:
            feeds[i.name] = np.ones((1, len(x)), dtype=np.int64)
    logits = sess.run(None, feeds)[0][0].astype(np.float64)
    m = logits.max(1, keepdims=True)
    logp = logits - m - np.log(np.exp(logits - m).sum(1, keepdims=True))
    return logp


def load_vocab(model_dir=None):
    d = find_model(model_dir)
    return json.loads((d / "vocab.json").read_text())


def normalize_word(w):
    return re.sub(r"[^a-z']", "", w.lower()).strip("'")


def transcript_tokens(words, vocab):
    """[(token_id, word_idx, char_idx_in_word)] with WORD_SEP between
    words. Characters outside vocab are dropped loudly by caller via
    the returned dropped list."""
    toks, dropped = [], []
    for wi, w in enumerate(words):
        nw = normalize_word(w)
        if wi and toks:
            toks.append((WORD_SEP, wi - 1, -1))
        for ci, c in enumerate(nw):
            if c in vocab:
                toks.append((vocab[c], wi, ci))
            else:
                dropped.append(c)
    return toks, dropped


def _trellis_emit(logp, states, token_windows, window_weight,
                  blank_penalty, allowed_frames,
                  intra_blank_penalty=0.0, token_group_idx=None,
                  penalty_exempt_groups=None):
    T = len(logp)
    emit = logp[:, states].copy()               # T x S
    if blank_penalty:
        emit[:, 0::2] -= blank_penalty
    if intra_blank_penalty and token_group_idx is not None:
        # Blank BETWEEN two characters of the same word pays per
        # frame; inter-word blank (breath/gap) stays free. A sung
        # word's characters are contiguous -- the sustain after a
        # character belongs to that character, not to a blank run
        # that lets the next character drift onto a backing-vocal
        # repetition. Measured 2026-12-26 on the 10 failing
        # MV-22/MV-24 scenes (cached splice inputs, frozen solver):
        # 0.07/frame song-side took nucleus sum 2101->1877ms
        # (S13 171->17, S14 250->172, S05 228->177); >=0.15
        # over-constrains (S12 148->383). Global blank_penalty
        # measured NO effect at any value -- selectivity is the
        # mechanism. token_group_idx: group id per token,
        # -1 for the word separator.
        for k in range(len(token_group_idx) - 1):
            if token_group_idx[k] >= 0 \
                    and token_group_idx[k] == token_group_idx[k + 1] \
                    and not (penalty_exempt_groups
                             and token_group_idx[k]
                             in penalty_exempt_groups):
                emit[:, 2 * k + 2] -= intra_blank_penalty
    if allowed_frames is not None:
        # hard scene bounds: context pad is emission context only,
        # stated words may not land in neighbouring scenes
        lo_f, hi_f = allowed_frames
        frames = np.arange(emit.shape[0])
        outside = (frames < lo_f) | (frames > hi_f)
        emit[outside, 1::2] -= 1e6
    if token_windows:
        frames = np.arange(T)
        for k, win in enumerate(token_windows):
            if win is None:
                continue
            lo, hi = win
            dist = np.maximum(lo - frames, 0) \
                + np.maximum(frames - hi, 0)
            emit[:, 2 * k + 1] -= window_weight * dist
    return emit


def _allow_skip(states):
    allow = np.zeros(len(states), dtype=bool)
    for s in range(2, len(states)):
        # skip (s-2 -> s) only into a token state whose label
        # differs from the token two states back (CTC rule)
        allow[s] = states[s] != BLANK and states[s] != states[s - 2]
    return allow


def _viterbi_path(emit, states):
    T, S = emit.shape
    NEG = -1e18
    allow_skip = _allow_skip(states)
    alpha = np.full((T, S), NEG)
    back = np.zeros((T, S), dtype=np.int8)      # 0 stay 1 prev 2 skip
    alpha[0, 0] = emit[0, 0]
    if S > 1:
        alpha[0, 1] = emit[0, 1]
    for t in range(1, T):
        prev = alpha[t - 1]
        cand = np.stack([prev,
                         np.concatenate([[NEG], prev[:-1]]),
                         np.concatenate([[NEG, NEG], prev[:-2]])])
        cand[2, ~allow_skip] = NEG
        back[t] = np.argmax(cand, axis=0)
        alpha[t] = cand.max(axis=0) + emit[t]
    # end in last blank or last token
    s = S - 1 if alpha[T - 1, S - 1] >= alpha[T - 1, S - 2] else S - 2
    path = np.empty(T, dtype=int)
    for t in range(T - 1, -1, -1):
        path[t] = s
        s = s - int(back[t, s]) if t else s
    return path


def _posterior(emit, states):
    """Forward-backward state posteriors (T x S) under the same
    emission priors as the Viterbi trellis."""
    T, S = emit.shape
    NEG = -1e18
    allow_skip = _allow_skip(states)

    def lse(a, axis=0):
        m = np.max(a, axis=axis, keepdims=True)
        m = np.where(np.isfinite(m), m, 0.0)
        return np.squeeze(
            m + np.log(np.sum(np.exp(a - m), axis=axis, keepdims=True)),
            axis=axis)

    alpha = np.full((T, S), NEG)
    alpha[0, 0] = emit[0, 0]
    if S > 1:
        alpha[0, 1] = emit[0, 1]
    for t in range(1, T):
        prev = alpha[t - 1]
        cand = np.stack([prev,
                         np.concatenate([[NEG], prev[:-1]]),
                         np.concatenate([[NEG, NEG], prev[:-2]])])
        cand[2, ~allow_skip] = NEG
        alpha[t] = lse(cand) + emit[t]
    beta = np.full((T, S), NEG)
    beta[T - 1, S - 1] = 0.0
    beta[T - 1, S - 2] = 0.0
    skip_ok = np.concatenate([allow_skip[2:], [False, False]])
    for t in range(T - 2, -1, -1):
        nxt = beta[t + 1] + emit[t + 1]
        cand = np.stack([nxt,
                         np.concatenate([nxt[1:], [NEG]]),
                         np.concatenate([nxt[2:], [NEG, NEG]])])
        cand[2, ~skip_ok] = NEG
        beta[t] = lse(cand)
    logpost = alpha + beta
    logpost -= lse(logpost, axis=1)[:, None]
    return np.exp(logpost)


def ctc_viterbi(logp, token_ids, token_windows=None,
                window_weight=0.08, blank_penalty=0.0,
                allowed_frames=None, intra_blank_penalty=0.0,
                token_group_idx=None, span_mode="viterbi",
                posterior_cap_frames=None, onset_std_single=0.0,
                penalty_exempt_groups=None):
    """Forced-align token_ids to emissions. Returns per-token
    (start_frame, end_frame_exclusive, mean_prob). Standard CTC
    trellis: states = blank, tok0, blank, tok1, ..., blank.

    token_windows: optional per-token (start_frame, end_frame)
    prior window (the stated word's canonical span, padded by the
    caller). A token state occupied outside its window pays
    window_weight per frame of distance. This is the word-for-word
    constraint (user 2026-12-26): in chorus/full-mix sections the
    unconstrained trellis collapses a word to 1 frame and drifts
    the next word seconds late onto a backing-vocal repetition
    (MV-22 S14: 'i' 20ms, 'love' 760ms late, song FA median
    p=0.055); the stated word timing is evidence and the trellis
    must respect it while FA still places every phoneme endpoint
    inside the window. blank_penalty: per-frame cost of blank
    states, counters CTC peakiness (held vowel assigned to blank).
    intra_blank_penalty/token_group_idx: see _trellis_emit.

    span_mode="posterior": token onset = posterior-weighted
    centroid frame (forward-backward occupancy) instead of the
    Viterbi path's first occupied frame. CTC Viterbi spans are
    peaky -- the path jumps to a character at its emission peak,
    systematically late/early vs the sung onset the posterior
    mass centres on. posterior_cap_frames clamps the centroid to
    within that many frames of the Viterbi onset: on the song
    side, bimodal posterior mass (lead + backing repetition,
    outro stretch) drags an uncapped centroid between the two
    (MV-22 S25 nucleus 324->640ms uncapped); cap=8 (160ms)
    keeps the correction and rejects the drag. Measured
    2026-12-26, 10 failing scenes, frozen solver: baseline
    nucleus sum 2101ms / 2 pass; intra-blank 0.07 song +
    posterior cap8 song + posterior centroid take = 1598ms /
    7 pass (S25 outro worsens 324->588: stretched 'so good'
    repeat, posterior mass drag; S07 219->215, S24 240->160
    still fail). Passing-scene regression check (14 scenes):
    13->12 pass, MV-22 S17 chant nucleus 148->275 from the
    intra-word penalty. Take side is clean single-voice audio:
    uncapped centroid measured best there.
    """
    T = len(logp)
    n = len(token_ids)
    if n == 0 or T == 0:
        raise ValueError("ctc_viterbi: empty emissions or transcript")
    states = [BLANK]
    for t in token_ids:
        states += [t, BLANK]
    if T < n:
        raise ValueError(f"ctc_viterbi: {T} frames < {n} tokens")
    emit = _trellis_emit(logp, states, token_windows, window_weight,
                         blank_penalty, allowed_frames,
                         intra_blank_penalty, token_group_idx,
                         penalty_exempt_groups)
    path = _viterbi_path(emit, states)
    post = _posterior(emit, states) if span_mode == "posterior" else None
    out = []
    for k in range(n):
        frames = np.flatnonzero(path == 2 * k + 1)
        if len(frames) == 0:
            # token never occupied its state (can happen when a
            # repeated char collapses): place at boundary frame
            f = int(np.searchsorted(path, 2 * k + 1))
            f = min(max(f, 0), T - 1)
            vit = (f, f + 1)
        else:
            vit = (int(frames[0]), int(frames[-1]) + 1)
        if post is None:
            probs = np.exp(logp[vit[0]:vit[1], token_ids[k]])
            out.append((vit[0], vit[1], float(probs.mean())))
            continue
        p = post[:, 2 * k + 1]
        mass = p.sum()
        if mass < 1e-6:
            out.append((vit[0], vit[1],
                        float(np.exp(logp[vit[0], token_ids[k]]))))
            continue
        centroid = float(np.sum(p * np.arange(T)) / mass)
        if onset_std_single and token_group_idx is not None \
                and token_group_idx[k] >= 0 \
                and token_group_idx.count(token_group_idx[k]) == 1:
            # Single-character word ('I'): the posterior mass is
            # the whole held vowel, so its centroid is the sustain
            # CENTRE, not the onset -- segment duration ratios
            # built on it are distorted by how long each side
            # holds (MV-22 S24: song 'I' held 1.2s vs take 0.22s,
            # centroid onsets made the segment 18% speed, nucleus
            # 160ms proven impossible on that anchor set; onset =
            # centroid - 1 sigma of the occupancy mass estimates
            # where the mass starts). Multi-char words: the onset
            # character's mass is already onset-localized, and
            # shifting it regressed passing scenes (measured
            # 2026-12-26, all 28 MV-22/MV-24 singing scenes:
            # take-side single-char only MV-22 17->18/22 with the
            # window cap, MV-24 6/6, no regression; all-token
            # shift flipped marginal S15, song-side shift lost
            # S08/S14/S15).
            std = float(np.sqrt(
                np.sum(p * (np.arange(T) - centroid) ** 2) / mass))
            centroid -= onset_std_single * std
        if posterior_cap_frames is not None:
            centroid = min(max(centroid, vit[0] - posterior_cap_frames),
                           vit[0] + posterior_cap_frames)
        f0 = min(max(int(round(centroid)), 0), T - 1)
        # score stays the Viterbi-span mean prob (peak evidence the
        # aligner heard the token): posterior-weighted prob is
        # systematically lower and broke the heard/alignment gate
        # on clean scenes (MV-22 S03 align 1.00->0.71, nucleus 0)
        score = float(np.exp(logp[vit[0]:vit[1], token_ids[k]]).mean())
        out.append((f0, f0 + 1, score))
    return out


def align_transcript(x, sr, words, split_syllables, model_dir=None,
                     logp=None, word_windows=None, window_pad=0.35,
                     window_weight=0.08, blank_penalty=0.0,
                     allowed_range=None, intra_blank_penalty=0.0,
                     span_mode="viterbi", posterior_cap_frames=None,
                     onset_std_single=0.0,
                     repeat_penalty_exempt=False):
    """Force-align known transcript words to audio.

    Returns [{word, start, end, score, syllables:[(text,onset,end,
    score)]}] with times in seconds relative to x[0]. Syllable onset
    = start of its first aligned character span.
    word_windows: optional [(start_s, end_s)] per word (canonical
    stated-word spans relative to x[0]); each word's characters are
    prior-constrained to its window padded by window_pad seconds.
    """
    vocab = load_vocab(model_dir)
    norm_words = [normalize_word(w) for w in words]
    keep = [i for i, w in enumerate(norm_words) if w]
    toks, dropped = transcript_tokens([words[i] for i in keep], vocab)
    if dropped:
        print(f"  forced-align: dropped out-of-vocab chars {dropped}")
    if logp is None:
        logp = emissions(x, sr, model_dir)
    token_windows = None
    if word_windows:
        token_windows = []
        for _tid, wi, ci in toks:
            orig = keep[wi]
            if orig < len(word_windows) and word_windows[orig]:
                a, b = word_windows[orig]
                token_windows.append(
                    (max(0.0, (a - window_pad) / FRAME_S),
                     (b + window_pad) / FRAME_S))
            else:
                token_windows.append(None)
    allowed = None
    if allowed_range is not None:
        allowed = (max(0.0, allowed_range[0] / FRAME_S),
                   allowed_range[1] / FRAME_S)
    # intra-blank groups = whole words (syllable grouping measured
    # worse: MV-22 S08/S15 lost their pass, S17 chant still
    # regressed 148->275ms either way -- one known regression
    # against seven failing-scene gains, 2026-12-26).
    # Separator tokens get -1 (free blank).
    token_group_idx = [wi if ci >= 0 else -1 for _tid, wi, ci in toks]
    # Adjacent repeated words (chant: 'spaghetti spaghetti',
    # 'pasta pasta'): the intra-word blank penalty exists to
    # stop drift onto backing repeats, but inside a stated
    # repeat it collapses the second rendition's characters
    # into its first frames and dumps the sustain into the
    # free inter-word blank (MV-22 S17: spaghetti2 chars
    # 1.72-2.02, nucleus end err 275ms; penalty off: 76ms).
    # Exempt repeated-word groups from the penalty; the word
    # windows still bound each rendition. Long words only
    # (>=5 chars): short repeat words ('yeah yeah yeah', S23)
    # sprawled across renditions when exempt (yeah2 span 1.24s,
    # nucleus err 240ms); their sustain IS the word and the
    # penalty keeps chars compact.
    exempt = None
    if repeat_penalty_exempt:
        kept_words = [normalize_word(words[i]) for i in keep]
        exempt = {wi for wi in range(len(kept_words))
                  if len(kept_words[wi]) >= 5
                  and ((wi and kept_words[wi] == kept_words[wi - 1])
                       or (wi + 1 < len(kept_words)
                           and kept_words[wi] == kept_words[wi + 1]))}
    spans = ctc_viterbi(
        logp, [t[0] for t in toks],
        token_windows=token_windows,
        window_weight=window_weight,
        blank_penalty=blank_penalty,
        allowed_frames=allowed,
        intra_blank_penalty=intra_blank_penalty,
        token_group_idx=token_group_idx,
        span_mode=span_mode,
        posterior_cap_frames=posterior_cap_frames,
        onset_std_single=onset_std_single,
        penalty_exempt_groups=exempt)
    # char spans per word
    chars = {i: {} for i in keep}
    for (tid, wi, ci), (f0, f1, score) in zip(toks, spans):
        if ci >= 0:
            chars[keep[wi]][ci] = (float(f0 * FRAME_S), float(f1 * FRAME_S), score)
    out = []
    for i in keep:
        nw = norm_words[i]
        cs = [chars[i][ci] for ci in sorted(chars[i])]
        if not cs:
            continue
        syls, pos, ranges = [], 0, []
        for syl in split_syllables(words[i]):
            ns = normalize_word(syl)
            seg = cs[pos:pos + len(ns)] or cs[-1:]
            syls.append((syl, round(seg[0][0], 3), round(seg[-1][1], 3),
                         round(float(np.mean([c[2] for c in seg])), 3)))
            ranges.append((pos, pos + len(ns)))
            pos += len(ns)
        # phoneme spans: grapheme units over the SAME aligned char
        # spans (phoneme.py). Hard rule 2026-12-25: phoneme timing
        # matched to the song, per syllable means it.
        sys.path.insert(0, str(Path(__file__).resolve().parent)) \
            if str(Path(__file__).resolve().parent) not in sys.path else None
        import phoneme as _phoneme
        # char spans indexed by normalized char position; chars the
        # vocab dropped get the nearest neighbour span
        full = []
        for ci in range(len(nw)):
            if ci in chars[i]:
                full.append(chars[i][ci])
            elif full:
                full.append(full[-1])
            else:
                full.append(cs[0])
        phons = _phoneme.phoneme_spans(nw, full, ranges)
        out.append({"word": words[i],
                    "start": round(cs[0][0], 3), "end": round(cs[-1][1], 3),
                    "score": round(float(np.mean([c[2] for c in cs])), 3),
                    "syllables": syls, "phonemes": phons})
    return out


def greedy_decode(logp, vocab):
    inv = {v: k for k, v in vocab.items()}
    ids, prev = [], BLANK
    for t in np.argmax(logp, axis=1):
        if t != BLANK and t != prev:
            ids.append(int(t))
        prev = int(t)
    return "".join(inv.get(i, "?") if i != WORD_SEP else " " for i in ids)
