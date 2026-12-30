#!/usr/bin/env python3
"""Per-syllable lip-sync pipeline: the reusable tool, not a one-off.

Why this exists (user verdict 2026-12-24): envelope-correlation retimes
were delivered as "lip-synced" and were not. A global lag/drift number
cannot sync syllables. This pipeline anchors EVERY syllable:

  1. Anchor times on BOTH sides by TRUE CTC FORCED ALIGNMENT
     (default --aligner fa, forced_align.py): the known transcript
     (SONG_WORDS text, or Whisper song ASR text only) is force-
     aligned with MMS_FA (wav2vec2 CTC, ONNX int8, CPU) to the song
     segment AND to the take's own sung audio. Every character gets
     an aligned frame span (20ms frames); word spans and syllable
     onsets are read off those spans. Whisper supplies transcript
     text and locates the take rendition -- its word TIMES are no
     longer anchors (user verdict 2026-12-25: Whisper times +
     envelope-guessed syllables was not per-syllable sync).
     Legacy --aligner whisper keeps the old path for comparison;
     do not ship from it.
  2. Words aligned take<->song by sequence (normalized text DP).
     Mismatched words are reported, never silently paired. The
     alignment is semi-global (sub-span selection): a take that
     sings the line twice, or has chatter before/after, aligns the
     best contiguous rendition and reports the discarded prefix/
     suffix loudly instead of refusing at ~50% coverage. Ties
     between renditions break toward the one whose word durations
     match song tempo. --no-sub-span restores whole-take alignment.
     Lead/tail dead footage never reaches into a discarded
     rendition (take floor/ceiling at its boundary).
  3. Each word split into syllables (vowel-group splitter, silent-e
     and consonant+le rules). In FA mode a syllable onset is the
     start frame of its first aligned character -- measured, not
     guessed. (Legacy whisper mode: envelope-refined proportional
     guess, +-60ms.) Every syllable becomes one anchor.
  4. Segments are classified syllable vs gap (breath/dead time
     between words, lead-in, tail). Gaps are solved by TIME MORPHING
     ONLY (user verdicts 2026-12-24: jump cut "noooo", crossfade
     "FADE EWWW"): syl_warp ramps speed through the gap footage on a
     raised-cosine curve -- ease in near natural, fast/slow through
     the middle of the dead time, ease out. No cut, no fade, no
     ghost, no freeze. If the song gap is too short for the 200%
     secant cap, song time is borrowed first from the previous
     syllable's tail (compressed toward the 300% cap, onsets never
     move), then -- only if that is not enough -- from the next
     syllable's head (same 300%/80ms caps, plus a 120ms ceiling
     because it delays that onset; policy morph-borrow-next/both
     in the segment table, never silent). Hold survives only when
     there is literally no dead footage (hold >0.5s = BAD-GAP).
     syl_warp (C11) builds the framemap; per-syllable speed outside
     25-300% is BAD-SYLLABLE, gap secant outside 25-200% is
     BAD-GAP, neither hidden. In-band but under --slow-floor
     (default 40%) is flagged SLOW-SYLLABLE/SLOW-GAP in the segment
     table (warn, not a refusal: x0.25 feels too slow, user
     2026-12-24). Before flagging, the planner borrows take footage
     across the shared boundary from a neighbour with surplus above
     the floor (slow syllable eats into the following dead span;
     slow gap eats into the previous syllable tail) -- song times
     and every syllable onset stay put, the neighbour never drops
     under the floor, policy shows +slow-borrow/+slow-lent. What
     cannot borrow (intra-word syllable, no surplus) stays flagged
     and render_retime synthesizes SLERM >=8x in-between frames
     there; synthesis fixes repeats, not tempo (SAUCE/32).
     An easing peak past 300% inside an
     in-band syllable is BAD-SYLLABLE under the hard gate below
     (--refuse-peak is now the default behaviour).
  4b. SPLICE MAP (user correction 2026-12-26): take audio is
     lip-synced to its video, so per-syllable/phoneme timing from
     TAKE AUDIO forced alignment, matched to SONG audio forced
     alignment, is the time splice -- every syllable anchor, not
     sentence edges. FA character spans group into phoneme units
     (phoneme.py) on BOTH sides; ENDPOINT ALIGNMENT: anchors go
     at BOTH the beginning AND the end of every phoneme
     (>40ms spacing; contiguous end==next onset dedups), so
     phoneme durations are matched, not just onsets. Both
     endpoint errors are measured after the warp
     (phonemes.csv) and the hard gate judges that splice; the
     generic mouth-ROI check is advisory unless it conclusively
     falsifies the take A/V premise (SAUCE/39).
  5. render_retime.py renders the warped take with master audio.
  6. INDEPENDENT verification: mouth-motion series extracted from the
     take's frames (ROI frame-diff, mouth region given by --mouth-roi
     after eyeballing a contact sheet). Mouth events are NOT used to
     build anchors, so this check is not circular. Per syllable we
     report the mouth-motion peak offset vs the song syllable onset
     BEFORE warp (take placed at song start, no warp) and AFTER warp
     (event times pushed through the inverse framemap), plus the
     cross-correlation lag of mouth motion vs song envelope, plus
     a SyncNet-style windowed offset scan (0.4s windows, offsets
     +-0.5s, mouth motion vs audio onset strength; best offset +
     confidence margin + per-window offset spread, before/after).
     Real SyncNet LSE-C/D needs torch + weights + face crops --
     absent on this CPU shard -- so this mirrors its protocol with
     hand features and is NOT LSE-C/D; it can falsify or support,
     never certify. Honest limit: ROI frame-diff is mouth *motion*,
     not openness,
     and head/camera motion leaks in. It can falsify sync; the final
     verdict is still eye/ear on the rendered clip + contact sheet.

Usage:
  syllable_sync.py --take take.mp4 --master master.mp4 \
      --song-start 82.54 --song-end 88.72 \
      --mouth-roi 0.08,0.05,0.30,0.35 \
      --out-dir work/s11 --render out.mp4
  Optional: --song-words SONG_WORDS.json (absolute song times; skips
  song ASR), --take-words words.json (skips take ASR), --model small.

Outputs in --out-dir: take_words.json, song_words.json, syllables.csv,
anchors.csv, segments.csv, segment_table.md, framemap.csv,
mouth_series.csv, phonemes.csv, error_table.md,
contact.jpg. Exit 4 if REJECTED by the hard gate (default).
"""
import argparse, difflib, json, math, os, re, subprocess, sys, wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# Pronunciation spellings for FA transcript only (both audios get
# the same spelling, so phoneme units stay matched). A lone letter
# is sung as its letter NAME: 'C' forced as the character c aligns
# at p=0.01 on both sides (MV-22 S05 "vitamin C"); spelled 'see'
# it aligns as sung and alignment fraction rose 0.83->0.92 with
# identical timing (measured 2026-12-26). Other respellings
# measured worse or neutral (penne->pennay S04 nucleus 131->273;
# lasagna->lazanya neutral) -- do not add unmeasured ones.
FA_PRONUNCIATION = {"c": "see"}


def fa_transcript(words):
    return [FA_PRONUNCIATION.get(norm(w), w) for w in words]


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL, **kw)
    if r.returncode != 0:
        raise SystemExit(f"failed: {' '.join(map(str, cmd))}\n{r.stderr[-800:]}")
    return r


def extract_wav(src, dst, start=None, dur=None):
    cmd = ["ffmpeg", "-y", "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(src)]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(dst)]
    run(cmd)


def extract_center_wav(src, dst, start=None, dur=None):
    """Center-channel (mid minus side magnitude sign) vocal-ish stem:
    lead vocal sits center in these mixes, instruments/backing are
    wider. Cheap CPU stem; caller A/Bs it against the mix by FA
    score and keeps the better -- never assumed better."""
    cmd = ["ffmpeg", "-y", "-v", "error"]
    if start is not None:
        cmd += ["-ss", f"{start:.3f}"]
    cmd += ["-i", str(src)]
    if dur is not None:
        cmd += ["-t", f"{dur:.3f}"]
    cmd += ["-vn", "-ac", "2", "-ar", "16000", "-c:a", "pcm_s16le",
            str(dst) + ".stereo.wav"]
    run(cmd)
    with wave.open(str(dst) + ".stereo.wav") as f:
        raw = np.frombuffer(f.readframes(f.getnframes()),
                            dtype=np.int16).astype(np.float64) / 32768.0
        sr = f.getframerate()
    if len(raw) % 2:
        raw = raw[:-1]
    left, right = raw[0::2], raw[1::2]
    # center extraction: keep only the correlated (center) part
    center = np.sign(left + right) * np.minimum(np.abs(left), np.abs(right)) \
        * (np.sign(left) == np.sign(right))
    pcm = np.clip(center * 32768, -32768, 32767).astype(np.int16)
    with wave.open(str(dst), "wb") as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
        f.writeframes(pcm.tobytes())


def read_wav(path):
    with wave.open(str(path)) as f:
        if f.getsampwidth() != 2 or f.getnchannels() != 1:
            raise SystemExit(f"{path}: expected mono 16-bit WAV")
        x = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16)
        sr = f.getframerate()
    if len(x) == 0 or sr <= 0:
        raise SystemExit(f"{path}: empty WAV")
    return x.astype(np.float64) / 32768.0, sr


_MODEL_CACHE = {}


def asr_words(wav, model_name):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise SystemExit(
            "faster-whisper not installed. Install into a venv:\n"
            "  python3 -m venv venv && venv/bin/pip install faster-whisper\n"
            "or supply --take-words/--song-words JSON instead.")
    x, _ = read_wav(wav)
    m = _MODEL_CACHE.get(model_name)
    if m is None:
        m = WhisperModel(model_name, device="cpu", compute_type="int8",
                         cpu_threads=2)
        _MODEL_CACHE[model_name] = m
    segs, _info = m.transcribe(x.astype(np.float32), language="en",
                               word_timestamps=True, beam_size=1,
                               condition_on_previous_text=False,
                               vad_filter=False)
    words = []
    for s in segs:
        for w in s.words or []:
            words.append({"word": w.word.strip(), "start": round(w.start, 3),
                          "end": round(w.end, 3),
                          "p": round(w.probability, 3)})
    return words


def norm(w):
    # keep unicode letters/digits: stripping to [a-z] made non-Latin
    # words all normalize to "" and falsely exact-match each other
    return "".join(c for c in w.lower() if c.isalnum())


def align_words(take, song):
    """DP sequence alignment on normalized text. Returns pairs of
    indices (take_i, song_i); either may be None for gaps."""
    n, m = len(take), len(song)
    tnorm = [norm(w["word"]) for w in take]
    snorm = [norm(w["word"]) for w in song]
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        dp[i][0] = -i; bt[i][0] = "T"
    for j in range(1, m + 1):
        dp[0][j] = -j; bt[0][j] = "S"
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            a, b = tnorm[i - 1], snorm[j - 1]
            if a and a == b:
                score = 2.0
            elif a and b and difflib.SequenceMatcher(None, a, b).ratio() > 0.6:
                score = 0.5
            else:
                score = -2.0
            opts = [(dp[i - 1][j - 1] + score, "D"),
                    (dp[i - 1][j] - 1.0, "T"),
                    (dp[i][j - 1] - 1.0, "S")]
            dp[i][j], bt[i][j] = max(opts)
    pairs, i, j = [], n, m
    while i > 0 or j > 0:
        step = bt[i][j]
        if step == "D":
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif step == "T":
            pairs.append((i - 1, None)); i -= 1
        else:
            pairs.append((None, j - 1)); j -= 1
    return pairs[::-1]


def _pair_score(tw, sw):
    a, b = norm(tw["word"]), norm(sw["word"])
    if a and a == b:
        score = 2.0
    elif a and b and difflib.SequenceMatcher(None, a, b).ratio() > 0.6:
        score = 0.5
    else:
        score = -2.0
    # tie-break only (max 0.05 << 1.0 gap cost): a rendition whose
    # word durations match song tempo beats an identical-text one
    # sung at the wrong speed -- that is the sub-span choice that
    # matters when the take sings the line twice
    td = tw.get("end", 0) - tw.get("start", 0)
    sd = sw.get("end", 0) - sw.get("start", 0)
    if td > 0.02 and sd > 0.02:
        score -= 0.05 * min(1.0, abs(math.log(td / sd)))
    return score


def select_take_span(take, song):
    """Semi-global alignment: song against the best CONTIGUOUS
    sub-span of the take. Take prefix/suffix outside the span are
    free (second rendition, chatter); gaps/mismatches INSIDE the
    span cost exactly as in align_words. Returns (pairs, (lo, hi))
    with pairs as in align_words and take[lo:hi] the chosen span.
    Equal-score renditions: earliest wins."""
    n, m = len(take), len(song)
    if not take or not song:
        return [], (0, 0)
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[None] * (m + 1) for _ in range(n + 1)]
    for j in range(1, m + 1):
        dp[0][j] = -j; bt[0][j] = "S"
    # dp[i][0] = 0: skipping a take prefix is free (sub-span start)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            opts = [(dp[i - 1][j - 1] + _pair_score(take[i - 1], song[j - 1]), "D"),
                    (dp[i - 1][j] - 1.0, "T"),
                    (dp[i][j - 1] - 1.0, "S")]
            dp[i][j], bt[i][j] = max(opts)
    end_i = max(range(n + 1), key=lambda i: (dp[i][m], -i))
    pairs, i, j = [], end_i, m
    while j > 0:
        step = bt[i][j]
        if step == "D":
            pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif step == "T":
            pairs.append((i - 1, None)); i -= 1
        else:
            pairs.append((None, j - 1)); j -= 1
    pairs = pairs[::-1]
    idx = [t for t, _s in pairs if t is not None]
    return pairs, (min(idx), max(idx) + 1) if idx else (0, 0)



