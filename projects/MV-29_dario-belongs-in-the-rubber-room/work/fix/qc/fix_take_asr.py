#!/usr/bin/env python3
"""MV-29 FIX volley-3 take ASR — house config via detection-research g7_check.transcribe.
Usage: python3 fix_take_asr.py stem [stem ...]  (stem = mv29_s07_fix2)
Writes work/fix/qc/<stem>_asr.json in the volley-1/2 fix format."""
import json, os, sys
sys.path.insert(0, "/home/hatch/workspace/wubutv-network/musicvideo/detection-research/g7_wrong_lyric")
import g7_check

P = "/home/hatch/workspace/wubutv-network/musicvideo/MV-29_dario-belongs-in-the-rubber-room"
QC = os.path.join(P, "work/fix/qc")
TAKES = os.path.join(P, "work/fix/takes")

def main():
    for stem in sys.argv[1:]:
        out = os.path.join(QC, stem + "_asr.json")
        if os.path.exists(out):
            print(stem, "cached", flush=True); continue
        src = os.path.join(TAKES, stem + ".mp4")
        segs_raw = g7_check.transcribe(src)
        segments = []
        for sg in segs_raw:
            segments.append({
                "start": sg["start"], "end": sg["end"], "text": sg["text"],
                "avg_logprob": sg["avg_logprob"],
                "no_speech_prob": sg.get("no_speech_prob"),
                "words": [{"word": w["word"], "start": w["start"], "end": w["end"],
                           "probability": w["probability"]} for w in sg["words"]],
            })
        tmp = out + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"file": stem + ".mp4", "segments": segments}, f, indent=1)
        os.rename(tmp, out)
        print(stem, "segs", len(segments), "|", " / ".join(sg["text"] for sg in segments), flush=True)

if __name__ == "__main__":
    main()
