#!/usr/bin/env python3
"""MV-32 FA cross-check: MMS-FA (primary) vs chunked faster-whisper ASR.

Greedy in-order matching of ASR words to sheet words (normalised equality),
then |start_MMS - start_ASR| stats. Roles: MMS-FA is primary because
WhisperX stalled in pyannote VAD (work/qc/whisperx_stalled.log).
Writes work/qc/fa_crosscheck.json.
"""
import json, os, re

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
FA = os.path.join(PROJ, "SONG_WORDS_FA.json")
ASR = os.path.join(PROJ, "work/qc/asr_stem_words.json")
OUT = os.path.join(PROJ, "work/qc/fa_crosscheck.json")

def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())

def main():
    fa = json.load(open(FA))
    asr = json.load(open(ASR))
    sheet_words = [w for w in fa["words"] if w["start"] is not None]
    asr_words = asr["words"]
    pairs, diffs = [], []
    j = 0
    for sw in sheet_words:
        target = norm(sw["word"])
        # scan forward from j for the next ASR word with the same norm form
        k = j
        found = None
        while k < min(j + 6, len(asr_words)):
            if norm(asr_words[k]["word"]) == target:
                found = k
                break
            k += 1
        if found is not None:
            d = abs(sw["start"] - asr_words[found]["start"])
            diffs.append(d)
            pairs.append({"word": sw["word"], "line": sw["line"],
                          "mms_start": sw["start"],
                          "asr_start": asr_words[found]["start"],
                          "abs_diff": round(d, 3)})
            j = found + 1
    diffs.sort()
    n = len(diffs)
    med = diffs[n // 2] if n else None
    p95 = diffs[int(n * 0.95)] if n else None
    within = sum(1 for d in diffs if d <= 0.15)
    worst = sorted(pairs, key=lambda p: -p["abs_diff"])[:15]
    out = {"method": "MMS-FA primary vs chunked faster-whisper large-v3-turbo "
                     "ASR on the same Demucs vocal stem; greedy in-order "
                     "word matching (window 6)",
           "sheet_words": len(sheet_words), "asr_words": len(asr_words),
           "matched": n, "median_abs_diff_s": med, "p95_s": p95,
           "max_s": diffs[-1] if diffs else None,
           "within_150ms": within,
           "within_150ms_pct": round(100.0 * within / n, 1) if n else None,
           "pairs": pairs, "worst": worst}
    json.dump(out, open(OUT, "w"), indent=1)
    print(f"matched {n}/{len(sheet_words)} sheet words; median |d|={med}s "
          f"p95={p95}s max={diffs[-1] if diffs else None}s; "
          f"within 150ms: {within} ({out['within_150ms_pct']}%)")
    for w in worst[:8]:
        print("  WORST:", w)
    print("WROTE", OUT)

if __name__ == "__main__":
    main()