def merge_sustain_ends(song_fa, take_fa, song_span_end, take_span_end):
    """Extend word ends into inter-word gaps, SYMMETRICALLY.

    Short gap (<0.30s) either side: sustain/transition, merge.
    Long gap (0.30-1.25s) after a vowel-final short word: merge
    ONLY when BOTH sides pause long at the same boundary (held
    vowel both sides, MV-22 chorus 'I').  One-sided long pause
    is dead time, not a held vowel: merging it stretched the
    take nucleus across the pause (slopswap 2a 'No. First...':
    take gap 1.02s merged, song gap 1.32s not, fake 1.04s take
    vowel vs 0.08s song vowel, nucleus err 489ms on every
    reroll -- solver wall, no warp can fix a fake phoneme).
    Unmerged pause stays a gap anchor: dead time to dead time.
    Mutates word/phoneme ends in place.  Same rule in
    splice_plan.c sustain merge -- keep the two in sync."""
    # gaps precomputed: merging one side must not erase the
    # other side's evidence that both sides paused long
    gaps = {id(song_fa): [n["start"] - c["end"] for c, n in
                          zip(song_fa, song_fa[1:])],
            id(take_fa): [n["start"] - c["end"] for c, n in
                          zip(take_fa, take_fa[1:])]}
    for lst, other, span_end in ((song_fa, take_fa, song_span_end),
                                 (take_fa, song_fa, take_span_end)):
        for i, (cur, nxt) in enumerate(zip(lst, lst[1:])):
            gap = gaps[id(lst)][i]
            vowel_final = len(norm(cur["word"])) <= 2 and \
                norm(cur["word"])[-1:] in "aeiouy"
            other_gap = (gaps[id(other)][i]
                         if i < len(gaps[id(other)]) else 0.0)
            long_both = (0.30 <= gap <= 1.25 and vowel_final
                         and 0.30 <= other_gap <= 1.25)
            if 0 < gap < 0.30 or long_both:
                cur["end"] = nxt["start"]
                if cur.get("phonemes"):
                    cur["phonemes"][-1]["end"] = nxt["start"]
        if lst and 0 < span_end - lst[-1]["end"] < 0.50:
            lst[-1]["end"] = round(span_end, 3)
        # final-nucleus truncation: word end never precedes its
        # last phoneme/syllable end (MV-22 S06/S13)
        for w in lst:
            ends = [w["end"]] + [p["end"] for p in w.get("phonemes", [])] \
                + [e for _t, _o, e, _s in w["syllables"]]
            w["end"] = round(max(ends), 3)


def standin_mismatch(transcript, take_asr_words):
    """Detect a prompted stand-in/shortened line before FA.

    Moderation stand-ins ('look different' for the true line,
    dropped clause in 5a) make take audio say different words;
    force-aligning the song transcript onto it scores near zero
    on the stand-in span and the scene rejects as generic
    'alignment <80%' on every reroll of the same prompt -- the
    prompt is the defect, not the take.  Compare take ASR text
    to the transcript: matched fraction + missing song spans.
    Advisory diagnosis only; gate unchanged.  Returns None when
    ASR covers >=80% of transcript words in order."""
    song = [norm(w) for w in transcript if norm(w)]
    take = [norm(w["word"]) for w in take_asr_words if norm(w["word"])]
    if not song or not take:
        return None
    sm = difflib.SequenceMatcher(None, song, take, autojunk=False)
    matched = sum(b.size for b in sm.get_matching_blocks())
    frac = matched / len(song)
    if frac >= 0.80:
        return None
    missing = []
    for tag, i1, i2, _j1, _j2 in sm.get_opcodes():
        if tag in ("delete", "replace") and i2 > i1:
            missing.append(" ".join(transcript[i1:i2]))
    return {"matched_frac": round(frac, 3), "missing_song_spans": missing,
            "take_asr": " ".join(w["word"] for w in take_asr_words)}


def sheet_song_words(lyrics_path, lines_spec, scene_start, scene_end,
                     asr_words):
    """Lyric sheet = transcript authority, ASR = timing prior only.

    CUTLIST law: sheet text governs, ASR is timing.  Forcing ASR
    text (panning/and/mouse) onto both audios anchored phonemes
    of words nobody sang in 14/22 MV-22 scenes.  Parse
    LYRIC_TIMELINE.md rows for the scene's lines, transcript =
    sheet words exact; prior windows from ASR words sequence-
    aligned to sheet words (unmatched ASR dropped, unmatched
    sheet interpolated in its line span); windows clamped to
    line span, >1.2s ASR blobs replaced by syllable-proportional
    split.  Returns song_words relative to scene_start.
    """
    rows = {}
    order = []
    for line in Path(lyrics_path).read_text().splitlines():
        m = re.match(r"\|\s*(L\d+)\s*\|[^|]*\|\s*([\d.]+|—|-)\s*\|"
                     r"\s*([\d.]+|—|-)\s*\|[^|]*\|\s*([^|]+)\|", line)
        if m:
            rows[m.group(1)] = {
                "start": float(m.group(2)) if m.group(2)[0].isdigit() else None,
                "end": float(m.group(3)) if m.group(3)[0].isdigit() else None,
                "text": m.group(4).strip()}
            order.append(m.group(1))
    nums = [int(x) for x in re.findall(r"L(\d+)", lines_spec or "")]
    if not nums:
        return None
    lo, hi = min(nums), max(nums)
    sel = [f"L{n:02d}" for n in range(lo, hi + 1) if f"L{n:02d}" in rows]
    if not sel:
        return None
    # line spans: fill missing/duplicate by splitting scene window
    spans = []
    for i, lid in enumerate(sel):
        r = rows[lid]
        a, b = r["start"], r["end"]
        if a is None or b is None or b <= a:
            a = scene_start + (scene_end - scene_start) * i / len(sel)
            b = scene_start + (scene_end - scene_start) * (i + 1) / len(sel)
        spans.append([a, b])
    # duplicate identical spans (L52/L53): split the shared span
    i = 0
    while i < len(spans):
        j = i
        while j + 1 < len(spans) and spans[j + 1] == spans[i]:
            j += 1
        if j > i:
            a, b = spans[i]
            for k in range(i, j + 1):
                spans[k] = [a + (b - a) * (k - i) / (j - i + 1),
                            a + (b - a) * (k - i + 1) / (j - i + 1)]
        i = j + 1
    sheet = []  # word, line_idx
    for li, lid in enumerate(sel):
        for w in rows[lid]["text"].split():
            if norm(w):
                sheet.append({"word": w.strip(".,!?"), "line": li})
    if not sheet:
        return None
    # syllable-proportional prior inside each line span
    for li in range(len(sel)):
        idx = [k for k, w in enumerate(sheet) if w["line"] == li]
        weights = [max(1, len(split_syllables(sheet[k]["word"])))
                   for k in idx]
        total = sum(weights)
        a, b = spans[li]
        cur = a
        for k, wt in zip(idx, weights):
            nxt = cur + (b - a) * wt / total
            sheet[k]["start"] = round(cur - scene_start, 3)
            sheet[k]["end"] = round(nxt - scene_start, 3)
            cur = nxt
    # ASR timing prior: sequence-align, matched words inherit
    # sanitized ASR span; unmatched ASR (phantom yeahs) dropped
    asr_rel = [{"word": w["word"], "start": w["start"],
                "end": w["end"]} for w in asr_words]
    for ai, si in align_words(asr_rel, sheet):
        if ai is None or si is None:
            continue
        aw, sw = asr_rel[ai], sheet[si]
        if norm(aw["word"]) != norm(sw["word"]):
            continue
        a, b = spans[sw["line"]]
        ws = max(a, min(aw["start"] + scene_start, b))
        we = max(ws, min(aw["end"] + scene_start, b))
        if we - ws > 1.2 or we <= ws:
            # untrusted blob: keep proportional prior. Trusting
            # the blob START instead was measured worse
            # (2026-12-26: MV-22 S25 nucleus 588->1049ms -- ASR
            # blob starts are bleed too, not onsets).
            continue
        sw["start"] = round(ws - scene_start, 3)
        sw["end"] = round(we - scene_start, 3)
    # monotonic, inside scene; window duration capped at 1.2s:
    # a proportional prior over a long line span is a blob too
    # (MV-22 S22 'meatballs' window 5.49-7.22 let FA drift onto
    # a backing repeat 1.3s late, nucleus 213ms proven
    # impossible on that anchor set; capped at 1.2s the same
    # take PASSes). No sung word's characters occupy >1.2s, so
    # a wider window is no prior at all. Measured 2026-12-26,
    # all 28 MV-22/MV-24 singing scenes, cached emissions,
    # frozen solver/gate: MV-22 16->17/22, MV-24 6/6, no
    # passing scene regressed.
    prev = 0.0
    for w in sheet:
        w["start"] = round(min(max(w["start"], prev, -0.15),
                               scene_end - scene_start), 3)
        w["end"] = round(min(max(w["end"], w["start"] + 0.02),
                             w["start"] + 1.2,
                             scene_end - scene_start + 0.15), 3)
        prev = w["start"]
        del w["line"]
    print(f"  sheet transcript ({','.join(sel)}): "
          f"{' '.join(w['word'] for w in sheet)}")
    return sheet


VOWELS = "aeiouy"


def split_syllables(word):
    """Vowel-group syllable splitter. Returns list of syllable strings.
    victims->[vic,tims], better->[bet,ter], glue->[glue], light->[light]."""
    w = norm(word)
    if not w:
        return [word]
    groups = [m.span() for m in re.finditer(r"[aeiouy]+", w)]
    # silent final e: not its own syllable unless consonant+le
    # silent e, also in -es/-ed endings (likes, wanted->want+ed is real)
    if len(groups) > 1 and re.search(r"[^aeiouy]es$", w) and not re.search(r"(s|x|z|ch|sh)es$", w):
        groups = groups[:-1]
    if len(groups) > 1 and w.endswith("e") and groups[-1][1] == len(w):
        if not (len(w) >= 3 and w[-2] == "l" and w[-3] not in VOWELS):
            groups = groups[:-1]
    if len(groups) <= 1:
        return [w]
    cuts = []
    for (s1, e1), (s2, e2) in zip(groups, groups[1:]):
        cons = s2 - e1  # consonants between vowel groups
        # one consonant goes with next syllable; cluster splits inside
        cuts.append(e1 + max(0, cons - 1) if cons > 1 else e1)
    out, prev = [], 0
    for c in cuts:
        out.append(w[prev:c]); prev = c
    out.append(w[prev:])
    return [s for s in out if s]


def envelope(x, sr, hop_s=0.01):
    hop = max(1, int(sr * hop_s))
    n = len(x) // hop
    if n == 0:
        return np.zeros(0), hop_s
    e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    k = np.ones(5) / 5
    return np.convolve(e, k, mode="same"), hop_s


def refine_onset(env, hop_s, t_guess, lo, hi):
    """Move an intra-word syllable onset to the strongest envelope
    rise within [lo,hi] near the guess. Falls back to the guess."""
    i0, i1 = max(1, int(lo / hop_s)), min(len(env) - 1, int(hi / hop_s))
    if i1 - i0 < 3:
        return t_guess
    rise = np.diff(env[i0 - 1:i1 + 1])
    # weight rises by closeness to the proportional guess
    ts = (np.arange(i0, i1 + 1)) * hop_s
    w = np.exp(-((ts - t_guess) ** 2) / (2 * 0.04 ** 2))
    j = int(np.argmax(rise * w))
    if rise[j] <= 0:
        return t_guess
    return float(ts[j])



def refine_word_onsets(words, x, sr):
    """Move word starts/ends off Whisper silence-bleed to the
    acoustic onset/offset. Whisper DTW word starts bleed into
    preceding silence, worst phrase-initially (measured MV-19 S23:
    take "I" 0.00-1.16 over silence, voice at ~1.06; canonical song
    "i" 86.80 vs segment-ASR 87.22). Unequal bleed on the two sides
    is unequal anchor error -- the desync users see. Only moves a
    boundary when the audio next to it is actually near-silent
    (envelope < 35% of the word's threshold), so full-mix song
    words, where music fills the gap, are left untouched.
    Returns (words, moves) with moves logged for the report."""
    env, hop = envelope(x, sr)
    if len(env) == 0:
        return words, []
    floor = float(np.median(env))
    out, moves = [], []
    for w in words:
        w = dict(w)
        i0, i1 = int(w["start"] / hop), max(int(w["end"] / hop), int(w["start"] / hop) + 1)
        seg = env[i0:i1]
        if len(seg):
            thr = max(0.30 * float(seg.max()), 1.5 * floor)
            above = np.flatnonzero(seg > thr)
            if len(above):
                # onset: first sustained above-threshold, only if the
                # span before it inside the word is near-silent
                j = int(above[0])
                # envelope smoothing ramps ~2 hops before the onset:
                # test silence before that ramp, not inside it
                if j * hop > 0.06 and float(seg[:max(j - 2, 0)].max(initial=0)) < 0.35 * thr:
                    new = round(w["start"] + j * hop, 3)
                    if new < w["end"] - 0.03:
                        moves.append(f"{w['word']} start {w['start']:.2f}->{new:.2f}")
                        w["start"] = new
                # offset: last above-threshold, same silence test
                k = int(above[-1])
                tail = seg[k + 1:]
                if len(tail) * hop > 0.06 and float(tail[2:].max(initial=0)) < 0.35 * thr:
                    new = round(w["start"] + (k + 1) * hop, 3)
                    if w["start"] + 0.03 < new < w["end"]:
                        moves.append(f"{w['word']} end {w['end']:.2f}->{new:.2f}")
                        w["end"] = new
        out.append(w)
    return out, moves


def syllable_onsets(word, env, hop_s):
    """[(syllable_text, onset_s)] for one ASR word, envelope-refined."""
    syls = split_syllables(word["word"])
    start, end = word["start"], word["end"]
    if len(syls) == 1 or end <= start:
        return [(syls[0], start)]
    total = sum(len(s) for s in syls)
    onsets, acc = [], 0
    for k, s in enumerate(syls):
        if k == 0:
            onsets.append((s, start))
        else:
            guess = start + (end - start) * acc / total
            lo = max(onsets[-1][1] + 0.05, guess - 0.06)  # refine +-60ms only; wider chases beats
            hi = min(end - 0.05 * (len(syls) - k), guess + 0.06)
            onsets.append((s, refine_onset(env, hop_s, guess, lo, hi)))
        acc += len(s)
    return onsets


GAP_MIN_DUR = 0.12   # either side this long = a real gap, not a transition
GAP_LO, GAP_HI = 0.25, 2.0  # time-morph secant band (peak ~243% mid-gap)
GAP_NATURAL = (0.85, 1.18)  # inside this the ramp is ~flat
HOLD_MAX = 0.5       # frame hold only with zero dead footage, capped


