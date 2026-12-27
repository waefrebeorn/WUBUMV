#!/usr/bin/env python3
"""Assemble a FULL music video: master timeline, fixed scenes swapped in.

Tiny per-scene clips are proof, not a deliverable (user verdict
2026-12-24). This stitches a complete MV: every scene span comes from
the master (action scenes, untouched content) except spans with a
fixed clip (syllable-synced singing scenes), which are substituted
frame-exactly. Master audio runs unbroken underneath.

Smoothness: every segment is motion-interpolated (ffmpeg minterpolate
mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=fdiff -- same settings as
render_retime.py) up to --fps-out (default 48 = 2x a 24fps master).
Original frames land on their exact timestamps; interpolated frames
sit between adjacent real frames only. This is smoothness, not an
effect: no fades, no ghost dissolves, no jump-cut repair, and
scene-change detection keeps interpolation from morphing across a
cut. Segments render in parallel (--jobs) because 720p mci runs
~10x realtime single-threaded.

Scenes CSV: scene,start_s,end_s,clip   (clip blank = use master;
clip path relative to cwd or absolute; clip is trimmed/padded by
last-frame clone to the exact span frame count, mismatch reported).

Usage:
  assemble_mv.py --master master.mp4 --scenes scenes.csv --out full.mp4
"""
import argparse, csv, json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INTERP = "mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=fdiff:scd_threshold=10"


