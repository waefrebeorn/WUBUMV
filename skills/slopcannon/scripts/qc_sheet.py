#!/usr/bin/env python3
"""qc_sheet.py — tile sample frames into one contact sheet and flag flat frames.

Usage
  # per-take identity sheet: 2 frames per take, tiled vertically
  python qc_sheet.py --out takes.png --frames 1.0,3.6 takes/mv*.mp4

  # master audit: N evenly spaced frames, 4 across
  python qc_sheet.py --out master.png --master masters/x.mp4 --count 12 --cols 4

Why a script and not ad-hoc ffmpeg: the check that matters is *looking* at frames, and the
one editorial failure that slips past every numeric gate is a runtime made of flat colour
(the "solid brown with subtitles" rejection). This prints a per-frame mean/stddev and marks
anything under STD_FLAT as FLAT, so a card-built cut announces itself in the same pass as the
visual review.

Frames are exported at --width pixels wide with no upscaling of judgement: read identity
(hair line, mustache, shirt placket) at >=430 px, because a hairline disappears at 260 px and
a mic shadow reads as hair.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

STD_FLAT = 12.0


def frame(video: Path, ts: float, width: int, out: Path) -> Path:
    subprocess.run(
        [os.environ.get("FFMPEG", "ffmpeg"), "-v", "error", "-y", "-ss", f"{ts:.3f}",
         "-i", str(video), "-frames:v", "1", "-vf", f"scale={width}:-2", str(out)],
        check=True)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("videos", nargs="*")
    ap.add_argument("--master")
    ap.add_argument("--count", type=int, default=12)
    ap.add_argument("--frames", default="1.0,3.6",
                    help="comma-separated timestamps for per-take mode")
    ap.add_argument("--width", type=int, default=430)
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    tmp = Path(a.out).parent / "_qc_frames"
    tmp.mkdir(parents=True, exist_ok=True)

    jobs = []  # (label, path, ts)
    if a.master:
        dur = float(subprocess.run(
            [os.environ.get("FFPROBE", "ffprobe"), "-v", "error", "-show_entries",
             "format=duration", "-of", "csv=p=0", a.master],
            capture_output=True, text=True, check=True).stdout.strip())
        count = max(2, a.count)
        for i in range(count):
            ts = round(3.0 + i * (dur - 6.0) / max(1, count - 1), 1)
            jobs.append((f"{ts:g}s", Path(a.master), ts))
    else:
        stamps = [float(x) for x in a.frames.split(",") if x.strip()]
        for v in a.videos:
            for ts in stamps:
                jobs.append((f"{Path(v).stem}@{ts:g}", Path(v), ts))

    if not jobs:
        print("no inputs", file=sys.stderr)
        return 2

    ims, flags = [], []
    for i, (label, video, ts) in enumerate(jobs):
        p = frame(video, ts, a.width, tmp / f"f{i:03d}.png")
        im = Image.open(p)
        arr = np.asarray(im).astype(float)
        flat = arr.std() < STD_FLAT
        flags.append(f"{label:<28} mean={arr.mean():6.1f} std={arr.std():5.1f}"
                     + ("  <-- FLAT" if flat else ""))
        ims.append(im)

    w, h = ims[0].size
    cols = max(1, a.cols)
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (w * cols, h * rows), (12, 12, 12))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    sheet.save(a.out)

    print("\n".join(flags))
    print(f"sheet: {a.out}  {sheet.size[0]}x{sheet.size[1]}  ({len(ims)} frames)")
    flat_count = sum(1 for f in flags if "FLAT" in f)
    if flat_count:
        print(f"WARNING: {flat_count} flat frame(s) — a cut made of cards reads as 'no video'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