def _borrow_cap(prev_syl):
    """Song seconds borrowable from the previous syllable's tail:
    compress it toward the 300% syllable cap, keep >=80ms of it."""
    if not prev_syl:
        return 0.0
    syl_song, syl_take = prev_syl
    return max(0.0, min(syl_song - syl_take / 3.0, syl_song - 0.08))


NEXT_BORROW_MAX = 0.06  # borrowing from next delays its onset: hard ceiling
# (was 0.12; ITU audio-early detectability ~45ms, 120ms read as late)


def _borrow_cap_next(next_syl):
    """Song seconds borrowable from the next syllable's head: same
    300%/80ms caps as the tail, plus NEXT_BORROW_MAX -- past ~60ms
    the delayed onset reads as late singing, worse than BAD-GAP."""
    if not next_syl:
        return 0.0
    syl_song, syl_take = next_syl
    return max(0.0, min(syl_song - syl_take / 3.0, syl_song - 0.08,
                        NEXT_BORROW_MAX))


def _plan_gap(out, take0, song0, take1, song1, label, prev_syl=None,
              next_syl=None):
    """Append ONE gap-start anchor for dead span take0..take1 ->
    song0..song1. Caller appends the closing anchor. TIME MORPHING
    ONLY: syl_warp speed-ramps through the whole take dead span.
    Returns borrow_next: song seconds taken from the next
    syllable's head, which the caller MUST add to that syllable's
    onset anchor (its segment compresses; onset lands that late).
      direct       secant near natural: ramp is ~flat
      morph-fast   take dead longer: ease in, fast middle, ease out
      morph-borrow song gap too short for the 200% cap: borrow song
                   time from the previous syllable tail (gap anchor
                   starts earlier; onsets never move)
      morph-borrow-next / -both
                   previous tail not enough: borrow the rest from
                   the next syllable head (capped, disclosed)
      morph-slow   take dead shorter: ease down, slow middle, ease up
      neighbour-stretch
                   gap secant out of band (or no dead footage) but
                   prev syllable + dead span merged is inside the
                   25-300% syllable band: no gap anchor, the prev
                   syllable segment stretches/compresses over the
                   dead span as one eased morph. Onsets unmoved,
                   no freeze; merged speed is the verdict.
      hold         no take dead footage and merged speed out of
                   band (capped, BAD-GAP past HOLD_MAX)"""
    sg, tg = song1 - song0, take1 - take0
    if sg < GAP_MIN_DUR and tg < GAP_MIN_DUR:
        # tiny transition only if its secant is sane: a 20ms song
        # gap with a 120ms take pause is dead time, not a syllable --
        # as "transition" it scored 600% BAD-SYLLABLE and refused
        # MV-24 S21 whole. Fall through: gap morph/borrow handles it.
        secant = tg / sg if sg > 0.001 else float("inf")
        if GAP_LO <= secant <= GAP_HI:
            out.append((take0, song0, label, "syllable", "transition"))
            return 0.0
    borrow = borrow_next = phrase_borrow = 0.0
    if tg >= 0.01 and sg < tg / GAP_HI:
        need = tg / GAP_HI - sg
        # PHRASE BORROW (whole-video diagnosis 2026-12-26): long
        # take pause vs short song gap -- one syllable tail caps
        # out far below need (18 events, 13 scenes). Borrow across
        # the whole previous phrase first: ramp-shift its anchors
        # earlier (0 at phrase start -> B at gap). Capacity = each
        # phrase segment's headroom to the 300% band under the
        # ramp. Shifted anchors' phoneme error grows by their
        # shift; hard gate measures it, policy label discloses it.
        j = len(out)
        while j > 0 and len(out) - j < 24:
            prev = out[j - 1]
            # phrase boundary = a gap with real dead time, not a
            # zero-duration word-transition anchor
            if prev[3] == "gap" and j < len(out) and (
                    out[j][0] - prev[0] >= GAP_MIN_DUR
                    or out[j][1] - prev[1] >= GAP_MIN_DUR):
                break
            j -= 1
        span = len(out) - j
        if span >= 3 and need > _borrow_cap(prev_syl) + 0.02:
            # time-proportional ramp: shift grows with song time
            # through the phrase (transition anchors sharing a
            # song time shift together, never backwards); every
            # phrase segment compresses by the same factor
            phrase_dur = song0 - out[j][1]
            head = []
            pts = [(out[k][0], out[k][1]) for k in range(j, len(out))] \
                + [(take0, song0)]
            for (t_a, s_a), (t_b, s_b) in zip(pts, pts[1:]):
                if s_b - s_a > 0.01 and phrase_dur > 0.01:
                    # speed after: dy/(dx*(1-B/phrase_dur)) <= 3
                    head.append(phrase_dur
                                * (1 - (t_b - t_a) / (3.0 * (s_b - s_a))))
            cap = min(0.30, min(head)) if head else 0.0
            phrase_borrow = max(0.0, min(need, cap))
            if phrase_borrow >= 0.02 and phrase_dur > 0.01:
                for k in range(j, len(out)):
                    t_s, s_s, lab, typ, pol = out[k]
                    out[k] = (t_s, round(s_s - phrase_borrow
                                         * (s_s - out[j][1])
                                         / phrase_dur, 4),
                              lab, typ, pol)
            else:
                phrase_borrow = 0.0
        tail_cap = _borrow_cap(prev_syl)
        if phrase_borrow >= 0.02 and out:
            # tail borrow stacks on phrase compression of the last
            # segment; cap it by the headroom actually remaining
            dx0 = song0 - out[-1][1]
            dy0 = take0 - out[-1][0]
            phrase_dur = song0 - out[j][1]
            if phrase_dur > 0.01:
                tail_cap = min(tail_cap, max(
                    0.0, dx0 * (1 - phrase_borrow / phrase_dur)
                    - dy0 / 3.0))
        borrow = min(need - phrase_borrow, tail_cap)
        borrow_next = min(need - phrase_borrow - borrow,
                          _borrow_cap_next(next_syl))
        borrow += phrase_borrow
    secant = tg / (sg + borrow + borrow_next) \
        if sg + borrow + borrow_next > 0.001 else float("inf")
    if prev_syl and out and out[-1][3] == "syllable" and \
            max(sg, tg) >= GAP_MIN_DUR and \
            (tg < 0.01 or not GAP_LO <= secant <= GAP_HI):
        # neighbour-stretch (wave3): a hold freezes, a BAD-GAP secant
        # refuses, but prev syllable + dead span as ONE eased segment
        # may sit inside the syllable band (MV-20 S05 gap 500% with
        # borrow caps exhausted; MV-18 S12 hold 0.82s stays refused:
        # merged 11%). Collapse: no gap anchor, next onset unmoved,
        # merged segment speed carries the verdict honestly.
        merged = (prev_syl[1] + tg) / (prev_syl[0] + sg) \
            if prev_syl[0] + sg > 0.001 else float("inf")
        if 0.25 <= merged <= 3.0:
            t_s, s_s, lab, typ, pol = out[-1]
            out[-1] = (t_s, s_s, lab, typ, pol + "+neighbour-stretch")
            return 0.0
    if tg < 0.01:
        out.append((take0, song0, label, "hold", "hold-no-footage"))
        return 0.0
    if borrow > 0.001 and borrow_next > 0.001:
        policy = "morph-borrow-both"
    elif borrow_next > 0.001:
        policy = "morph-borrow-next"
    elif borrow > 0.001:
        policy = "morph-borrow"
    elif secant > GAP_NATURAL[1]:
        policy = "morph-fast"
    elif secant < GAP_NATURAL[0]:
        policy = "morph-slow"
    else:
        policy = "direct"
    if phrase_borrow >= 0.02:
        policy += "+phrase-borrow"
    if sg + borrow + borrow_next <= 0.001:
        # Zero song time for real take dead time and borrow caps
        # exhausted (MV-32 S18: canonical "off" ends 102.50, next
        # "off" starts 102.50, take pause 0.56s). A gap anchor here
        # duplicates the next onset's song time: syl_warp hard-fails
        # exit 1, no REFUSED render. Collapse instead: no anchor, so
        # the previous syllable segment stretches over the dead take
        # footage (continuous time-morph, no jump) and its speed
        # verdict refuses honestly if out of band.
        return 0.0
    out.append((take0, song0 - borrow, label, "gap", policy))
    return borrow_next

def _last_syl(w):
    """(song_dur, take_dur) of a word's last syllable, for borrowing."""
    syls = w["syllables"]
    if not syls:
        return None
    t_on, s_on = syls[-1][1], syls[-1][2]
    return (w["song_end"] - s_on, w["take_end"] - t_on)


def _first_syl(w):
    """(song_dur, take_dur) of a word's first syllable, for borrowing."""
    syls = w["syllables"]
    if not syls:
        return None
    t_on, s_on = syls[0][1], syls[0][2]
    t_end = syls[1][1] if len(syls) > 1 else w["take_end"]
    s_end = syls[1][2] if len(syls) > 1 else w["song_end"]
    return (s_end - s_on, t_end - t_on)


SLOW_FLOOR = 0.40  # in-band under this = SLOW-SYLLABLE/GAP (warn)


def _slow_borrow(anchors, policies, slow_floor):
    """Raise slow segments toward slow_floor with neighbour take
    footage, onsets unmoved. anchors: mutable [take, song, label,
    type] rows; policies parallel. A slow syllable borrows from
    the FOLLOWING gap's dead span (boundary anchor take moves
    later into the breath); a slow gap borrows from the PREVIOUS
    syllable's tail (boundary take moves earlier). The lender
    keeps >= slow_floor, so no new slow segment is created; song
    times never move. Returns anchors (mutated)."""
    if slow_floor <= 0:
        return anchors
    for i in range(len(anchors) - 1):
        dx = anchors[i + 1][1] - anchors[i][1]
        dy = anchors[i + 1][0] - anchors[i][0]
        typ = anchors[i][3]
        if dx <= 0.001 or dy < 0 or dy / dx >= slow_floor or typ not in ("syllable", "gap"):
            continue
        need = slow_floor * dx - dy
        if typ == "syllable" and i + 2 < len(anchors) \
                and anchors[i + 1][3] == "gap":
            ndx = anchors[i + 2][1] - anchors[i + 1][1]
            ndy = anchors[i + 2][0] - anchors[i + 1][0]
            borrow = min(need, ndy - slow_floor * ndx)
            if borrow >= 0.02:
                anchors[i + 1][0] = round(anchors[i + 1][0] + borrow, 4)
                policies[i] += "+slow-borrow"
                policies[i + 1] += "+slow-lent"
        elif typ == "gap" and i > 0 and anchors[i - 1][3] == "syllable":
            pdx = anchors[i][1] - anchors[i - 1][1]
            pdy = anchors[i][0] - anchors[i - 1][0]
            borrow = min(need, pdy - slow_floor * pdx)
            if borrow >= 0.02:
                anchors[i][0] = round(anchors[i][0] - borrow, 4)
                policies[i] += "+slow-borrow"
                policies[i - 1] += "+slow-lent"
    return anchors


PHRASE_BORROW_MAX = 0.30   # song s borrowed across a whole phrase
PHRASE_BORROW_NEXT_MAX = 0.0  # next-phrase shift delays the onset
# past the 60ms borrow-next ceiling (late singing); prev phrase only


def _seg_speed(anchors, i):
    dx = anchors[i + 1][1] - anchors[i][1]
    dy = anchors[i + 1][0] - anchors[i][0]
    return dy / dx if dx > 0.001 else float("inf")


def _phrase_borrow(anchors, policies):
    """Long take pause vs short song gap (whole-video diagnosis
    2026-12-26: 18 events take-pause >=0.5s where song gap <0.3s,
    13 scenes; borrow from ONE previous syllable tail caps out
    far below the need). Borrow across the PHRASE: shift every
    anchor since the previous gap earlier by a ramp (0 at phrase
    start -> B at the gap), and/or the next phrase later by a
    decaying ramp. Every shifted anchor's phoneme error grows by
    its shift and the hard gate measures it -- borrowing is
    disclosed in the policy label, never free. A shift is only
    applied while every affected segment stays in its band.
    Also repairs frame-quantization marginals: a syllable segment
    at 300-340% (12 such in MV-22) needs <=40ms of endpoint shift
    to sit at 300%; that shift is phoneme error, gate-counted."""
    n = len(anchors)
    for i in range(n - 1):
        typ = anchors[i][3]
        speed = _seg_speed(anchors, i)
        if typ == "gap" and speed > GAP_HI + 0.01:
            dy = anchors[i + 1][0] - anchors[i][0]
            dx = anchors[i + 1][1] - anchors[i][1]
            need = dy / GAP_HI - dx
            if need <= 0.02:
                continue
            # previous phrase: anchors back to previous gap/start
            j = i
            while j > 0 and anchors[j - 1][3] != "gap" and i - j < 24:
                j -= 1
            for cap, direction in ((PHRASE_BORROW_MAX, -1),
                                   (PHRASE_BORROW_NEXT_MAX, 1)):
                if need <= 0.001:
                    break
                want = min(need, cap)
                # binary-search the largest feasible ramp shift
                lo, hi = 0.0, want
                for _ in range(24):
                    mid = (lo + hi) / 2
                    trial = [row[:] for row in anchors]
                    if direction < 0:
                        span = max(1, i - j)
                        for k in range(j, i + 1):
                            trial[k][1] -= mid * (k - j) / span
                    else:
                        m = min(n - 1, i + 1 + 24)
                        while m > i + 1 and trial[m - 1][3] != "gap" \
                                and m - (i + 1) < 24:
                            m -= 1
                        span = max(1, m - (i + 1))
                        for k in range(i + 1, m + 1):
                            trial[k][1] += mid * (1 - (k - i - 1) / span)
                    ok = all(trial[k + 1][1] > trial[k][1] + 0.005
                             for k in range(n - 1))
                    if ok:
                        for k in range(max(0, j - 1), min(n - 1, i + 25)):
                            sp = _seg_speed(trial, k)
                            band = (GAP_LO, GAP_HI) if trial[k][3] == "gap" \
                                else (0.25, 3.0) if trial[k][3] == "syllable" \
                                else None
                            # only forbid NEW band violations
                            if band and not band[0] <= sp <= band[1] \
                                    and band[0] <= _seg_speed(anchors, k) <= band[1]:
                                ok = False
                                break
                    if ok:
                        lo = mid
                    else:
                        hi = mid
                if lo >= 0.02:
                    if direction < 0:
                        span = max(1, i - j)
                        for k in range(j, i + 1):
                            anchors[k][1] = round(
                                anchors[k][1] - lo * (k - j) / span, 4)
                    else:
                        m = min(n - 1, i + 1 + 24)
                        while m > i + 1 and anchors[m - 1][3] != "gap" \
                                and m - (i + 1) < 24:
                            m -= 1
                        span = max(1, m - (i + 1))
                        for k in range(i + 1, m + 1):
                            anchors[k][1] = round(
                                anchors[k][1]
                                + lo * (1 - (k - i - 1) / span), 4)
                    policies[i] += "+phrase-borrow"
                    need -= lo
        elif typ == "syllable" and 3.0 < speed <= 3.45:
            dy = anchors[i + 1][0] - anchors[i][0]
            dx = anchors[i + 1][1] - anchors[i][1]
            delta = math.ceil((dy / 3.0 - dx) * 1000) / 1000
            if 0.001 < delta <= 0.045:
                # move the END anchor later if the next segment
                # stays in band, else the START anchor earlier
                moved = False
                if i + 2 < n:
                    ndx = anchors[i + 2][1] - (anchors[i + 1][1] + delta)
                    ndy = anchors[i + 2][0] - anchors[i + 1][0]
                    nsp = ndy / ndx if ndx > 0.005 else float("inf")
                    band = (GAP_LO, GAP_HI) if anchors[i + 1][3] == "gap" \
                        else (0.25, 3.0)
                    if band[0] <= nsp <= band[1] or \
                            not band[0] <= _seg_speed(anchors, i + 1) <= band[1]:
                        anchors[i + 1][1] = round(anchors[i + 1][1] + delta, 4)
                        moved = True
                if not moved and i > 0:
                    pdx = (anchors[i][1] - delta) - anchors[i - 1][1]
                    pdy = anchors[i][0] - anchors[i - 1][0]
                    psp = pdy / pdx if pdx > 0.005 else float("inf")
                    if 0.25 <= psp <= 3.0:
                        anchors[i][1] = round(anchors[i][1] - delta, 4)
                        moved = True
                if moved:
                    policies[i] += "+marginal-shift"
    return anchors