def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        raise RuntimeError(f"{what} failed:\n" +
                           "\n".join(r.stderr.strip().splitlines()[-8:]))
    return r


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json",
             "-show_streams", "-show_format", str(path)], f"ffprobe {path}")
    info = json.loads(r.stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    fps = 0.0
    for key in ("avg_frame_rate", "r_frame_rate"):
        rate = v.get(key) or ""
        if "/" in rate and float(rate.split("/")[1]):
            fps = float(rate.split("/")[0]) / float(rate.split("/")[1])
            break
    return {"width": int(v["width"]), "height": int(v["height"]), "fps": fps,
            "duration": float(info["format"]["duration"]),
            "has_audio": any(s["codec_type"] == "audio"
                             for s in info["streams"])}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--master", required=True)
    ap.add_argument("--scenes", required=True, help="CSV scene,start_s,end_s,clip")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps-out", type=float, default=48.0)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--scratch", help="workspace scratch dir")
    ap.add_argument("--keep-scratch", action="store_true")
    args = ap.parse_args()
    master, out = Path(args.master), Path(args.out)
    if not (0 < args.fps_out <= 240) or not (1 <= args.jobs <= 16) or not (0 <= args.crf <= 51):
        raise SystemExit("fps-out/jobs/crf out of range")
    if out.resolve() == master.resolve():
        raise SystemExit("out must not overwrite master")
    if not master.is_file():
        raise SystemExit(f"missing master: {master}")
    minfo = probe(master)
    if not minfo["has_audio"]:
        raise SystemExit("master has no audio; a full MV needs the song")

    scenes = []
    with open(args.scenes, newline="") as f:
        for row in csv.DictReader(f):
            clip = (row.get("clip") or "").strip()
            scenes.append({"scene": row["scene"].strip(),
                           "start": float(row["start_s"]),
                           "end": float(row["end_s"]),
                           "clip": Path(clip) if clip else None})
    if not scenes:
        raise SystemExit("no scenes")
    scenes.sort(key=lambda s: s["start"])
    for a, b in zip(scenes, scenes[1:]):
        if abs(a["end"] - b["start"]) > 0.05:
            raise SystemExit(f"scene gap/overlap {a['scene']}->{b['scene']}: "
                             f"{a['end']} vs {b['start']} (spans must tile)")
    for s in scenes:
        if s["clip"]:
            if ".REJECTED." in s["clip"].name or ".REFUSED." in s["clip"].name or ".FLAWED" in s["clip"].name:
                raise SystemExit(f"{s['scene']}: refused/flawed clip must not ship: {s['clip']}")
            if s["clip"].resolve() == out.resolve():
                raise SystemExit("out must not overwrite a clip")
            if not s["clip"].is_file():
                raise SystemExit(f"{s['scene']}: missing clip {s['clip']}")
            cdur = probe(s["clip"])["duration"]
            span = s["end"] - s["start"]
            if abs(cdur - span) > 0.12:
                raise SystemExit(f"{s['scene']}: clip duration {cdur:.2f}s vs span {span:.2f}s mismatch >0.12s (clip must start at scene start; "
                             "lead-in desync hides in this guard)")
    # Frame counts from cumulative timeline POSITION, not per-scene
    # span rounding: round(span*fps) per scene accumulates rounding
    # drift against the unbroken audio (up to ~250ms over a video,
    # measured 2026-12-25). Position-based counts keep every scene
    # start within half an output frame of its song time; a tiling
    # gap is absorbed by the previous segment's tail pad.
    t0 = scenes[0]["start"]
    for i, s in enumerate(scenes):
        nxt = scenes[i + 1]["start"] if i + 1 < len(scenes) else s["end"]
        s["frames"] = round((nxt - t0) * args.fps_out) - round((s["start"] - t0) * args.fps_out)

    scratch = Path(args.scratch) if args.scratch else \
        ROOT / ".scratch" / f"assemble_mv-{os.getpid()}"
    marker = scratch / ".assemble_mv-scratch"
    if scratch.exists() and any(scratch.iterdir()) and not marker.exists():
        raise SystemExit(f"scratch {scratch} exists and is not ours")
    if scratch.exists() and marker.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    marker.write_text("assemble_mv scratch; safe to delete\n")
    try:
        def segment(i_s):
            i, s = i_s
            seg = scratch / f"seg_{i:03d}.mp4"
            src = s["clip"] or master
            # Clips rendered at fps_out pass through untouched:
            # re-minterpolating them restarted interpolation at
            # every segment boundary and duplicated/froze frames
            # there (full-MV repeat_frac 3.4%, freeze run 32 frames,
            # measured 2026-12-26). Only master spans (24fps)
            # interpolate up.
            clip_fps = probe(s["clip"])["fps"] if s["clip"] else 0.0
            interp = "" if s["clip"] and abs(clip_fps - args.fps_out) < 0.01 \
                else f"minterpolate=fps={args.fps_out:g}:{INTERP},"
            vf = (f"scale={minfo['width']}:{minfo['height']}:force_original_aspect_ratio=decrease,"
                  f"pad={minfo['width']}:{minfo['height']}:(ow-iw)/2:(oh-ih)/2,"
                  f"{interp}")
            cmd = ["ffmpeg", "-v", "error", "-y"]
            if not s["clip"]:
                # Input-seek to the master frame BOUNDARY at/before
                # scene start, interpolate, then trim the offset
                # frames. Seeking straight to a non-grid start
                # discards the covering frame and concat-copy eats
                # the offset: every such scene played 0-41.7ms early
                # against the audio (measured 2026-12-25).
                mfps = minfo["fps"] or 24.0
                seek = int(s["start"] * mfps) / mfps
                off = round((s["start"] - seek) * args.fps_out)
                cmd += ["-ss", f"{seek:.6f}"]
                if off:
                    vf += f"trim=start_frame={off},setpts=PTS-STARTPTS,"
            vf += "tpad=stop_mode=clone:stop_duration=2"
            cmd += ["-i", str(src), "-vf", vf, "-frames:v", str(s["frames"]),
                    "-an", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", str(args.crf), "-pix_fmt", "yuv420p", str(seg)]
            run(cmd, f"segment {s['scene']}")
            return seg

        with ThreadPoolExecutor(max_workers=args.jobs) as ex:
            segs = list(ex.map(segment, enumerate(scenes)))
        lst = scratch / "concat.txt"
        lst.write_text("".join(f"file '{p.resolve()}'\n" for p in segs))
        out.parent.mkdir(parents=True, exist_ok=True)
        total = scenes[-1]["end"] - scenes[0]["start"]
        run(["ffmpeg", "-v", "error", "-y",
             "-f", "concat", "-safe", "0", "-i", str(lst),
             "-ss", f"{scenes[0]['start']:.6f}", "-i", str(master),
             "-map", "0:v:0", "-map", "1:a:0",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-t", f"{total:.6f}", "-movflags", "+faststart", str(out)],
            "concat + master audio")
        oinfo = probe(out)
        fixed = [s["scene"] for s in scenes if s["clip"]]
        print(f"assembled: {out}")
        print(f"scenes: {len(scenes)} ({len(fixed)} fixed substituted: "
              f"{','.join(fixed) or 'none'}) | {args.fps_out:g} fps "
              f"minterpolate mci/aobmc | duration {oinfo['duration']:.2f}s "
              f"(timeline {total:.2f}s) | {oinfo['width']}x{oinfo['height']}")
        if abs(oinfo["duration"] - total) > 0.25:
            print("WARNING output duration differs from scene timeline",
                  file=sys.stderr)
    finally:
        if args.keep_scratch:
            print(f"scratch kept: {scratch}", file=sys.stderr)
        else:
            shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    main()
