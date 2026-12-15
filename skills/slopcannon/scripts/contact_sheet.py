#!/usr/bin/env python3
"""Contact sheet of a finished cut — the gate that actually catches repeated shots.

    python contact_sheet.py <master.mp4> [--at 9.5,20,31,...] [--n 12] [--out sheet.png]
    python contact_sheet.py <master.mp4> --from-plan work/plan.py   # one frame per slot

Samples frames across the cut, tiles them into a grid and prints the path plus each tile's
timestamp, so the frames can be read against the lyric sheet. A per-frame similarity number
cannot tell two shots of the same room apart; twelve frames side by side can, in one look.

What to check on the sheet, in this order:
  1. two tiles sharing a room/background (the repeat the user actually notices);
  2. the caption on each tile against the lyric sheet's wording;
  3. the shot staged for that line (wall line -> a wall, wake-up line -> waking).
"""
import argparse
import importlib.util
import pathlib
import subprocess

from PIL import Image

FF = r"C:/Users/eman5/wubu/tools/bin/ffmpeg.exe"


def grab(master, t, out, w=420):
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(master),
                    "-frames:v", "1", "-vf", f"scale={w}:-2", str(out)], check=True)
    return Image.open(out)


def plan_times(plan_path):
    spec = importlib.util.spec_from_file_location("plan", plan_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return [round((s0 + s1) / 2, 3) for _, s0, s1, _ in mod.SLOTS]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("master")
    ap.add_argument("--at", default=None, help="comma-separated seconds")
    ap.add_argument("--from-plan", default=None, help="plan.py: one frame per slot midpoint")
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    master = pathlib.Path(args.master)
    if args.from_plan:
        times = plan_times(args.from_plan)
    elif args.at:
        times = [float(x) for x in args.at.split(",")]
    else:
        dur = float(subprocess.run([FF.replace("ffmpeg", "ffprobe"), "-v", "error",
                                    "-show_entries", "format=duration", "-of", "csv=p=0",
                                    str(master)], capture_output=True, text=True).stdout.strip())
        times = [round(dur * (i + 0.5) / args.n, 3) for i in range(args.n)]

    tmp = master.parent / "_sheet_tmp"
    tmp.mkdir(exist_ok=True)
    tiles = [grab(master, t, tmp / f"{i:03d}.png") for i, t in enumerate(times)]
    w, h = tiles[0].size
    cols = min(args.cols, len(tiles))
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (w * cols, h * rows))
    for i, im in enumerate(tiles):
        sheet.paste(im, ((i % cols) * w, (i // cols) * h))
    out = pathlib.Path(args.out) if args.out else master.parent / (master.stem + "_sheet.png")
    sheet.save(out)
    print(out)
    print("tiles (left to right, top to bottom): " + ", ".join(f"{t:g}s" for t in times))


if __name__ == "__main__":
    main()