def plan_segments(words, song_start, song_end, take_dur=None,
                  take_floor=0.0, take_ceil=None, slow_floor=SLOW_FLOOR):
    """Typed anchors + per-segment table for matched words.

    words: [{word, take_start, take_end, song_start, song_end,
             syllables: [(text, take_onset, song_onset), ...]}]
    song times absolute. take_floor/take_ceil bound lead/tail dead
    footage (sub-span selection: never reach into a discarded
    rendition). Returns (anchors, segments); anchors are
    (take_s, song_s, label, type), type in syllable|gap|hold|cut and
    names the segment STARTING at that anchor (syl_warp format).
    slow_floor (default 0.40, 0 disables): in-band segments under
    it borrow neighbour take footage where possible and are
    flagged SLOW-SYLLABLE/SLOW-GAP in the verdict (warn only;
    BAD-* refusals unchanged)."""
    if not (math.isfinite(slow_floor) and 0 <= slow_floor < 1):
        raise ValueError(f"plan_segments: bad slow_floor {slow_floor}")
    if not words:
        raise ValueError("plan_segments: no matched words")
    if not (math.isfinite(song_start) and math.isfinite(song_end)
            and song_end > song_start):
        raise ValueError(f"plan_segments: bad song span {song_start}..{song_end}")
    # zero-duration song words (canonical grids collapse words to a
    # point: MV-15 "yet" 63.12-63.12, MV-17 four words at 48.68)
    # make dx=0 anchors syl_warp hard-fails on (exit 1, no REFUSED
    # render). Drop them: the next word's onset anchor covers the
    # instant; alignment % still counts them, so refuse stays honest.
    words = [dict(w) for w in words if w["song_end"] > w["song_start"]
             and w["syllables"]]
    if not words:
        raise ValueError("plan_segments: all matched words zero-duration")
    # overlapping word timings (canonical grid: MV-16 "singing" ends
    # 60.02, "the" starts 60.00) are ASR noise, not a crash: clamp
    # each word end to the next word's start, both sides.
    for cur, nxt in zip(words, words[1:]):
        cur["song_end"] = min(cur["song_end"], nxt["song_start"])
        cur["take_end"] = min(cur["take_end"], nxt["take_start"])
    words = [w for w in words if w["song_end"] > w["song_start"]]
    if not words:
        raise ValueError("plan_segments: all matched words zero-duration")
    out = []  # (take, song, label, type, policy)
    first, last = words[0], words[-1]
    # lead-in dead time before first syllable: use take dead footage
    # at ~natural speed; no previous syllable, next-head borrow only
    sg_lead = first["song_start"] - song_start
    lead_take0 = max(take_floor or 0.0, first["take_start"] - sg_lead)
    shift = 0.0  # borrow-next delay owed to the next syllable onset
    # ALWAYS anchor at song_start when the first word starts after
    # it: a lead < GAP_MIN_DUR used to emit no anchor, so the clip
    # started at first-word time and assembly placed it that much
    # EARLY against the master audio (0-119ms silent desync,
    # measured 2026-12-25). Proof clips hid it: render seeks audio
    # to framemap row 0.
    if sg_lead > 0.001 or first["take_start"] - lead_take0 >= GAP_MIN_DUR:
        shift = _plan_gap(out, lead_take0, song_start,
                          first["take_start"], first["song_start"], "lead",
                          next_syl=_first_syl(first))
    for i, w in enumerate(words):
        for k, (txt, t_on, s_on) in enumerate(w["syllables"]):
            out.append((t_on, s_on + (shift if k == 0 else 0.0),
                        txt, "syllable", "syllable"))
        shift = 0.0
        if i + 1 < len(words):
            nxt = words[i + 1]
            shift = _plan_gap(out, w["take_end"], w["song_end"],
                              nxt["take_start"], nxt["song_start"],
                              norm(w["word"]) + "-end",
                              prev_syl=_last_syl(w),
                              next_syl=_first_syl(nxt))
    # tail dead time after last word (never into a discarded rendition)
    tail = song_end - last["song_end"]
    avail_end = take_dur
    if take_ceil is not None:
        avail_end = take_ceil if avail_end is None \
            else min(avail_end, take_ceil)
    take_tail = max(0.0, (avail_end - last["take_end"])) if avail_end else 0.0
    # no forced tail floor: inventing 0.5s dead footage when song tail=0
    # forced borrow that pushed MV-24 S07 "land" to 441% peak (2026-12-24)
    take1 = last["take_end"] + min(take_tail, tail * GAP_HI)
    if tail >= GAP_MIN_DUR or take1 - last["take_end"] >= GAP_MIN_DUR:
        _plan_gap(out, last["take_end"], last["song_end"],
                  take1, song_end, norm(last["word"]) + "-end",
                  prev_syl=_last_syl(last))
        out.append((take1, song_end, "end", "syllable", "end"))
    else:
        # Final syllable sustain: FA word end is the last character
        # frame, not the end of the sung sustain. If take footage
        # exists after it, the end anchor uses that footage at
        # natural speed from the last syllable onset (MV-22 S09:
        # yeah onset take 5.14, word end 5.22, song segment 0.68s,
        # take is 10s -- ending at word end scored 11.8% BAD).
        end_take = last["take_end"]
        if avail_end and last["syllables"]:
            _txt, t_on, s_on = last["syllables"][-1]
            natural = t_on + (song_end - s_on)
            end_take = min(avail_end, max(end_take, natural))
        out.append((end_take, song_end, "end", "syllable", "end"))
    # drop exact duplicates (word-end == next onset etc.), loudly in table
    anchors, policies = [], []
    for t_s, s_s, lab, typ, pol in out:
        if anchors and abs(t_s - anchors[-1][0]) < 0.001 and \
                abs(s_s - anchors[-1][1]) < 0.001:
            # contiguous ASR: word-end == next onset; the segment that
            # follows is the next syllable, so its label/type wins
            if typ == "syllable":
                anchors[-1] = (anchors[-1][0], anchors[-1][1], lab, typ)
                policies[-1] = pol
            continue
        anchors.append((round(t_s, 4), round(s_s, 4), lab, typ))
        policies.append(pol)
    anchors = [list(a) for a in anchors]
    _slow_borrow(anchors, policies, slow_floor)
    _phrase_borrow(anchors, policies)
    anchors = [tuple(a) for a in anchors]
    for i in range(1, len(anchors)):
        if anchors[i][0] < anchors[i-1][0] - 1e-9 or \
                anchors[i][1] < anchors[i-1][1] - 1e-9:
            raise ValueError(
                f"plan_segments: anchors run backwards at "
                f"{anchors[i-1][2]}->{anchors[i][2]} "
                f"(take {anchors[i-1][0]}->{anchors[i][0]}, "
                f"song {anchors[i-1][1]}->{anchors[i][1]}); "
                f"word timings overlap or are out of order")
    segments = []
    for i in range(len(anchors) - 1):
        t0, s0, lab, typ = anchors[i]
        t1, s1 = anchors[i + 1][0], anchors[i + 1][1]
        dx, dy = s1 - s0, t1 - t0
        speed = dy / dx if dx > 0.001 else None
        if typ == "cut":
            verdict = "BAD-GAP jump cut: replan as time-morph gap"
        elif typ == "hold":
            verdict = "ok" if dx <= HOLD_MAX else "BAD-GAP hold>0.5s"
        elif typ == "gap":
            if speed is None or not (GAP_LO - 0.005 <= speed <= GAP_HI + 0.005):
                verdict = "BAD-GAP time-morph secant out of band"
            elif GAP_NATURAL[0] <= speed <= GAP_NATURAL[1]:
                verdict = "ok"
            else:
                verdict = "ok (time-morph)"
        else:
            verdict = "ok" if speed is not None and 0.25 <= speed <= 3.0 \
                else "BAD-SYLLABLE"
        if slow_floor > 0 and speed is not None and speed < slow_floor - 1e-9 \
                and verdict.startswith("ok"):
            verdict += (f" SLOW-{'SYLLABLE' if typ == 'syllable' else 'GAP'}"
                        f" under {slow_floor * 100:g}% floor (SLERM render)")
        segments.append({"label": lab, "type": typ, "policy": policies[i],
                         "song0": s0, "song1": s1, "take0": t0, "take1": t1,
                         "speed_pct": round(speed * 100, 1) if speed is not None else None,
                         "verdict": verdict})
    return anchors, segments


def segment_table_md(segments):
    lines = ["| segment | type | policy | song span | take span | speed % | verdict |",
             "|---|---|---|---|---|---|---|"]
    for g in segments:
        lines.append(
            f"| {str(g['label']).replace('|', '/')} | {g['type']} | {g['policy']} | "
            f"{g['song0']:.3f}-{g['song1']:.3f} | {g['take0']:.3f}-{g['take1']:.3f} | "
            f"{g['speed_pct'] if g['speed_pct'] is not None else '-'} | {g['verdict']} |")
    return "\n".join(lines)


def mouth_series(take, roi, out_dir, fps=24, roi_end=None):
    """Per-frame mouth-motion (ROI frame-diff) + darkness proxy.
    roi = (x0,y0,x1,y1) fractions. Eyeball a contact sheet first:
    the ROI must actually contain the mouth for the whole take."""
    frames_dir = out_dir / "mouth_frames"
    frames_dir.mkdir(exist_ok=True)
    for old in frames_dir.glob("*.png"):  # stale frames poison reruns
        old.unlink()
    run(["ffmpeg", "-y", "-v", "error", "-i", str(take), "-vf",
         f"fps={fps},scale=320:180,format=gray",
         str(frames_dir / "%05d.png")])
    from PIL import Image
    files = sorted(frames_dir.glob("*.png"))
    series = []
    prev = None
    for i, fn in enumerate(files):
        with Image.open(fn) as im:
            a = np.asarray(im, dtype=np.float64)
        h, w = a.shape
        if roi_end:  # camera moves: interpolate ROI across the take
            f = i / max(1, len(files) - 1)
            x0, y0, x1, y1 = [roi[k] + f * (roi_end[k] - roi[k]) for k in range(4)]
        else:
            x0, y0, x1, y1 = roi
        crop = a[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]
        if crop.size == 0:
            raise SystemExit(f"mouth ROI {roi} crops to nothing at {w}x{h}")
        if prev is not None and prev.shape != crop.shape:
            hh, ww = min(prev.shape[0], crop.shape[0]), min(prev.shape[1], crop.shape[1])
            motion = float(np.abs(crop[:hh, :ww] - prev[:hh, :ww]).mean())
        elif prev is not None:
            motion = float(np.abs(crop - prev).mean())
        else:
            motion = 0.0
        prev = crop
        # diff of frame i vs i-1 is motion over [(i-1)/fps, i/fps]:
        # label its midpoint, not the interval end (was +1 frame bias
        # in every lag scan)
        series.append(((i - 0.5) / fps if i else 0.0, motion, float(crop.mean())))
    return series


def mouth_peaks(series, min_dist_s=0.12):
    """Local maxima of mouth motion above median+0.5*MAD-ish threshold."""
    t = np.array([s[0] for s in series])
    v = np.array([s[1] for s in series])
    if len(v) < 5:
        return []
    vs = np.convolve(v, np.ones(3) / 3, mode="same")
    thr = np.median(vs) + 0.25 * (np.percentile(vs, 90) - np.median(vs))
    peaks = []
    for i in range(1, len(vs) - 1):
        if vs[i] >= vs[i - 1] and vs[i] >= vs[i + 1] and vs[i] > thr:
            if peaks and t[i] - peaks[-1][0] < min_dist_s:
                if vs[i] > peaks[-1][1]:
                    peaks[-1] = (float(t[i]), float(vs[i]))
            else:
                peaks.append((float(t[i]), float(vs[i])))
    return peaks


def audio_onset_series(x, sr, fps=24):
    """Per-frame audio onset strength: positive jumps of log RMS.
    Mouth motion fires on opening; raw envelope stays high through
    a held vowel, so onset strength is the comparable signal."""
    hop = max(1, int(sr / fps))
    n = len(x) // hop
    if n < 4:
        return np.zeros(0), np.zeros(0)
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    log_rms = np.log(rms + 1e-4)
    onset = np.maximum(0.0, np.diff(log_rms, prepend=log_rms[0]))
    onset = np.convolve(onset, np.ones(3) / 3, mode="same")
    return np.arange(n) / fps, onset


