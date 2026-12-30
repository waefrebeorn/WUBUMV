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


def pop_indices(d):
    """Isolated cut-sized spikes only (2026-12-26): diff > 8
    gray AND > 6x LOCAL median (+-24 frames) AND > 2.5x both
    neighbours. Sustained fast motion (MV-22 S06 early diff
    ~9 vs global median 0.95 from its slow tail) is motion,
    not a pop; a global-median detector flagged 35 false
    pops there and hid the real in-take cuts (S03 diff 56)."""
    out = []
    for i, x in enumerate(d):
        if x <= 8.0:
            continue
        lo, hi = max(0, i - 24), min(len(d), i + 25)
        window = [d[j] for j in range(lo, hi) if j != i]
        local = statistics.median(window) if window else 0.0
        neigh = max(d[i - 1] if i > 0 else 0.0,
                    d[i + 1] if i + 1 < len(d) else 0.0)
        if x > 6 * local and x > 2.5 * neigh:
            out.append(i)
    return out


def metrics_from_diffs(d, fps, repeat_eps=None, jump_k=2.5,
                       exclude=(), speeds=None):
    if repeat_eps is None:
        repeat_eps = 0.35 * 24.0 / fps if fps > 0 else 0.35
    excl = set(exclude)
    # per-frame repeat eps scales with planned speed: a 27%
    # sustain legitimately steps ~0.14x the natural diff --
    # counting it as repeat flags slow motion as stutter
    # (MV-22 S06 tail). Stutter is repeats ABOVE speed-expected.
    def eps_i(i):
        if speeds and i < len(speeds):
            return repeat_eps * min(1.0, max(0.15, abs(speeds[i]) / 100.0))
        return repeat_eps
    dd = [x for i, x in enumerate(d) if i not in excl]
    nz = [x for i, x in enumerate(d)
          if i not in excl and x >= eps_i(i)]
    med = statistics.median(nz) if nz else 0.0
    run = longest = 0
    for i, x in enumerate(d):
        if i in excl:
            run = 0
            continue
        run = run + 1 if x < eps_i(i) else 0
        longest = max(longest, run)
    pops = [i for i in pop_indices(d) if i not in excl]
    return {
        "frames": len(d) + 1, "fps": round(fps, 2),
        "repeat_frac": round(sum(1 for i, x in enumerate(d) if i not in excl and x < eps_i(i)) / len(dd), 4) if dd else 0.0,
        "jump_frac": round(sum(x > jump_k * med for x in dd) / len(dd), 4) if med else 0.0,
        "diff_cv": round(statistics.pstdev(nz) / statistics.mean(nz), 4) if len(nz) > 1 else 0.0,
        "diff_cv_all": round(statistics.pstdev(dd) / statistics.mean(dd), 4) if dd and statistics.mean(dd) else 0.0,
        "mean_diff": round(statistics.mean(dd), 3) if dd else 0.0,
        "median_nonzero_diff": round(med, 3),
        "longest_repeat_run": longest,
        "pop_frac": round(len(pops) / len(dd), 4) if dd else 0.0,
        "pop_count": len(pops),
        "pop_at_s": [round(i / fps, 2) for i in pops] if fps else [],
        "max_diff_ratio": round(max(dd) / med, 2) if med and dd else 0.0,
    }


def metrics(path, repeat_eps=None, jump_k=2.5, speeds=None,
            exclude_times=()):
    # exclude_times: deliberate cut boundaries (seconds). A pop AT
    # an intentional angle/creative cut is editing, not stutter;
    # in-take pops still count. Repeat/freeze still measured on
    # every other frame, so this cannot hide a freeze.
    # repeat_eps calibrated at 24fps; adjacent-frame diff scales
    # ~1/fps, so scale eps or 48fps renders false-fail on
    # near-identical (not repeated) interpolated frames
    # (MV-22 S24: rep 0.152 @eps0.35, exact-repeat 0.004).
    fps = probe_fps(path)
    d = frame_diffs(path)
    excl = [round(t * fps) - 1 for t in exclude_times
            if 0 < round(t * fps) <= len(d)]
    m = metrics_from_diffs(d, fps, repeat_eps, jump_k, speeds=speeds,
                           exclude=excl)
    m["excluded_cuts"] = len(excl)
    m["file"] = str(path)
    return m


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
    ap.add_argument("--exclude-times", default="",
                    help="comma-separated deliberate cut times (s); "
                         "pops at those cuts are editing, not stutter")
    args = ap.parse_args()
    excl = [float(x) for x in args.exclude_times.split(",") if x]
    out = [metrics(v, exclude_times=excl) for v in args.videos]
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
