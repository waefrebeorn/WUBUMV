#!/usr/bin/env python3
"""Measure retime stutter in a video (and optionally its framemap).

Stutter from nearest-frame picking shows up as an irregular adjacent
frame-difference pattern: repeated frames (diff ~0) alternating with
double steps (diff ~2x), even when the speed curve itself is smooth.
Metrics (video decoded downscaled to 160x90 gray, mean abs diff):

  repeat_frac   fraction of adjacent pairs with diff < repeat_eps
                (near-identical frames: the freeze half of stutter)
  jump_frac     fraction with diff > jump_k * median nonzero diff
                (double-step / dropped-frame half)
  diff_cv       std/mean of nonzero diffs (motion-step unevenness;
                lower = smoother; natural motion is not 0)
  longest_run   longest run of repeated frames
  step_cv       (framemap only) std/mean of per-output-frame take_s
                steps after nearest-frame quantization at take fps,
                vs the ideal smooth steps -- quantization unevenness

Usage: stutter_metrics.py clip.mp4 [more.mp4 ...] [--framemap fm.csv
       --take-fps 24] [--json]
Compare the same scene rendered --interp off vs auto: repeat_frac and
diff_cv should fall sharply; jump_frac should not rise (interpolation
must not invent jumps). A static scene legitimately has high
repeat_frac -- compare like with like, never an absolute threshold.
"""
import argparse, json, math, statistics, subprocess, sys
from pathlib import Path

W, H = 160, 90


def frame_diffs(path):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path),
         "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
        capture_output=True, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        raise SystemExit(f"ffmpeg failed on {path}: {r.stderr.decode()[-400:]}")
    n = W * H
    nframes = len(r.stdout) // n
    if nframes < 2:
        raise SystemExit(f"{path}: fewer than 2 frames")
    try:
        import numpy as np
        a = np.frombuffer(r.stdout[:nframes * n], dtype=np.uint8)
        a = a.reshape(nframes, n).astype(np.int16)
        return [float(x) for x in np.abs(np.diff(a, axis=0)).mean(axis=1)]
    except ImportError:
        frames = [r.stdout[i:i + n] for i in range(0, nframes * n, n)]
        return [sum(abs(x - y) for x, y in zip(a, b)) / n
                for a, b in zip(frames, frames[1:])]


def probe_fps(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0",
         str(path)], capture_output=True, text=True,
        stdin=subprocess.DEVNULL)
    try:
        num, den = r.stdout.strip().split("/")
        return float(num) / float(den) if float(den) else 24.0
    except (ValueError, ZeroDivisionError):
        return 24.0


def metrics(path, repeat_eps=None, jump_k=2.5):
    # repeat_eps calibrated at 24fps; adjacent-frame diff scales
    # ~1/fps, so scale eps or 48fps renders false-fail on
    # near-identical (not repeated) interpolated frames
    # (MV-22 S24: rep 0.152 @eps0.35, exact-repeat 0.004).
    fps = probe_fps(path)
    if repeat_eps is None:
        repeat_eps = 0.35 * 24.0 / fps if fps > 0 else 0.35
    d = frame_diffs(path)
    nz = [x for x in d if x >= repeat_eps]
    med = statistics.median(nz) if nz else 0.0
    run = longest = 0
    for x in d:
        run = run + 1 if x < repeat_eps else 0
        longest = max(longest, run)
    return {
        "file": str(path), "frames": len(d) + 1, "fps": round(fps, 2),
        "repeat_frac": round(sum(x < repeat_eps for x in d) / len(d), 4),
        "jump_frac": round(sum(x > jump_k * med for x in d) / len(d), 4) if med else 0.0,
        "diff_cv": round(statistics.pstdev(nz) / statistics.mean(nz), 4) if len(nz) > 1 else 0.0,
        # CV over ALL diffs incl. repeats: the headline smoothness
        # number (nonzero-only CV rises when repeats become small
        # real steps, which is the fix working, not failing)
        "diff_cv_all": round(statistics.pstdev(d) / statistics.mean(d), 4) if statistics.mean(d) else 0.0,
        "mean_diff": round(statistics.mean(d), 3),
        "median_nonzero_diff": round(med, 3),
        "longest_repeat_run": longest,
        # pop: cut-sized spike inside a scene (diff > 6x median
        # nonzero AND > 8 gray levels): jump-pop detector. Real
        # scene cuts inside a take count too -- named, not hidden.
        "pop_frac": round(sum(x > 6 * med and x > 8.0 for x in d)
                          / len(d), 4) if med else 0.0,
        "pop_count": sum(x > 6 * med and x > 8.0 for x in d) if med else 0,
        "max_diff_ratio": round(max(d) / med, 2) if med else 0.0,
    }