def windowed_offset_scan(mt, mv, at, av, fps=24, win_s=0.4,
                         hop_s=0.1, max_off_s=0.5):
    """SyncNet-style verification, CPU-feasible form. SyncNet scores
    short windows at every audio/video offset and reports the best
    offset (LSE-D distance, LSE-C confidence margin); real LSE
    needs learned embeddings (torch + weights + face crops, absent
    here). This mirrors the protocol with hand features: 0.4s
    windows of mouth motion vs audio onset strength, offsets
    +-max_off_s in 1-frame steps, correlation averaged over
    windows. Returns None when too few usable windows, else dict:
    offset_s (audio_time - mouth_time at best match; 0 = synced,
    negative = mouth late), score (mean corr at best offset),
    confidence (best minus median offset score, LSE-C analogue),
    distance (1 - score, LSE-D analogue), per-window best-offset
    median/IQR (drift/spread), windows used. NOT LSE-C/D."""
    mt, mv = np.asarray(mt, float), np.asarray(mv, float)
    at, av = np.asarray(at, float), np.asarray(av, float)
    if len(mt) < 8 or len(at) < 8:
        return None
    lo = max(mt[0], at[0]) + win_s / 2
    hi = min(mt[-1], at[-1]) - win_s / 2
    if hi - lo < 2 * hop_s:
        return None
    offsets = np.arange(-max_off_s, max_off_s + 1e-9, 1.0 / fps)
    grid = np.linspace(-win_s / 2, win_s / 2, max(5, int(win_s * fps)))
    scores = np.zeros(len(offsets))
    win_best, used = [], 0
    for center in np.arange(lo, hi + 1e-9, hop_s):
        m_win = np.interp(center + grid, mt, mv)
        if np.std(m_win) < 1e-9:
            continue
        corrs = np.full(len(offsets), -1.0)
        for oi, off in enumerate(offsets):
            a_win = np.interp(center + grid + off, at, av)
            if np.std(a_win) < 1e-9:
                continue
            c = float(np.corrcoef(m_win, a_win)[0, 1])
            corrs[oi] = c if math.isfinite(c) else -1.0
        if corrs.max() <= -1.0:
            continue
        scores += corrs
        win_best.append(float(offsets[int(np.argmax(corrs))]))
        used += 1
    if used < 3:
        return None
    scores /= used
    bi = int(np.argmax(scores))
    wb = np.array(win_best)
    return {"offset_s": float(offsets[bi]), "score": float(scores[bi]),
            "confidence": float(scores[bi] - np.median(scores)),
            "distance": float(1.0 - scores[bi]),
            "win_median_s": float(np.median(wb)),
            "win_iqr_s": float(np.percentile(wb, 75)
                               - np.percentile(wb, 25)),
            "windows": used}


def interp(x, xs, ys):
    return float(np.interp(x, xs, ys))


def load_words(path):
    """Canonical SONG_WORDS formats in this repo, all normalized to
    {word,start,end}: {word,start,end} (most), {w,s,e} (MV-9..14
    analysis/), {w,start,end} (MV-33/34), {word,t0,t1} (MV-2 base),
    [word,start,end] triples (MV-3), bare list or dict {words:[...]}.
    Wave-2 batch hit every one; rejecting them forced segment-ASR,
    which is exactly what canonical song-words exist to avoid."""
    with open(path) as f:
        raw = json.load(f)
    if isinstance(raw, dict):
        raw = raw.get("words") or []
    if not isinstance(raw, list):
        raise SystemExit(f"{path}: word list must be a JSON list")
    out = []
    for i, w in enumerate(raw):
        if isinstance(w, (list, tuple)) and len(w) == 3:
            w = {"word": w[0], "start": w[1], "end": w[2]}
        elif isinstance(w, dict):
            w = {"word": w.get("word", w.get("w")),
                 "start": w.get("start", w.get("s", w.get("t0"))),
                 "end": w.get("end", w.get("e", w.get("t1")))}
        if not isinstance(w, dict) or not isinstance(w.get("word"), str) \
                or not all(isinstance(w.get(k), (int, float))
                           and not isinstance(w[k], bool)
                           and math.isfinite(w[k]) for k in ("start", "end")):
            raise SystemExit(f"{path}: word {i} malformed (want "
                             f"{{word,start,end}} finite numbers): {w!r}")
        if w["end"] < w["start"]:
            raise SystemExit(f"{path}: word {i} ends before it starts: {w!r}")
        out.append(w)
    return out


