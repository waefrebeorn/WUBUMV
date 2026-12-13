#!/usr/bin/env python3
"""MV-32 forced-alignment cross-check: torchaudio MMS-FA on the vocal stem.

Aligns the full sheet text (normalised) to work/swing/vocals_16k.wav with
torchaudio.pipelines.MMS_FA, then compares per-word start times against
SONG_WORDS_FA.json (WhisperX primary). Writes
work/qc/mms_fa_crosscheck.json + prints median |d| / p95 / worst words.
"""
import json, os, re, sys
import torch
import torchaudio

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
VOC16 = os.path.join(PROJ, "work/swing/vocals_16k.wav")
FA = os.path.join(PROJ, "SONG_WORDS_FA.json")
OUT = os.path.join(PROJ, "work/qc/mms_fa_crosscheck.json")

def norm_text(lines):
    out = []
    for ln in lines:
        t = re.sub(r"[^a-z0-9' ]", "", ln.lower())
        out.append(t)
    return " ".join(out)

def main():
    bundle = torchaudio.pipelines.MMS_FA
    model = bundle.get_model()
    tokenizer = bundle.get_tokenizer()
    waveform, sr = torchaudio.load(VOC16)
    assert sr == 16000, sr
    # sheet text, one line per line, in order
    sheet = []
    for raw in open(os.path.join(PROJ, "lyrics.txt")):
        s = raw.strip()
        if s and not (s.startswith("[") and s.endswith("]")):
            sheet.append(s)
    transcript = norm_text(sheet)
    print("aligning with MMS-FA...", flush=True)
    with torch.inference_mode():
        emission, _ = model(waveform)
        tokens = tokenizer(transcript)
        alignments, scores = torchaudio.functional.forced_align(
            emission, tokens, blank=0)
    # token -> word boundaries: tokens include separators; rebuild words
    # via the tokenizer's decode of token spans (word = run of non-space
    # tokens). MMS_FA tokenizer returns one token per char + word separator
    # handling; use the alignment frame indices directly.
    # Simpler robust path: take per-token times, group by word boundaries
    # in the transcript string.
    frame_dur = 1.0 / 50.0  # MMS_FA emits at 50 Hz
    # alignments: list of (token, start_frame, end_frame, score)
    words = []
    cur = ""
    cur_start = None
    for tok, s, e, sc in alignments:
        ch = tokenizer.decode([tok])
        if ch == " " or ch == "|":
            if cur:
                words.append({"word": cur, "start": round(cur_start * frame_dur, 3),
                              "end": round(e * frame_dur, 3)})
                cur = ""
            continue
        if cur == "":
            cur_start = s
        cur += ch
    if cur:
        words.append({"word": cur, "start": round(cur_start * frame_dur, 3),
                      "end": round(alignments[-1][2] * frame_dur, 3)})
    print(f"MMS-FA words: {len(words)}", flush=True)

    fa = json.load(open(FA))
    fa_words = [w for w in fa["words"] if w["start"] is not None]
    diffs = []
    pairs = []
    n = min(len(words), len(fa_words))
    for i in range(n):
        d = abs(words[i]["start"] - fa_words[i]["start"])
        diffs.append(d)
        pairs.append({"word": fa_words[i]["word"],
                      "whisperx_start": fa_words[i]["start"],
                      "mms_start": words[i]["start"], "abs_diff": round(d, 3)})
    diffs.sort()
    med = diffs[len(diffs) // 2] if diffs else None
    p95 = diffs[int(len(diffs) * 0.95)] if diffs else None
    print(f"compared {n} words: median |d|={med:.3f}s p95={p95:.3f}s "
          f"max={diffs[-1]:.3f}s", flush=True)
    worst = sorted(pairs, key=lambda p: -p["abs_diff"])[:15]
    for w in worst:
        print("  WORST:", w, flush=True)
    json.dump({"method": "torchaudio MMS_FA on vocal stem vs WhisperX primary",
               "compared": n, "median_abs_diff_s": med, "p95_s": p95,
               "max_s": diffs[-1] if diffs else None,
               "pairs": pairs, "worst": worst,
               "mms_words": words}, open(OUT, "w"), indent=1)
    print("WROTE", OUT, flush=True)

if __name__ == "__main__":
    main()
