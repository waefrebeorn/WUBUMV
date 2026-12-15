#!/usr/bin/env python3
"""Pairwise visual similarity between takes — catches 'unique file, same shot'.

    python take_similarity.py <takes-dir> [--t 2.2] [--floor 25]

One frame per take, 64x36 greyscale, mean absolute difference (0-255). Reference points
from a real 34-take set: median pair ~62; the closest pair 6.7 (two files, one picture);
pairs under ~25 read as the same shot on screen.

This is a FLOOR, not proof of variety. A cut built to a 21.6 minimum still had five of
twelve sampled frames on the same street: a flat cel figure on a repeated background
barely moves the pixels however different the take is. Passing the floor means "go look",
not "distinct" — confirm with scripts/contact_sheet.py, which is what the eye checks.

Use it before building: a cut whose shots are all variations of one composition looks like
the same take repeated, however distinct the filenames are.
"""
import argparse
import itertools
import pathlib
import subprocess

import numpy as np

FF = r"C:/Users/eman5/wubu/tools/bin/ffmpeg.exe"


def thumb(path, t=2.2, w=64, h=36):
    raw = subprocess.run([FF, "-v", "error", "-ss", str(t), "-i", str(path), "-frames:v", "1",
                          "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    if len(raw) < w * h:
        return None
    return np.frombuffer(raw[:w * h], dtype=np.uint8).astype(np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("takes_dir")
    ap.add_argument("--t", default=2.2, type=float)
    ap.add_argument("--floor", default=25.0, type=float)
    args = ap.parse_args()

    thumbs = {}
    for p in sorted(pathlib.Path(args.takes_dir).glob("*.mp4")):
        v = thumb(p, args.t)
        if v is not None:
            thumbs[p.stem] = v
    print(f"{len(thumbs)} takes hashed")
    if len(thumbs) < 2:
        return

    pairs = sorted((float(np.abs(thumbs[a] - thumbs[b]).mean()), a, b)
                   for a, b in itertools.combinations(thumbs, 2))
    print("closest pairs (mean abs difference /255):")
    for mad, a, b in pairs[:12]:
        print(f"  {mad:6.2f}  {a:20} {b}" + ("   <-- same shot" if mad < args.floor else ""))
    print(f"median pair distance: {np.median([p[0] for p in pairs]):.2f}")
    print(f"pairs under floor {args.floor}: {sum(1 for p in pairs if p[0] < args.floor)}")


if __name__ == "__main__":
    main()