def smoothness_verdict(m):
    """Render smoothness gate (user verdict 2026-12-26: jittery/
    popping/stuttering does not ship as PASS-quality). Thresholds
    from measured 2026-12-26 renders: good scene clips repeat
    <=1.6%, longest run <=2; the bad full assembly repeat 3.4%,
    freeze run 32. Gate: repeat_frac > 3% OR longest run >= 6
    frames (freeze) OR pop_frac > 1% => SMOOTHNESS-FAIL.
    Static scenes: mean_diff < 0.5 exempts repeat (nothing moves;
    repeats are the content, not stutter)."""
    fails = []
    if m["mean_diff"] >= 0.5 and m["repeat_frac"] > 0.03:
        fails.append(f"repeat_frac {m['repeat_frac']:.3f} > 0.03")
    if m["longest_repeat_run"] >= 6:
        fails.append(f"freeze run {m['longest_repeat_run']} frames >= 6")
    if m["pop_frac"] > 0.01:
        fails.append(f"pop_frac {m['pop_frac']:.3f} > 0.01 "
                     f"({m['pop_count']} pops)")
    return ("SMOOTHNESS-FAIL: " + "; ".join(fails)) if fails else "smooth"


def framemap_steps(path, take_fps):
    rows = []
    for line in Path(path).read_text().splitlines():
        parts = [p.strip() for p in line.split(",")]
        try:
            rows.append((float(parts[0]), float(parts[1]),
                         float(parts[2]) if len(parts) > 2 and parts[2] else 100.0))
        except (ValueError, IndexError):
            continue  # header
    ideal = [rows[i][1] - rows[i - 1][1] for i in range(1, len(rows))]
    quant = [round(rows[i][1] * take_fps) - round(rows[i - 1][1] * take_fps)
             for i in range(1, len(rows))]
    speeds = [r[2] for r in rows]
    def cv(xs):
        xs = [x for x in xs if x > 0]
        return round(statistics.pstdev(xs) / statistics.mean(xs), 4) if len(xs) > 1 else 0.0
    return {
        "framemap": str(path), "rows": len(rows),
        "speed_min_pct": min(speeds), "speed_max_pct": max(speeds),
        "speed_cv": cv(speeds),
        "ideal_step_cv": cv(ideal),
        "quantized_step_cv": cv([q / take_fps for q in quant]),
        "quantized_repeat_frac": round(sum(q == 0 for q in quant) / len(quant), 4),
        "quantized_drop_frac": round(sum(q >= 2 for q in quant) / len(quant), 4),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("videos", nargs="+")
    ap.add_argument("--framemap", help="also report framemap step quantization")
    ap.add_argument("--take-fps", type=float, default=24.0)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    out = [metrics(v) for v in args.videos]
    fm = framemap_steps(args.framemap, args.take_fps) if args.framemap else None
    if args.json:
        print(json.dumps({"videos": out, "framemap": fm}, indent=1))
        return
    cols = ["frames", "repeat_frac", "jump_frac", "pop_frac",
            "diff_cv_all", "mean_diff", "longest_repeat_run"]
    print(f"{'file':<44}" + "".join(f"{c:>14}" for c in cols))
    for m in out:
        print(f"{Path(m['file']).name[:43]:<44}"
              + "".join(f"{m[c]:>14}" for c in cols)
              + f"  {smoothness_verdict(m)}")
    if fm:
        print("framemap:", " ".join(f"{k}={v}" for k, v in fm.items()
                                    if k != "framemap"))


if __name__ == "__main__":
    main()
