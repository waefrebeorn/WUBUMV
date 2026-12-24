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
    return {"width": int(v["width"]), "height": int(v["height"]),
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
            if ".REFUSED." in s["clip"].name or ".FLAWED" in s["clip"].name:
                raise SystemExit(f"{s['scene']}: refused/flawed clip must not ship: {s['clip']}")
            if s["clip"].resolve() == out.resolve():
                raise SystemExit("out must not overwrite a clip")
            if not s["clip"].is_file():
                raise SystemExit(f"{s['scene']}: missing clip {s['clip']}")
            cdur = probe(s["clip"])["duration"]
            span = s["end"] - s["start"]
            if abs(cdur - span) > 0.25:
                raise SystemExit(f"{s['scene']}: clip duration {cdur:.2f}s vs span {span:.2f}s mismatch >0.25s")
        s["frames"] = round((s["end"] - s["start"]) * args.fps_out)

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
            vf = (f"scale={minfo['width']}:{minfo['height']}:force_original_aspect_ratio=decrease,"
                  f"pad={minfo['width']}:{minfo['height']}:(ow-iw)/2:(oh-ih)/2,"
                  f"minterpolate=fps={args.fps_out:g}:{INTERP},"
                  f"tpad=stop_mode=clone:stop_duration=2")
            cmd = ["ffmpeg", "-v", "error", "-y"]
            if not s["clip"]:
                cmd += ["-ss", f"{s['start']:.6f}"]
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
