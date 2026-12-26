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


def ctc_viterbi(logp, token_ids, token_windows=None,
                window_weight=0.08, blank_penalty=0.0,
                allowed_frames=None):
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
    """
    T = len(logp)
    n = len(token_ids)
    if n == 0 or T == 0:
        raise ValueError("ctc_viterbi: empty emissions or transcript")
    states = [BLANK]
    for t in token_ids:
        states += [t, BLANK]
    S = len(states)
    if T < n:
        raise ValueError(f"ctc_viterbi: {T} frames < {n} tokens")
    NEG = -1e18
    emit = logp[:, states].copy()               # T x S
    if blank_penalty:
        emit[:, 0::2] -= blank_penalty
    if allowed_frames is not None:
        # hard scene bounds: context pad is emission context only,
        # stated words may not land in neighbouring scenes
        lo_f, hi_f = allowed_frames
        frames = np.arange(emit.shape[0])
        outside = (frames < lo_f) | (frames > hi_f)
        emit[outside, 1::2] -= 1e6
    if token_windows:
        frames = np.arange(T)[:, None]
        for k, win in enumerate(token_windows):
            if win is None:
                continue
            lo, hi = win
            dist = np.maximum(lo - frames[:, 0], 0) \
                + np.maximum(frames[:, 0] - hi, 0)
            emit[:, 2 * k + 1] -= window_weight * dist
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
        # skip (s-2 -> s) only into a token state whose label differs
        # from the token two states back (CTC rule)
        allow_skip = np.zeros(S, dtype=bool)
        for s in range(2, S):
            allow_skip[s] = states[s] != BLANK and states[s] != states[s - 2]
        cand[2, ~allow_skip] = NEG
        back[t] = np.argmax(cand, axis=0)
        alpha[t] = cand.max(axis=0) + emit[t]
    # end in last blank or last token
    s = S - 1 if alpha[T - 1, S - 1] >= alpha[T - 1, S - 2] else S - 2
    path = np.empty(T, dtype=int)
    for t in range(T - 1, -1, -1):
        path[t] = s
        s = s - int(back[t, s]) if t else s
    out = []
    for k in range(n):
        frames = np.flatnonzero(path == 2 * k + 1)
        if len(frames) == 0:
            # token never occupied its state (can happen when a
            # repeated char collapses): place at boundary frame
            f = int(np.searchsorted(path, 2 * k + 1))
            f = min(max(f, 0), T - 1)
            out.append((f, f + 1, float(np.exp(logp[f, token_ids[k]]))))
        else:
            probs = np.exp(logp[frames, token_ids[k]])
            out.append((int(frames[0]), int(frames[-1]) + 1,
                        float(probs.mean())))
    return out


def align_transcript(x, sr, words, split_syllables, model_dir=None,
                     logp=None, word_windows=None, window_pad=0.35,
                     window_weight=0.08, blank_penalty=0.0,
                     allowed_range=None):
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
    spans = ctc_viterbi(logp, [t[0] for t in toks],
                        token_windows=token_windows,
                        window_weight=window_weight,
                        blank_penalty=blank_penalty,
                        allowed_frames=allowed)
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