def parse_roi(text, flag):
    try:
        roi = tuple(float(v) for v in text.split(","))
    except ValueError:
        raise SystemExit(f"bad {flag}: {text!r} (want x0,y0,x1,y1)")
    if len(roi) != 4 or not all(0 <= v <= 1 for v in roi) \
            or roi[2] - roi[0] < 0.02 or roi[3] - roi[1] < 0.02:
        raise SystemExit(f"bad {flag}: {text!r} (want 0<=x0<x1<=1, "
                         "0<=y0<y1<=1, area not degenerate)")
    return roi


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--take", required=True)
    ap.add_argument("--master", required=True)
    ap.add_argument("--song-start", type=float, required=True)
    ap.add_argument("--song-end", type=float, required=True)
    ap.add_argument("--mouth-roi", default="0.25,0.45,0.75,0.95",
                    help="x0,y0,x1,y1 fractions containing the mouth; "
                         "check on a contact sheet, do not guess blind")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--render", help="output mp4 (optional)")
    ap.add_argument("--song-words", help="JSON word list, absolute song times")
    ap.add_argument("--lyrics", help="LYRIC_TIMELINE.md: sheet text = FA transcript authority")
    ap.add_argument("--lyric-lines", help="scene lines, e.g. L24-L26")
    ap.add_argument("--take-words", help="JSON word list, take-relative times")
    ap.add_argument("--model", default="small", help="faster-whisper model")
    ap.add_argument("--aligner", choices=["fa", "whisper"], default="fa",
                    help="anchor source: fa = MMS_FA CTC forced alignment "
                         "of the known transcript (per-character spans, "
                         "syllable onset = first aligned char; default). "
                         "whisper = legacy Whisper word times + envelope-"
                         "guessed syllables (NOT per-syllable sync)")
    ap.add_argument("--fa-model", help="MMS_FA model dir (see forced_align.py)")
    ap.add_argument("--song-stem", default="auto",
                    help="auto (MDX vocal stem, cached once per song) | "
                         "off | path to stem wav; A/B vs mix/center "
                         "by FA score (SAUCE/41)")
    ap.add_argument("--mouth-roi-end", help="ROI at take end if camera moves")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--render-fps", type=int, default=48,
                    help="framemap/render fps (assembly fps; analysis stays --fps)")
    ap.add_argument("--no-sub-span", action="store_true",
                    help="align the whole take (default: best contiguous "
                         "rendition, for takes that sing the line twice)")
    ap.add_argument("--slow-floor", type=float, default=SLOW_FLOOR,
                    help="in-band speed under this fraction is flagged "
                         "SLOW-SYLLABLE/GAP and borrows neighbour take "
                         "footage where possible (default 0.40; 0 "
                         "disables flag/borrow, renderer SLERM stays)")
    ap.add_argument("--refuse-peak", action="store_true", default=True,
                    help="easing peak past 300%% inside a syllable refuses "
                         "(hard-gate default; passed to syl_warp)")
    ap.add_argument("--skip-rejected-render", action="store_true",
                    help="do not render .REJECTED.mp4 inspection clip "
                         "(batch runs: REJECTED is named, master span "
                         "stays, render time saved for PASS scenes)")
    ap.add_argument("--allow-unverified", action="store_true",
                    help="LEGACY ESCAPE HATCH: ship PASS on BAD/alignment "
                         "only, mouth INCONCLUSIVE allowed. Comparison "
                         "runs only -- never ship an MV from this")
    args = ap.parse_args()

    if not (math.isfinite(args.song_start) and math.isfinite(args.song_end)
            and 0 <= args.song_start < args.song_end):
        raise SystemExit(f"bad song span {args.song_start}..{args.song_end}")
    if not (1 <= args.fps <= 240):
        raise SystemExit(f"bad --fps {args.fps} (want 1..240)")
    if not (1 <= args.render_fps <= 240):
        raise SystemExit(f"bad --render-fps {args.render_fps} (want 1..240)")
    if not (math.isfinite(args.slow_floor) and 0 <= args.slow_floor < 1):
        raise SystemExit(f"bad --slow-floor {args.slow_floor} (want 0<=..<1)")
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)
    roi = parse_roi(args.mouth_roi, "--mouth-roi")
    roi_end = parse_roi(args.mouth_roi_end, "--mouth-roi-end") if args.mouth_roi_end else None

    extract_wav(args.take, out / "take.wav")
    extract_wav(args.master, out / "song_seg.wav",
                args.song_start, args.song_end - args.song_start)
    take_x, sr = read_wav(out / "take.wav")
    song_x, _ = read_wav(out / "song_seg.wav")
    take_env, hop = envelope(take_x, sr)
    song_env, _ = envelope(song_x, sr)

    if args.take_words:
        take_words = load_words(args.take_words)
    else:
        take_words = asr_words(out / "take.wav", args.model)
    if args.song_words:
        raw = load_words(args.song_words)
        song_words = [{"word": w["word"].strip(),
                       "start": round(w["start"] - args.song_start, 3),
                       "end": round(w["end"] - args.song_start, 3)}
                      for w in raw
                      if args.song_start - 0.05 <= w["start"] < args.song_end]
    else:
        song_words = asr_words(out / "song_seg.wav", args.model)
    if args.lyrics and args.lyric_lines:
        # ASR words in wider context for prior matching
        asr_ctx = song_words
        if args.song_words:
            raw = load_words(args.song_words)
            asr_ctx = [{"word": w["word"].strip(),
                        "start": round(w["start"] - args.song_start, 3),
                        "end": round(w["end"] - args.song_start, 3)}
                       for w in raw
                       if args.song_start - 2 <= w["start"] < args.song_end + 2]
        sheet = sheet_song_words(args.lyrics, args.lyric_lines,
                                 args.song_start, args.song_end, asr_ctx)
        if sheet:
            song_words = sheet
    (out / "take_asr_words.json").write_text(json.dumps(take_words, indent=1))
    standin = None
    fa_syl = {}  # mi -> (take [(txt,onset)], song [(txt,onset)])
    fa_phon = {}  # mi -> (take phonemes, song phonemes) phoneme.py dicts
    if args.aligner == "fa":
        # TRUE forced alignment anchors (2026-12-25). Whisper only
        # supplies transcript text (song side, if no --song-words)
        # and locates the take rendition; every anchor time below
        # comes from MMS_FA character spans on both audios.
        sys.path.insert(0, str(HERE))
        import forced_align
        transcript = fa_transcript([w["word"] for w in song_words])
        if not transcript:
            raise SystemExit("forced alignment needs a transcript: "
                             "supply --song-words or song ASR found none")
        standin = standin_mismatch(transcript, take_words)
        if standin:
            print(f"STANDIN-MISMATCH: take ASR covers "
                  f"{standin['matched_frac']:.0%} of transcript; "
                  f"missing song span(s): "
                  f"{standin['missing_song_spans']}; take ASR: "
                  f"{standin['take_asr']!r}. Prompted stand-in/"
                  f"shortened line cannot pass alignment -- prompt "
                  f"the exact line, or split the stand-in span into "
                  f"its own sub-beat/coverage. Rerolls of the same "
                  f"prompt cannot fix this.")
            (out / "standin.json").write_text(
                json.dumps(standin, indent=1))
        # WHOLE-VIDEO song-side fixes (2026-12-26): middle/end
        # scenes fell apart because (a) FA ran on the exact scene
        # crop -- first/last words truncated, emissions context
        # missing at the edges; (b) chorus/full-mix sections bury
        # the lead vocal (song FA median p 0.02-0.15 mid/end vs
        # 0.26-0.49 at the start, greedy decode 'aa'); (c) the
        # unconstrained trellis collapsed/drifted stated words.
        # Now: 2s context pad each side, canonical word windows
        # as trellis prior, and mix-vs-center-stem A/B picked by
        # measured FA score (disclosed, never assumed).
        pad = 2.0
        ctx_start = max(0.0, args.song_start - pad)
        pad_l = args.song_start - ctx_start
        extract_wav(args.master, out / "song_ctx.wav", ctx_start,
                    (args.song_end - args.song_start) + pad_l + pad)
        extract_center_wav(args.master, out / "song_center.wav",
                           ctx_start,
                           (args.song_end - args.song_start) + pad_l + pad)
        windows = [(w["start"] + pad_l, w["end"] + pad_l)
                   for w in song_words]
        # MDX vocal stem candidate (SAUCE/41): center extraction
        # measured useless on MV-22; neural stem or nothing.
        # Separation once per song, cached; A/B by FA score.
        stem_wav = None
        if args.song_stem != "off":
            try:
                sys.path.insert(0, str(HERE))
                import vocal_stem
                stem_path = (vocal_stem.stem_for(args.master)
                             if args.song_stem == "auto"
                             else Path(args.song_stem))
                extract_wav(stem_path, out / "song_stem.wav", ctx_start,
                            (args.song_end - args.song_start)
                            + pad_l + pad)
                stem_wav = out / "song_stem.wav"
            except Exception as e:
                print(f"  song stem unavailable ({e}); mix/center only")
        candidates = []
        cand_wavs = [("mix", out / "song_ctx.wav"),
                     ("center-stem", out / "song_center.wav")]
        if stem_wav:
            cand_wavs.append(("mdx-stem", stem_wav))
        for label, wav in cand_wavs:
            cx, _ = read_wav(wav)
            try:
                # intra-word blank penalty + posterior-centroid
                # onsets clamped to the Viterbi onset (forced_align
                # docstring: measured nucleus sum 2101->1614ms and
                # 2->7 pass on the 10 failing MV-22/MV-24 scenes)
                fa_try = forced_align.align_transcript(
                    cx, sr, transcript, split_syllables, args.fa_model,
                    word_windows=windows,
                    allowed_range=(pad_l - 0.15,
                                   pad_l + (args.song_end
                                            - args.song_start) + 0.15),
                    intra_blank_penalty=0.07,
                    span_mode="posterior", posterior_cap_frames=8,
                    repeat_penalty_exempt=True)
            except ValueError as e:
                print(f"  song FA {label} failed: {e}")
                continue
            med = float(np.median([w["score"] for w in fa_try])) \
                if fa_try else 0.0
            heard = sum(1 for w in fa_try if w["score"] >= 0.02)
            # collapsed phonemes (1-frame nucleus) = FA span error;
            # candidate that hears more words with fewer collapses
            # wins over a higher-median candidate that buries the
            # chorus (alignment <80% rejections, MV-22 S17/S21/S23)
            collapsed = sum(1 for w in fa_try
                            for ph in w.get("phonemes", [])
                            if ph["nucleus"]
                            and ph["end"] - ph["start"] <= 0.021)
            print(f"  song FA {label}: median word p={med:.3f} "
                  f"heard {heard}/{len(fa_try)} collapsed-nuclei {collapsed}")
            candidates.append(((heard, collapsed, med), label, fa_try))
        if not candidates:
            print("REJECTED: song forced alignment impossible",
                  file=sys.stderr)
            return 4
        # align-gate-aware: if any candidate hears >=80% words,
        # choose among those by median score (collapsed penalty);
        # heard-count lexicographic picked center-stem p=0.057
        # over MDX p=0.261 on one collapsed nucleus (MV-24 S11
        # PASS->REJECTED).  Only when none reach 80% does heard
        # count lead (alignment gate is then binding).
        n_words = max(1, len(transcript))
        viable = [c for c in candidates if c[0][0] / n_words >= 0.80]
        if viable:
            candidates = sorted(
                viable, key=lambda c: c[0][2] - 0.01 * c[0][1],
                reverse=True)
        else:
            candidates = sorted(
                candidates, key=lambda c: (c[0][0], c[0][2]),
                reverse=True)
        song_fa = candidates[0][2]
        print(f"  song FA source: {candidates[0][1]} "
              f"(context pad {pad_l:.2f}s left)")
        for w in song_fa:
            w["start"] = round(w["start"] - pad_l, 3)
            w["end"] = round(w["end"] - pad_l, 3)
            w["syllables"] = [(t, round(float(o) - pad_l, 3),
                               round(float(e) - pad_l, 3), sc)
                              for t, o, e, sc in w["syllables"]]
            for ph in w.get("phonemes", []):
                ph["start"] = round(ph["start"] - pad_l, 3)
                ph["end"] = round(ph["end"] - pad_l, 3)
        # locate rendition in take via whisper text match (span only)
        _pairs, tspan = select_take_span(take_words, song_words) \
            if not args.no_sub_span else (None, (0, len(take_words)))
        if take_words and tspan[1] > tspan[0] \
                and tspan != (0, len(take_words)):
            # crop only to exclude a discarded rendition. Cropping
            # a whole-take rendition shifts FA spans by 160-360ms
            # (emission context at the crop edge; MV-22 S09 splice
            # run) -- the splice map must align the whole take.
            crop0 = max(0.0, take_words[tspan[0]]["start"] - 0.30)
            crop1 = min(len(take_x) / sr,
                        take_words[tspan[1] - 1]["end"] + 0.30)
        else:
            crop0, crop1 = 0.0, len(take_x) / sr
        # take-side word windows: ASR take words sequence-aligned
        # to the sheet transcript are the take timing prior, same
        # law as song side.  Unconstrained take trellis collapsed/
        # drifted phonemes on held notes (nucleus 240-660ms errs
        # with song side exact).  Windows relative to crop.
        take_windows = [None] * len(transcript)
        sheet_stub = [{"word": w} for w in transcript]
        for ai, si in align_words(take_words, sheet_stub):
            if ai is None or si is None:
                continue
            if norm(take_words[ai]["word"]) != norm(transcript[si]):
                continue
            a = take_words[ai]["start"] - crop0
            b = take_words[ai]["end"] - crop0
            if 0 < b - a <= 1.2:
                take_windows[si] = (a, b)
        if not any(take_windows):
            take_windows = None
        try:
            # take side: clean single voice, posterior centroid
            # uncapped measured best (forced_align docstring);
            # intra-word blank penalty measured no take-side
            # effect. Single-char words ('I') get onset =
            # centroid - 1 sigma: their posterior mass is the
            # whole held vowel, centroid is sustain centre.
            take_fa = forced_align.align_transcript(
                take_x[int(crop0 * sr):int(crop1 * sr)], sr, transcript,
                split_syllables, args.fa_model,
                word_windows=take_windows, span_mode="posterior",
                onset_std_single=1.0)
        except ValueError as e:
            # Whisper span-locate can crop to a fragment (MV-22 S17
            # chant: 15 frames < 81 tokens). Retry the WHOLE take;
            # still impossible = clean REFUSE (exit 4), never a crash
            # that a batch tool reads as a mystery exit 1.
            print(f"FA crop too small ({e}); retrying whole take")
            crop0, crop1 = 0.0, len(take_x) / sr
            try:
                take_fa = forced_align.align_transcript(
                    take_x, sr, transcript, split_syllables, args.fa_model,
                    span_mode="posterior", onset_std_single=1.0)
            except ValueError as e2:
                print(f"REJECTED: forced alignment impossible: {e2}",
                      file=sys.stderr)
                return 4
        for w in take_fa:
            w["start"] = round(w["start"] + crop0, 3)
            w["end"] = round(w["end"] + crop0, 3)
            w["syllables"] = [(t, round(float(o) + crop0, 3), round(float(e) + crop0, 3), sc)
                              for t, o, e, sc in w["syllables"]]
            for ph in w.get("phonemes", []):
                ph["start"] = round(ph["start"] + crop0, 3)
                ph["end"] = round(ph["end"] + crop0, 3)
        print(f"forced-align: {len(transcript)} words, take crop "
              f"{crop0:.2f}-{crop1:.2f}s, song word scores "
              f"median {np.median([w['score'] for w in song_fa]):.3f}, "
              f"take median {np.median([w['score'] for w in take_fa]):.3f}")
        for tw_, sw_ in zip(take_fa, song_fa):
            print(f"  FA {sw_['word']}: song {sw_['start']:.2f}-{sw_['end']:.2f} "
                  f"(p={sw_['score']:.2f}) take {tw_['start']:.2f}-{tw_['end']:.2f} "
                  f"(p={tw_['score']:.2f}) syl song="
                  f"{[round(o,2) for _t,o,_e,_s in sw_['syllables']]} take="
                  f"{[round(o,2) for _t,o,_e,_s in tw_['syllables']]}")
        # CTC char spans are peaky: word end = last char frame, the
        # sung vowel sustain after it is not included. Planning a
        # syllable segment to that end compresses it (MV-22 S03
        # final "it": song 40ms vs take 180ms = 450% BAD). Extend
        # word ends into short inter-word gaps (<0.30s: sustain/
        # transition, not breath) and the final word toward the
        # span end; real breath gaps keep the FA end.
        # symmetric sustain merge (see merge_sustain_ends):
        # one-sided long pause is dead time, never a fake held
        # nucleus (slopswap 2a nucleus 489ms solver wall)
        merge_sustain_ends(song_fa, take_fa,
                           args.song_end - args.song_start, crop1)
        take_words = [{"word": w["word"], "start": w["start"], "end": w["end"]}
                      for w in take_fa]
        song_words = [{"word": w["word"], "start": w["start"], "end": w["end"]}
                      for w in song_fa]
        for mi, (tw_, sw_) in enumerate(zip(take_fa, song_fa)):
            fa_syl[mi] = ([(t, o) for t, o, _e, _s in tw_["syllables"]],
                          [(t, o) for t, o, _e, _s in sw_["syllables"]])
            fa_phon[mi] = (tw_.get("phonemes", []), sw_.get("phonemes", []))
        # alignment quality = words the aligner actually heard on
        # BOTH sides (mean char prob); a word sung wrong/absent
        # scores near zero and must not anchor silently
        heard = sum(1 for tw_, sw_ in zip(take_fa, song_fa)
                    if min(tw_["score"], sw_["score"]) >= 0.02)
        fa_align_frac = heard / max(1, len(transcript))
    # Whisper silence-bleed refinement (see refine_word_onsets):
    # take side is clean generated audio and refines; song side
    # only refines where the mix actually goes quiet.
    take_words, tmoves = (take_words, []) if args.aligner == 'fa' else refine_word_onsets(take_words, take_x, sr)
    song_words, smoves = (song_words, []) if args.aligner == 'fa' else refine_word_onsets(song_words, song_x, sr)
    for mv in tmoves:
        print(f"  onset-refine take {mv}")
    for mv in smoves:
        print(f"  onset-refine song {mv}")
    if args.song_words and args.aligner != "fa":
        # Canonical full-song ASR bleeds phrase starts into gaps far
        # worse than segment ASR (MV-19 S23 "i": canonical 86.80,
        # segment 87.22). Cross-check: segment-ASR the span and take
        # its start/end for exact-text aligned words differing >80ms.
        seg_words = asr_words(out / "song_seg.wav", args.model)
        fixed = 0
        for ci, si in align_words(song_words, seg_words):
            # only phrase-initial words bleed badly; intra-phrase
            # segment-ASR jitter (80-120ms) compressed a syllable to
            # 405% and refused MV-22 S06 -- leave those canonical
            prev_end = song_words[ci - 1]["end"] if ci else -9.9
            if ci is None or si is None:
                continue
            cw, sw2 = song_words[ci], seg_words[si]
            if norm(cw["word"]) != norm(sw2["word"]) or not norm(cw["word"]):
                continue
            # bleed correction only moves starts LATER (canonical too
            # early); an earlier segment start is jitter and
            # compresses the previous syllable (MV-22 S06: 405% peak)
            if sw2["start"] - cw["start"] > 0.08 and sw2["start"] < cw["end"] and \
                    (cw["start"] - prev_end >= 0.2
                     or sw2["start"] - cw["start"] > 0.2):
                print(f"  song-words crosscheck {cw['word']} start "
                      f"{cw['start'] + args.song_start:.2f}->"
                      f"{sw2['start'] + args.song_start:.2f} (segment ASR)")
                cw["start"] = round(sw2["start"], 3); fixed += 1
            if abs(sw2["end"] - cw["end"]) > 0.08 and sw2["end"] > cw["start"]:
                cw["end"] = round(sw2["end"], 3)
        if fixed:
            print(f"  song-words crosscheck moved {fixed} word start(s)")
    (out / "take_words.json").write_text(json.dumps(take_words, indent=1))
    (out / "song_words.json").write_text(json.dumps(song_words, indent=1))

    if args.aligner == "fa":
        pairs = [(i, i) for i in range(len(song_words))]
        span = (0, len(take_words))
    elif args.no_sub_span:
        pairs = align_words(take_words, song_words)
        span = (0, len(take_words))
    else:
        pairs, span = select_take_span(take_words, song_words)
    matched = [(t, s) for t, s in pairs if t is not None and s is not None
               and norm(take_words[t]["word"]) and norm(take_words[t]["word"]) == norm(song_words[s]["word"])]
    # denominator counts extra take words INSIDE the chosen span:
    # hallucinated text must not hide behind song-only coverage.
    # Words outside the span are a discarded rendition/chatter,
    # reported below, not counted against alignment.
    align_frac = fa_align_frac if args.aligner == 'fa' else len(matched) / max(1, len(song_words), span[1] - span[0])
    print(f"words: take {len(take_words)} song {len(song_words)} "
          f"exact-matched {len(matched)} ({align_frac:.0%})")
    span_note = ""
    if span != (0, len(take_words)):
        pre = " ".join(w["word"] for w in take_words[:span[0]])
        post = " ".join(w["word"] for w in take_words[span[1]:])
        span_note = (f"SUB-SPAN selected take words {span[0]}..{span[1]-1} "
                     f"of {len(take_words)}; discarded "
                     f"prefix=[{pre}] suffix=[{post}]")
        print(span_note)
    for t, s in pairs:
        if t is None or s is None or \
                norm(take_words[t]["word"]) != norm(song_words[s]["word"]):
            print("  MISMATCH take=",
                  take_words[t]["word"] if t is not None else "-",
                  "song=", song_words[s]["word"] if s is not None else "-")

    if not matched:
        print("REJECTED: no exact-matched words — ASR failed on one side; "
              "supply --song-words/--take-words or fix the span",
              file=sys.stderr)
        return 4
    # every syllable = one anchor
    rows = []
    for mi, (t, s) in enumerate(matched):
        tw, sw = take_words[t], song_words[s]
        t_syl, s_syl = fa_syl.get(mi) or (syllable_onsets(tw, take_env, hop),
                                          syllable_onsets(sw, song_env, hop))
        if len(t_syl) != len(s_syl):  # same text => same split; guard anyway
            n = min(len(t_syl), len(s_syl))
            t_syl, s_syl = t_syl[:n], s_syl[:n]
        for si, ((txt, t_on), (_st, s_on)) in enumerate(zip(t_syl, s_syl)):
            rows.append({"syllable": txt, "word": norm(tw["word"]),
                         "_mi": mi, "_si": si,
                         "take_s": round(t_on, 3),
                         "song_rel_s": round(s_on, 3),
                         "song_s": round(args.song_start + s_on, 3)})
    rows.sort(key=lambda r: r["song_s"])
    # enforce strictly increasing syllable onsets; drop violators loudly
    clean, dropped = [], []
    for r in rows:
        if clean and (r["take_s"] <= clean[-1]["take_s"] + 0.02 or
                      r["song_s"] <= clean[-1]["song_s"] + 0.02):
            dropped.append(r)
        else:
            clean.append(r)
    for r in dropped:
        print(f"  DROPPED non-increasing anchor {r}")
    rows = clean
    kept = {(r["_mi"], r["_si"]) for r in rows}
    # typed segment plan: syllables + gap/breath dead-to-dead
    words_plan = []
    for mi, (t, s_) in enumerate(matched):
        tw, sw = take_words[t], song_words[s_]
        t_syl, s_syl = fa_syl.get(mi) or (syllable_onsets(tw, take_env, hop),
                                          syllable_onsets(sw, song_env, hop))
        n = min(len(t_syl), len(s_syl))
        syl_tagged = [(si, txt, t_on, args.song_start + s_on)
                      for si, ((txt, t_on), (_x, s_on))
                      in enumerate(zip(t_syl[:n], s_syl[:n]))
                      if (mi, si) in kept]
        syl = [(txt, t_on, s_on) for _si, txt, t_on, s_on in syl_tagged]
        syl_by_si = {si: (txt, t_on, s_on)
                     for si, txt, t_on, s_on in syl_tagged}
        if not syl:
            continue
        # SPLICE MAP + ENDPOINT ALIGNMENT (user, 2026-12-26):
        # take audio is lip-synced to its video, so take-audio FA
        # per-phoneme timing IS the video timing. Anchor BOTH
        # ENDPOINTS of EVERY phoneme: take phoneme start -> song
        # phoneme start AND take phoneme end -> song phoneme end.
        # Onset-only anchoring let phoneme durations ride one
        # squish ratio (a held vowel ending late, a coda clipped
        # early -- invisible until the next onset). Where a
        # phoneme end is contiguous with the next phoneme onset,
        # that onset anchor already IS the end anchor (spacing
        # guard dedups); where CTC blanks / sustain / word-final
        # release separate them, the end gets its own anchor.
        # Nucleus ends and word-final ends are mandatory (never
        # dropped: BAD there REJECTS); other endpoints drop only
        # if their segment speed is out of band, and both endpoint
        # errors are gate-measured below regardless.
        t_phon, s_phon = fa_phon.get(mi, ([], []))
        extra = []
        prev_t = prev_s = None
        n_ph = min(len(t_phon), len(s_phon))
        for pi, (tp, sp) in enumerate(zip(t_phon, s_phon)):
            si = tp["syllable"]
            if (mi, si) not in kept or si not in syl_by_si:
                continue
            txt0, t0, s0 = syl_by_si[si]
            later = [(t, ss) for _si2, _x, t, ss in syl_tagged
                     if _si2 > si]
            t_next = later[0][0] if later else tw["end"]
            s_next = later[0][1] if later else args.song_start + sw["end"]
            # (label, take_t, song_t, mandatory) for both endpoints;
            # syllable-onset start is already a mandatory anchor
            events = []
            if tp["syllable_onset"]:
                prev_t, prev_s = t0, s0
            else:
                events.append((f"{txt0}~{tp['phoneme']}",
                               tp["start"], args.song_start + sp["start"],
                               bool(tp["nucleus"])))
            events.append((f"{txt0}~{tp['phoneme']}~end",
                           tp["end"], args.song_start + sp["end"],
                           bool(tp["nucleus"]) or pi == n_ph - 1))
            for lab, t_ph, s_ph, mandatory in events:
                lo_t = prev_t if prev_t is not None else t0
                lo_s = prev_s if prev_s is not None else s0
                if t_ph - lo_t > 0.04 and s_ph - lo_s > 0.04 \
                        and t_next - t_ph > 0.04 \
                        and s_next - s_ph > 0.04:
                    extra.append((lab, t_ph, s_ph, mandatory))
                    prev_t, prev_s = t_ph, s_ph
        # Drop non-nucleus phoneme anchors whose segment speed is
        # out of a safe band: a coda onset 400ms before the next
        # syllable in the take but 80ms in the song (MV-22 S03
        # hell~L, 500%) cannot carry its own segment; merging it
        # into the nucleus segment keeps the splice honest and
        # its phoneme error is still gate-measured. Nucleus and
        # syllable onsets are never dropped -- if those are BAD,
        # the scene REJECTS.
        pts = [(txt, t, ss, True) for txt, t, ss in syl] + extra
        pts.sort(key=lambda x: x[2])
        pts.append(("__end__", tw["end"],
                    args.song_start + sw["end"], True))
        changed = True
        while changed:
            changed = False
            for i in range(len(pts) - 1):
                dt = pts[i + 1][1] - pts[i][1]
                ds = pts[i + 1][2] - pts[i][2]
                if ds <= 0.001:
                    continue
                speed = dt / ds
                if 0.30 <= speed <= 2.6:
                    continue
                # drop the non-mandatory end of the bad segment
                drop = None
                if not pts[i][3]:
                    drop = i
                elif i + 1 < len(pts) - 1 and not pts[i + 1][3]:
                    drop = i + 1
                if drop is not None:
                    print(f"  phoneme anchor dropped (segment "
                          f"{speed*100:.0f}%): {pts[drop][0]}")
                    pts.pop(drop); changed = True; break
        syl = [(txt, t, ss) for txt, t, ss, _m in pts[:-1]]
        words_plan.append({
            "word": tw["word"], "take_start": tw["start"],
            "take_end": tw["end"],
            "song_start": args.song_start + sw["start"],
            "song_end": args.song_start + sw["end"],
            "syllables": syl})
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(args.take)], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    take_dur = float(probe.stdout.strip()) if probe.returncode == 0 and probe.stdout.strip() else None
    # dead footage may use the breath next to a discarded rendition
    # but never the rendition itself
    take_floor = take_words[span[0] - 1]["end"] if span[0] > 0 else 0.0
    take_ceil = take_words[span[1]]["start"] if span[1] < len(take_words) else None
    c_gate = None
    if args.aligner == "fa":
        # C11 CORE (user 2026-12-26): alignment plan, warp and
        # hard gate in splice_plan.c, programmatically every
        # phoneme beginning/endpoint. Python is glue: FA model
        # inference above, mouth check + render below.
        binary = HERE / "splice_plan"
        if not binary.exists():
            run(["cc", "-O2", "-std=c11", "-Wall", "-Wextra",
                 "-o", str(binary), str(HERE / "splice_plan.c"), "-lm"])
        with open(out / "splice_input.csv", "w") as f:
            f.write("word_idx,word,phoneme,grapheme,syllable,nucleus,"
                    "vowel,syllable_onset,song_start,song_end,"
                    "take_start,take_end,word_song_start,word_song_end,"
                    "word_take_start,word_take_end\n")
            for mi, (t, s_) in enumerate(matched):
                tw, sw = take_words[t], song_words[s_]
                t_phon, s_phon = fa_phon.get(mi, ([], []))
                for tp, sp in zip(t_phon, s_phon):
                    f.write(
                        f"{mi},{norm(tw['word'])},{tp['phoneme']},"
                        f"{tp['grapheme']},{tp['syllable']},"
                        f"{int(tp['nucleus'])},{int(tp.get('vowel', 0))},"
                        f"{int(tp['syllable_onset'])},"
                        f"{args.song_start + sp['start']:.3f},"
                        f"{args.song_start + sp['end']:.3f},"
                        f"{tp['start']:.3f},{tp['end']:.3f},"
                        f"{args.song_start + sw['start']:.3f},"
                        f"{args.song_start + sw['end']:.3f},"
                        f"{tw['start']:.3f},{tw['end']:.3f}\n")
        r = subprocess.run(
            [str(binary), str(out / "splice_input.csv"),
             "--song-start", str(args.song_start),
             "--song-end", str(args.song_end),
             "--take-dur", str(take_dur or 0),
             "--align-frac", str(align_frac),
             "--fps", str(args.render_fps), "--out-dir", str(out)],
            capture_output=True, text=True, stdin=subprocess.DEVNULL)
        print(r.stdout.strip())
        if r.returncode not in (0, 4):
            raise SystemExit(f"splice_plan failed rc={r.returncode}: "
                             f"{r.stderr[-500:]}")
        c_gate = json.loads((out / "gate.json").read_text())
        anchors = []
        for line in open(out / "anchors.csv"):
            if line.startswith("#") or not line.strip():
                continue
            p = line.strip().split(",")
            anchors.append((float(p[0]), float(p[1]), p[2], p[3]))
        segments = []
        import csv as _csv
        for g in _csv.DictReader(open(out / "segments.csv")):
            g["song0"] = float(g["song0"]); g["song1"] = float(g["song1"])
            g["take0"] = float(g["take0"]); g["take1"] = float(g["take1"])
            g["speed_pct"] = float(g["speed_pct"])
            segments.append(g)
    else:
        anchors, segments = plan_segments(words_plan, args.song_start,
                                          args.song_end, take_dur,
                                          take_floor=take_floor,
                                          take_ceil=take_ceil,
                                          slow_floor=args.slow_floor)
    with open(out / "anchors.csv", "w") as f:
        f.write("# take_s,song_s,label,type (type = segment starting here)\n")
        for t_s, s_s, lab, typ in anchors:
            f.write(f"{t_s:.4f},{s_s:.4f},{lab},{typ}\n")
    with open(out / "segments.csv", "w") as f:
        f.write("label,type,policy,song0,song1,take0,take1,speed_pct,verdict\n")
        for g in segments:
            f.write(f"{g['label']},{g['type']},{g['policy']},{g['song0']:.3f},"
                    f"{g['song1']:.3f},{g['take0']:.3f},{g['take1']:.3f},"
                    f"{g['speed_pct']},{g['verdict']}\n")
    seg_table = segment_table_md(segments)
    (out / "segment_table.md").write_text(
        "# Per-segment speed table (syllable vs gap)\n\n" + seg_table + "\n")
    print(seg_table)
    slow_segs = [g for g in segments if "SLOW-" in g["verdict"]]
    if slow_segs:
        print(f"SLOW segments under {args.slow_floor * 100:g}% floor: "
              + ", ".join(f"{g['label']} {g['speed_pct']:g}%"
                          for g in slow_segs)
              + " (warn only; SLERM >=8x synthesis in render, "
                "tempo unchanged)")
    with open(out / "syllables.csv", "w") as f:
        f.write("syllable,word,take_s,song_rel_s,song_s\n")
        for r in rows:
            f.write(f"{r['syllable']},{r['word']},{r['take_s']},"
                    f"{r['song_rel_s']},{r['song_s']}\n")
    last_take = matched and take_words[matched[-1][0]]["end"]
    print(f"syllables anchored: {len(rows)} ({len(anchors)} typed anchors, "
          f"{sum(1 for g in segments if g['type'] != 'syllable')} gap/hold/cut segments)")

    warp_cmd = [str(HERE / "syl_warp"), str(out / "anchors.csv"),
                "--fps", str(args.render_fps), "--out", str(out / "framemap.csv"),
                "--slow-floor", str(args.slow_floor), "--linear"]
    if args.refuse_peak:
        warp_cmd.append("--peak-refuse")
    if c_gate is not None:
        bad = (c_gate["bad_syllable"] + c_gate["bad_gap"]) > 0
        print("C11 splice_plan: warp+gate in C core "
              f"(framemap/anchors/segments/gate.json in {out})")
    else:
        warp = run(warp_cmd)
        print(warp.stdout.strip())
        bad = not (re.search(r"BAD-SYLLABLE 0\b", warp.stdout)
                   and re.search(r"BAD-GAP 0\b", warp.stdout))

    # --- independent verification: mouth motion (not used in anchors)
    first_take = take_words[matched[0][0]]["start"]
    series = [s for s in mouth_series(args.take, roi, out, fps=args.fps, roi_end=roi_end)
              if first_take - 0.5 <= s[0] <= last_take + 0.1]
    # chosen rendition only: a discarded rendition's mouth peaks
    # must not pollute before/after errors (sub-span selection)
    with open(out / "mouth_series.csv", "w") as f:
        f.write("take_s,mouth_motion,roi_mean\n")
        for t_s, mv, mean in series:
            f.write(f"{t_s:.3f},{mv:.3f},{mean:.1f}\n")
    peaks = mouth_peaks(series)
    print(f"mouth-motion peaks: {len(peaks)} in ROI {roi}")

    fmap = []
    for line in open(out / "framemap.csv"):
        if line.startswith("#") or not line.strip():
            continue
        p = line.split(",")
        try:
            fmap.append((float(p[0]), float(p[1])))
        except ValueError:
            continue  # header
    song_ts = [r[0] for r in fmap]; take_ts = [r[1] for r in fmap]

    def after_time(take_t):
        """Song time at which a take event appears after warp."""
        return interp(take_t, take_ts, song_ts)

    table = ["| # | syllable | song onset (rel) | take onset | "
             "mouth peak err BEFORE (ms) | AFTER (ms) |",
             "|---|---|---|---|---|---|"]
    errs_b, errs_a = [], []
    # before: unwarped take aligned at its first syllable (a chosen
    # second rendition starts seconds in; placing it at song start
    # would fake a huge before-error)
    offset0 = rows[0]["take_s"] - rows[0]["song_rel_s"] if rows else 0.0
    for i, r in enumerate(rows):
        onset_rel = r["song_rel_s"]
        cand_b = [(abs(p[0] - onset_rel - offset0), p[0] - offset0) for p in peaks
                  if abs(p[0] - onset_rel - offset0) <= 0.35]
        cand_a = [(abs(after_time(p[0]) - args.song_start - onset_rel),
                   after_time(p[0]) - args.song_start) for p in peaks
                  if abs(after_time(p[0]) - args.song_start - onset_rel) <= 0.35]
        eb = (min(cand_b)[1] - onset_rel) * 1000 if cand_b else None
        ea = (min(cand_a)[1] - onset_rel) * 1000 if cand_a else None
        if eb is not None: errs_b.append(abs(eb))
        if ea is not None: errs_a.append(abs(ea))
        table.append(f"| {i+1} | {r['syllable']} ({r['word']}) | "
                     f"{onset_rel:.2f} | {r['take_s']:.2f} | "
                     f"{eb:+.0f} | {ea:+.0f} |" if eb is not None and ea is not None
                     else f"| {i+1} | {r['syllable']} ({r['word']}) | "
                          f"{onset_rel:.2f} | {r['take_s']:.2f} | "
                          f"{'no peak' if eb is None else f'{eb:+.0f}'} | "
                          f"{'no peak' if ea is None else f'{ea:+.0f}'} |")
    def stats(e):
        return (f"n={len(e)} median |err| {np.median(e):.0f}ms "
                f"mean {np.mean(e):.0f}ms max {np.max(e):.0f}ms") if e else "n=0"
    # correlation lag scan: mouth motion vs song envelope, before/after
    mt = np.array([s_[0] for s_ in series]); mv = np.array([s_[1] for s_ in series])
    def env_at(ts):
        out_v = []
        for t_ in ts:
            seg = song_x[max(0, int(t_ * sr)):int((t_ + 1/24) * sr)] \
                if 0 <= t_ < len(song_x) / sr else song_x[:0]
            out_v.append(float(np.sqrt((seg ** 2).mean())) if len(seg) else 0.0)
        return np.array(out_v)
    def lag_scan(vals, ts):
        def corr(lag):
            ev = env_at(ts + lag)
            if len(vals) < 3 or np.std(vals) < 1e-12 or np.std(ev) < 1e-12:
                return -1.0
            c = float(np.corrcoef(vals, ev)[0, 1])
            return c if math.isfinite(c) else -1.0
        return max(((corr(lag), lag) for lag in np.arange(-0.5, 0.51, 1/24)))
    cb = lag_scan(mv, mt - offset0)
    mv_after = np.interp(take_ts, mt, mv)
    ca = lag_scan(mv_after, np.array(song_ts) - args.song_start)
    # SyncNet-style windowed offset scan (protocol mirror, not LSE)
    onset_t, onset_v = audio_onset_series(song_x, sr, fps=args.fps)
    scan_b = windowed_offset_scan(mt - offset0, mv, onset_t, onset_v,
                                  fps=args.fps)
    scan_a = windowed_offset_scan(np.array(song_ts) - args.song_start,
                                  mv_after, onset_t, onset_v,
                                  fps=args.fps)
    def scan_line(tag, sc):
        if sc is None:
            return f"Windowed offset scan {tag}: too few usable windows\n"
        return (f"Windowed offset scan {tag}: best offset "
                f"{sc['offset_s']*1000:+.0f}ms (audio-mouth; 0=synced) "
                f"score {sc['score']:.2f} confidence {sc['confidence']:.2f} "
                f"distance {sc['distance']:.2f} per-window median "
                f"{sc['win_median_s']*1000:+.0f}ms IQR "
                f"{sc['win_iqr_s']*1000:.0f}ms ({sc['windows']} windows; "
                f"SyncNet-style protocol, hand features, NOT LSE-C/D)\n")
    # a confident windowed disagreement falsifies a usable verdict;
    # a confident near-zero scan supports but never certifies
    # scan falsifies only on a CONCLUSIVE mouth signal: with a
    # generic ROI the scan "confidently" disagreed on MV-22 S09
    # (score 0.29, corr 0.15) while the FA splice measured
    # phoneme median 1ms -- a wrong-ROI motion series is not
    # evidence against the take-audio splice (SAUCE/39)
    # CONCLUSIVE mouth evidence (fix-all 2026-12-26): generic-ROI
    # motion correlating 0.30-0.45 with the music envelope at the
    # +-500ms scan boundary, window IQR 375-583ms, is noise, not
    # falsification -- it rejected phoneme-perfect scenes
    # (MV-24 S19 median 0/p90 3/nucleus 10ms).  User law: take
    # audio ASR is the splice; mouth falsifies only when strong
    # AND consistent: corr>=0.45, lag inside scan range, scan
    # confidence>=0.25, per-window IQR<=250ms.  A real constant
    # take A/V offset shows exactly that signature.
    mouth_strong = bool(ca[0] >= 0.45 and abs(ca[1]) < 0.45
                        and scan_a and scan_a["confidence"] >= 0.25
                        and scan_a["win_iqr_s"] <= 0.25)
    scan_falsifies = bool(mouth_strong
                          and abs(scan_a["offset_s"]) > 2 / args.fps)
    scan_supports = bool(scan_a and scan_a["confidence"] >= 0.2
                         and scan_a["score"] >= 0.3
                         and abs(scan_a["offset_s"]) <= 1 / args.fps)
    corr_ok = all(math.isfinite(c[0]) for c in (cb, ca))
    # judge the AFTER number: max(before,after) called MV-24 S19
    # "usable" on before=0.30 while after=0.20 (2026-12-24 batch)
    inconclusive = (not corr_ok) or not mouth_strong
    lag_ok = corr_ok and abs(ca[1]) <= 2 / 24  # within 2 frames of 0
    summary = (((span_note + "\n") if span_note else "")
               + f"Mouth/envelope corr BEFORE: {cb[0]:.2f} at lag {cb[1]*1000:+.0f}ms; "
               f"AFTER: {ca[0]:.2f} at lag {ca[1]*1000:+.0f}ms\n"
               + scan_line("BEFORE", scan_b) + scan_line("AFTER", scan_a)
               + ("VERDICT: INCONCLUSIVE mouth verification (corr<0.3: face too "
                  "small/dark/bearded for ROI motion). Anchors are forced-"
                  "alignment syllable "
                  "exact by construction; do NOT claim measured lip-sync. "
                  "Eye/ear on render decides.\n" if inconclusive else
                  ("VERDICT: mouth signal usable AND after-lag near 0"
                   + (" BUT windowed scan confidently disagrees — does NOT "
                      "confirm sync; eye/ear decides.\n" if scan_falsifies
                      else ".\n") if lag_ok else
                  "VERDICT: mouth corr present but after-lag NOT near 0 — "
                  "does NOT confirm sync; eye/ear decides.\n"))
               + ("Windowed scan supports sync (confident, offset ~0); "
                  "supporting evidence only, not LSE-C/D certification.\n"
                  if scan_supports and not scan_falsifies else "")
               + f"Mouth-peak error BEFORE warp: {stats(errs_b)}\n"
               f"Mouth-peak error AFTER warp:  {stats(errs_a)}\n"
               f"Note: nearest-peak within ±350ms; ROI frame-diff is mouth "
               f"motion, not openness; head/camera motion leaks in. "
               f"Anchors came from forced-alignment syllable onsets, mouth peaks did "
               f"not, so this check is independent but coarse.")
    # --- PHONEME timing after warp (hard rule, ENDPOINT
    # ALIGNMENT): BOTH endpoints of every phoneme on the take,
    # pushed through the framemap, vs the same phoneme's start
    # AND end in the song. Anchored endpoints land ~0 by
    # construction; dropped/unanchored endpoints show the real
    # duration error onset-only anchoring used to hide. Both
    # endpoint errors feed the hard gate (thresholds unchanged).
    phon_rows, phon_errs, nucleus_errs = [], [], []
    end_errs = []
    for mi, (t, s_) in enumerate(matched):
        t_phon, s_phon = fa_phon.get(mi, ([], []))
        for tp, sp in zip(t_phon, s_phon):
            err_ms = (after_time(tp["start"])
                      - (args.song_start + sp["start"])) * 1000
            end_ms = (after_time(tp["end"])
                      - (args.song_start + sp["end"])) * 1000
            phon_errs.append(abs(err_ms))
            phon_errs.append(abs(end_ms))
            end_errs.append(abs(end_ms))
            if tp["nucleus"]:
                nucleus_errs.append(abs(err_ms))
                nucleus_errs.append(abs(end_ms))
            phon_rows.append(
                f"| {norm(take_words[t]['word'])} | {tp['grapheme']} "
                f"| {tp['phoneme']} | {tp['syllable']} "
                f"| {'nucleus' if tp['nucleus'] else ''} "
                f"| {sp['start']:.3f}-{sp['end']:.3f} "
                f"| {tp['start']:.3f}-{tp['end']:.3f} "
                f"| {err_ms:+.0f} | {end_ms:+.0f} |")
    with open(out / "phonemes.csv", "w") as f:
        f.write("word,grapheme,phoneme,syllable,nucleus,"
                "song_rel_s,take_s,err_after_ms,"
                "song_end_rel_s,take_end_s,end_err_after_ms\n")
        for mi, (t, s_) in enumerate(matched):
            t_phon, s_phon = fa_phon.get(mi, ([], []))
            for tp, sp in zip(t_phon, s_phon):
                err_ms = (after_time(tp["start"])
                          - (args.song_start + sp["start"])) * 1000
                end_ms = (after_time(tp["end"])
                          - (args.song_start + sp["end"])) * 1000
                f.write(f"{norm(take_words[t]['word'])},{tp['grapheme']},"
                        f"{tp['phoneme']},{tp['syllable']},"
                        f"{int(tp['nucleus'])},{sp['start']:.3f},"
                        f"{tp['start']:.3f},{err_ms:+.0f},"
                        f"{sp['end']:.3f},{tp['end']:.3f},{end_ms:+.0f}\n")
    phon_table = ("| word | grapheme | phoneme | syllable | | "
                  "song start-end (rel) | take start-end | "
                  "start err AFTER (ms) | end err AFTER (ms) |\n"
                  "|---|---|---|---|---|---|---|---|---|\n"
                  + "\n".join(phon_rows))
    if end_errs:
        print(f"ENDPOINT phoneme-end err after warp: n={len(end_errs)} "
              f"median |err| {np.median(end_errs):.0f}ms "
              f"max {np.max(end_errs):.0f}ms")
    # --- HARD GATE: not synced proper = REJECTED (default)
    sys.path.insert(0, str(HERE))
    import phoneme as _phoneme
    gate_pass, gate_reasons, gate_stats = _phoneme.hard_gate(
        bad=bad, align_frac=align_frac,
        mouth_inconclusive=inconclusive, mouth_lag_ok=lag_ok,
        scan_falsifies=scan_falsifies,
        peak_errs_ms=errs_a, n_syllables=len(rows),
        phon_errs_ms=phon_errs, nucleus_errs_ms=nucleus_errs)
    if c_gate is not None:
        # C11 core verdict is authoritative for plan/warp/phoneme
        # gate; mouth falsification can only downgrade it.
        gate_stats = {**gate_stats, **{
            k: c_gate[k] for k in
            ("phon_median_ms", "phon_p90_ms", "nucleus_max_ms",
             "n_phonemes", "bad_syllable", "bad_gap")}}
        if not c_gate["pass"]:
            # Reasons must carry the C numbers that actually
            # decided: the Python framemap-interp errors above
            # measure plateau/hold endpoints differently and
            # overstated rejections (MV-22 S17 reason said
            # nucleus 563ms, C gate measured 275ms; S25 said
            # 883ms vs 588ms). Mouth falsification reasons stay.
            gate_pass = False
            mouth_reasons = [r for r in gate_reasons
                             if r.startswith("mouth")
                             or r.startswith("windowed")]
            c_reasons = []
            if c_gate["bad_syllable"] + c_gate["bad_gap"]:
                c_reasons.append(
                    f"BAD-SYLLABLE {c_gate['bad_syllable']}/"
                    f"BAD-GAP {c_gate['bad_gap']}")
            if align_frac < 0.80:
                c_reasons.append(f"alignment {align_frac:.0%} < 80%")
                if standin:
                    c_reasons.append(
                        "STANDIN-MISMATCH missing "
                        f"{standin['missing_song_spans']} "
                        "(prompt exact line or split stand-in span; "
                        "same-prompt rerolls cannot pass)")
            if c_gate["phon_median_ms"] > 60:
                c_reasons.append(
                    f"phoneme median |err| "
                    f"{c_gate['phon_median_ms']:.0f}ms > 60ms")
            if c_gate["phon_p90_ms"] > 120:
                c_reasons.append(
                    f"phoneme p90 |err| "
                    f"{c_gate['phon_p90_ms']:.0f}ms > 120ms")
            if c_gate["nucleus_max_ms"] > 150:
                c_reasons.append(
                    f"worst nucleus phoneme |err| "
                    f"{c_gate['nucleus_max_ms']:.0f}ms > 150ms")
            gate_reasons = c_reasons + mouth_reasons
        elif c_gate["pass"] and not gate_pass and not (
                scan_falsifies or (not inconclusive and not lag_ok)):
            gate_pass = True
            gate_reasons = []
    print(f"PHONEME-GATE median={gate_stats['phon_median_ms']}ms "
          f"p90={gate_stats['phon_p90_ms']}ms "
          f"nucleus_max={gate_stats['nucleus_max_ms']}ms "
          f"n_phonemes={gate_stats['n_phonemes']} "
          f"peak_median={gate_stats['peak_median_ms']}ms "
          f"peak_coverage={gate_stats['peak_coverage']}")
    if gate_pass:
        print("HARD-GATE PASS: synced proper, measured "
              f"({gate_stats})")
    else:
        print("HARD-GATE REJECTED: " + "; ".join(gate_reasons))
    summary += ("\nHARD GATE: " + ("PASS" if gate_pass else
                "REJECTED -- " + "; ".join(gate_reasons))
                + f"\nGate stats: {gate_stats}\n")
    print(summary)
    (out / "error_table.md").write_text(
        "# Per-syllable error table\n\n" + "\n".join(table) +
        "\n\n# Per-phoneme error table (after warp)\n\n" + phon_table +
        "\n\n# Per-segment speed table (syllable vs gap)\n\n" +
        seg_table + "\n\n" + summary + "\n")

    # contact sheet of the take for ROI eyeball
    run(["ffmpeg", "-y", "-v", "error", "-i", str(args.take), "-vf",
         "fps=2,scale=320:180,tile=5x4", "-frames:v", "1",
         str(out / "contact.jpg")])

    refused = (bad or align_frac < 0.8) if args.allow_unverified \
        else not gate_pass
    if args.render and not (refused and args.skip_rejected_render):
        # a REJECTED run must not leave a deliverable-looking mp4:
        # render to <name>.REJECTED.mp4 for inspection only, and
        # fix_whole_mv never substitutes it (master span stays)
        render_out = args.render
        if refused:
            render_out = (args.render[:-4] + ".REJECTED.mp4"
                          if args.render.endswith(".mp4")
                          else args.render + ".REJECTED")
            print(f"REJECTED render written to {render_out} "
                  "(inspection only, never substituted)")
        render_cmd = [sys.executable, str(HERE / "render_retime.py"),
                      "--framemap", str(out / "framemap.csv"),
                      "--take", str(args.take), "--master", str(args.master),
                      "--out", str(render_out)]
        if args.slow_floor > 0:
            render_cmd += ["--slow-pct", str(args.slow_floor * 100)]
        r = run(render_cmd)
        print(r.stdout.strip())
        run(["ffmpeg", "-y", "-v", "error", "-i", str(render_out), "-vf",
             "fps=2,scale=320:180,tile=4x4", "-frames:v", "1",
             str(render_out) + ".contact.jpg"])

    if refused:
        print("REJECTED: not synced proper (hard gate) -- "
              + ("; ".join(gate_reasons) if gate_reasons else
                 "BAD-SYLLABLE/BAD-GAP or alignment <80%")
              + ". Scene stays at master timing, never substituted.",
              file=sys.stderr)
        return 4
    return 0


if __name__ == "__main__":
    sys.exit(main())
