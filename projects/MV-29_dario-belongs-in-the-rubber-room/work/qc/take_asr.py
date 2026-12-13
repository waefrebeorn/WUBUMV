#!/usr/bin/env python3
"""MV-28 take ASR — house config via detection-research g7_check.transcribe.
Usage: python3 take_asr.py stem [stem ...]   (stem = mv29_s03_t1)
Writes work/qc/<stem>_asr.json {segments, sung} — sung = words passing
the house screen (segment avg_logprob >= -1.0 AND word prob >= 0.5).
Checkpointed: existing JSONs are skipped."""
import json, os, sys
sys.path.insert(0, "/home/hatch/workspace/wubutv-network/musicvideo/detection-research/g7_wrong_lyric")
import g7_check

P = "/home/hatch/workspace/wubutv-network/musicvideo/MV-29_dario-belongs-in-the-rubber-room"
QC = os.path.join(P, "work/qc")

def main():
    for stem in sys.argv[1:]:
        out = os.path.join(QC, stem + "_asr.json")
        if os.path.exists(out):
            print(stem, "cached", flush=True); continue
        src = os.path.join(P, "takes", stem + ".mp4")
        segs_raw = g7_check.transcribe(src)
        segments, sung = [], []
        for sg in segs_raw:
            words = [{"w": w["word"], "s": w["start"], "e": w["end"], "p": w["probability"]}
                     for w in sg["words"]]
            segments.append({"s": sg["start"], "e": sg["end"],
                             "avg_logprob": sg["avg_logprob"],
                             "text": sg["text"], "words": words})
            if sg["avg_logprob"] >= -1.0:
                sung += [w for w in words if w["p"] >= 0.5]
        json.dump({"segments": segments, "sung": sung}, open(out, "w"), indent=1)
        print(stem, "segs", len(segments), "sung", len(sung),
              "|", " / ".join(sg["text"] for sg in segments), flush=True)

if __name__ == "__main__":
    main()
