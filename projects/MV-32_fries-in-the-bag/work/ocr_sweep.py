#!/usr/bin/env python3
"""OCR the baked karaoke lyrics from MV-32 track.mp4 1fps crops.
Reads work/frames_full/c_NNN.png (824x520 crops of the lyric band),
runs RapidOCR, writes work/qc/ocr_lines.json:
  per-second entries: {t, lines: [text...]} (raw OCR lines, score>=0.5)
and prints a deduped window list: distinct visible-line-sets with time ranges.
"""
import json, os, sys
from rapidocr_onnxruntime import RapidOCR

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
FRAMES = os.path.join(PROJ, "work/frames_full")
OUT = os.path.join(PROJ, "work/qc/ocr_lines.json")

engine = RapidOCR()
per_second = []
for i in range(1, 173):
    path = os.path.join(FRAMES, f"c_{i:03d}.png")
    if not os.path.exists(path):
        continue
    result, _ = engine(path)
    lines = []
    if result:
        for box, text, score in result:
            if score >= 0.5:
                lines.append(text.strip())
    per_second.append({"t": i - 1, "lines": lines})
    if (i - 1) % 20 == 0:
        print(f"t={i-1}s done", flush=True)

with open(OUT, "w") as f:
    json.dump(per_second, f, indent=1)

# dedupe consecutive identical line-sets into windows
windows = []
cur = None
for entry in per_second:
    key = tuple(entry["lines"])
    if cur and cur["lines"] == key:
        cur["end"] = entry["t"]
    else:
        if cur:
            windows.append(cur)
        cur = {"start": entry["t"], "end": entry["t"], "lines": key}
if cur:
    windows.append(cur)

print(f"\n{len(per_second)} frames OCR'd, {len(windows)} distinct windows")
for w in windows:
    print(f"{w['start']:3d}-{w['end']:3d}s | {' / '.join(w['lines'])}")
