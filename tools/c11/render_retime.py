#!/usr/bin/env python3
"""Retime a take to the master timeline via a framemap.csv from syl_warp.

framemap.csv (song_s,take_s,speed_pct) -> retimed mp4:
  1. extract every take frame to jpg in a workspace scratch dir
  2. for each output frame, pick the take frame at its mapped take_s
  3. encode the mapped jpg sequence with the master's audio and length

Scratch lives in the workspace (never /tmp) and is removed on exit.

TIME MORPHING ONLY (user verdicts 2026-12-24: jump cut "noooo",
crossfade "FADE EWWW", then "stuttery syncing... need natural frame
interpolation not choppy"). Gap dead time is solved upstream in
syl_warp/syllable_sync as a smooth speed ramp through the gap
footage, so a correct framemap is continuous. A discontinuity here
is a planner bug: reported loudly, never papered over with a fade.

STUTTER FIX (2026-12-24): nearest-frame picking repeats frames
whenever speed < 100% and drops them above, in an irregular pattern
(0,1,1,2,2,3...) -- that quantization IS the stutter. So the take
span the framemap actually uses is first upsampled with ffmpeg
minterpolate (mi_mode=mci, mc_mode=aobmc, vsbmc=1, scd=fdiff:
motion-compensated interpolation between ADJACENT real frames only,
scene-change detection stops it morphing across a cut), then each
output frame picks the nearest upsampled frame at its mapped take_s.
Interpolation is for smoothness only: it happens on the source
timeline before mapping, so a framemap jump still jumps (no fade, no
ghost dissolve, no jump-cut repair), and original frames pass
through at their own timestamps. Factor is adaptive: the slowest
speed in the framemap sets it (25% -> 4x, 50% -> 2x, >=100% -> 1x
pure frames), capped by --interp-max-factor. --interp off restores
pure nearest-frame picking. Measure with stutter_metrics.py.
"""
import argparse, json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        tail = "\n".join(r.stderr.strip().splitlines()[-8:])
        raise RuntimeError(f"{what} failed (ffmpeg exit {r.returncode}):\n{tail}")
    return r


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json",
             "-show_streams", "-show_format", str(path)], f"ffprobe {path}")
    info = json.loads(r.stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        raise RuntimeError(f"{path}: no video stream")
    fps = 0.0
    for key in ("avg_frame_rate", "r_frame_rate"):
        rate = v.get(key) or ""
        if "/" in rate:
            num, den = rate.split("/", 1)
            if float(den):
                fps = float(num) / float(den)
                break
    try:
        width, height = int(v["width"]), int(v["height"])
    except (KeyError, TypeError, ValueError):
        raise RuntimeError(f"{path}: video stream has no usable dimensions")
    return {
        "fps": fps,
        "width": width,
        "height": height,
        "has_audio": a is not None,
    }


def load_framemap(path):
    rows = []
    for lineno, line in enumerate(Path(path).read_text().splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [p.strip() for p in s.split(",")]
        if not rows and parts[0].lower().startswith("song"):
            continue  # header row (only a real header is skippable)
        if len(parts) < 2 or len(parts) > 3:
            raise SystemExit(f"framemap row {lineno}: want song_s,take_s[,speed_pct]: {line!r}")
        try:
            song_s, take_s = float(parts[0]), float(parts[1])
            speed = float(parts[2]) if len(parts) > 2 and parts[2] else 100.0
        except ValueError:
            raise SystemExit(f"framemap row {lineno} is not numeric: {line!r}")
        if not all(math.isfinite(x) for x in (song_s, take_s, speed)):
            raise SystemExit(f"framemap row {lineno}: non-finite value: {line!r}")
        if song_s < 0 or take_s < 0 or speed < 0:
            raise SystemExit(f"framemap row {lineno}: negative value: {line!r}")
        rows.append((song_s, take_s, speed))
    if len(rows) < 2:
        raise SystemExit("framemap needs at least 2 rows")
    for i in range(1, len(rows)):
        if rows[i][0] <= rows[i - 1][0]:
            raise SystemExit(f"framemap song_s not increasing at row {i + 1}")
    return rows


def infer_fps(rows):
    span = rows[-1][0] - rows[0][0]
    fps = (len(rows) - 1) / span
    rounded = round(fps)
    # framemap song_s is printed to 4 decimals; snap near-integer rates
    if rounded > 0 and abs(fps - rounded) <= 0.001 * rounded:
        return float(rounded)
    return fps


def check_scratch(path):
    resolved = path.resolve()
    tmp = Path(tempfile.gettempdir()).resolve()
    if resolved == tmp or tmp in resolved.parents:
        raise SystemExit(f"scratch must be inside the workspace, not {tmp}: {resolved}")
    return resolved


def main():
    ap = argparse.ArgumentParser(
        description="Retime take.mp4 to the master timeline using framemap.csv "
                    "(song_s,take_s,speed_pct from syl_warp).")
    ap.add_argument("--framemap", required=True, help="framemap.csv from syl_warp")
    ap.add_argument("--take", required=True, help="take video to retime")
    ap.add_argument("--master", required=True, help="master video (audio source, size reference)")
    ap.add_argument("--out", required=True, help="retimed mp4 output path")
    ap.add_argument("--fps", type=float, help="output fps (default: inferred from framemap)")
    ap.add_argument("--scratch", help="workspace scratch dir (default: .scratch/render_retime-<pid>)")
    ap.add_argument("--keep-scratch", action="store_true", help="do not delete scratch on exit")
    ap.add_argument("--keep-size", action="store_true",
                    help="keep the take resolution instead of matching the master")
    ap.add_argument("--crf", type=int, default=18, help="x264 CRF (default 18)")
    ap.add_argument("--audio-bitrate", default="192k", help="AAC bitrate (default 192k)")
    ap.add_argument("--interp", choices=("auto", "off"), default="auto",
                    help="motion-compensated frame interpolation of the take "
                         "before mapping (default auto: factor from slowest "
                         "framemap speed; off = pure nearest frames, stuttery)")
    ap.add_argument("--interp-max-factor", type=int, default=4,
                    help="cap on interpolation factor (default 4; 720p mci "
                         "runs ~10x realtime per synthesized frame set)")
    args = ap.parse_args()

    framemap, take, master, out = map(Path, (args.framemap, args.take, args.master, args.out))
    for p in (framemap, take, master):
        if not p.is_file():
            raise SystemExit(f"missing input: {p}")
    rows = load_framemap(framemap)

    if out.resolve() in {p.resolve() for p in (framemap, take, master)}:
        raise SystemExit(f"--out {out} would overwrite an input")
    if not (0 <= args.crf <= 51):
        raise SystemExit(f"bad --crf {args.crf} (want 0..51)")
    fps = args.fps if args.fps else infer_fps(rows)
    if not math.isfinite(fps) or fps <= 0 or fps > 1000:
        raise SystemExit(f"bad fps: {fps}")
    deltas = [rows[i][0] - rows[i - 1][0] for i in range(1, len(rows))]
    nominal = 1.0 / fps
    if max(abs(d - nominal) for d in deltas) > 0.02 * nominal:
        raise SystemExit("framemap song_s rows are not evenly spaced at "
                         f"{fps:g} fps; pass --fps to match the framemap")

    take_info = probe(take)
    master_info = probe(master)
    if take_info["fps"] <= 0:
        raise SystemExit(f"cannot determine take frame rate: {take}")

    scratch = check_scratch(
        Path(args.scratch) if args.scratch else ROOT / ".scratch" / f"render_retime-{os.getpid()}")
    # NEVER rmtree a directory we did not create: --scratch pointing at
    # an existing tree (workspace, repo) used to delete it wholesale.
    marker = scratch / ".render_retime-scratch"
    scratch_preexisting = scratch.exists()
    if scratch_preexisting and any(scratch.iterdir()) and not marker.exists():
        raise SystemExit(f"scratch {scratch} exists and is not ours; refusing to delete it")
    if scratch_preexisting and marker.exists():
        shutil.rmtree(scratch)
        scratch_preexisting = False
    scratch.mkdir(parents=True, exist_ok=True)
    marker.write_text("render_retime scratch; safe to delete\n")

    try:
        src_dir = scratch / "src"
        out_dir = scratch / "out"
        src_dir.mkdir()
        out_dir.mkdir()

        # Interpolation factor from the slowest mapped speed: output
        # step is speed/100 source frames; factor >= 100/min_speed
        # makes every output step >= 1 upsampled frame (no repeats).
        speeds = [v for _s, _t, v in rows if v > 0]
        min_speed = min(speeds) if speeds else 100.0
        factor = 1
        if args.interp == "auto" and min_speed < 100.0:
            factor = max(1, min(args.interp_max_factor,
                                math.ceil(100.0 / min_speed)))
        src_fps = take_info["fps"] * factor
        # align trim to the take frame grid so extracted frame 0 has a
        # known timestamp (take_lo) and src_idx stays exact
        take_lo = max(0.0, (math.floor(min(t for _s, t, _v in rows)
                                       * take_info["fps"]) - 1)
                      / take_info["fps"])
        take_hi = max(t for _s, t, _v in rows) + 1.0 / take_info["fps"]
        extract = ["ffmpeg", "-v", "error", "-i", str(take),
                   "-ss", f"{take_lo:.6f}", "-t", f"{take_hi - take_lo:.6f}"]
        if factor > 1:
            extract += ["-vf", f"minterpolate=fps={src_fps:.6f}:mi_mode=mci:"
                               "mc_mode=aobmc:vsbmc=1:scd=fdiff:scd_threshold=10"]
        extract += ["-fps_mode", "passthrough", "-q:v", "1",
                    str(src_dir / "f_%06d.jpg")]
        run(extract, "extract take frames")
        src_frames = sorted(src_dir.glob("f_*.jpg"))
        if not src_frames:
            raise RuntimeError("no frames extracted from take")

        def src_idx(take_s):
            return max(0, min(len(src_frames) - 1,
                              round((take_s - take_lo) * src_fps)))

        # TIME MORPHING ONLY: no blend/fade/ghost ever. A framemap
        # discontinuity is a planner bug (gap not time-morphed);
        # report it loudly, render pure frames.
        deltas_t = [rows[i][1] - rows[i - 1][1] for i in range(1, len(rows))]
        # expected step from the framemap speed column: a time-morph
        # gap legitimately steps 2.4x natural mid-ramp; a jump cut
        # steps far beyond what its own speed column claims
        cuts = []
        for i in range(1, len(rows)):
            expected = max(rows[i][2], rows[i - 1][2]) / 100.0 / fps
            if abs(deltas_t[i - 1]) > expected + max(1.0 / take_info["fps"], 0.35 * expected):
                cuts.append(i)
        for c in cuts:
            print(f"WARNING framemap jump cut at song {rows[c][0]:.2f}s "
                  f"(take jump {deltas_t[c-1]:+.2f}s): gap was not "
                  f"time-morphed; replan with syl_warp/syllable_sync. "
                  f"Rendering pure frames, no fade.", file=sys.stderr)

        clamped = sum(1 for _s, t_s, _v in rows
                      if round((t_s - take_lo) * src_fps) >= len(src_frames))
        if clamped:
            print(f"WARNING {clamped} framemap row(s) map past the take's "
                  f"last frame and will freeze on it", file=sys.stderr)
        mapped = []
        for i, (song_s, take_s, _speed) in enumerate(rows):
            idx = src_idx(take_s)
            dst = out_dir / f"m_{i:06d}.jpg"
            try:
                os.link(src_frames[idx], dst)
            except OSError:
                os.symlink(src_frames[idx], dst)
            mapped.append(idx)

        out.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-v", "error", "-y",
               "-framerate", f"{fps:.6f}", "-i", str(out_dir / "m_%06d.jpg")]
        audio_seek = rows[0][0]
        if master_info["has_audio"]:
            if audio_seek > 0:
                cmd += ["-ss", f"{audio_seek:.6f}"]
            cmd += ["-i", str(master)]
        filters = []
        if not args.keep_size and (take_info["width"], take_info["height"]) != (
                master_info["width"], master_info["height"]):
            w = master_info["width"] // 2 * 2  # yuv420p needs even dims
            h = master_info["height"] // 2 * 2
            filters.append(f"scale={w}:{h}:force_original_aspect_ratio=decrease")
            filters.append(f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2")
        elif take_info["width"] % 2 or take_info["height"] % 2:
            filters.append("pad=ceil(iw/2)*2:ceil(ih/2)*2")
        if filters:
            cmd += ["-vf", ",".join(filters)]
        cmd += ["-map", "0:v:0"]
        if master_info["has_audio"]:
            cmd += ["-map", "1:a:0"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
                "-pix_fmt", "yuv420p"]
        if master_info["has_audio"]:
            cmd += ["-c:a", "aac", "-b:a", args.audio_bitrate]
        cmd += ["-shortest", "-movflags", "+faststart", str(out)]
        run(cmd, "encode retimed video")

        if len(rows) > 10 and len(set(mapped)) <= 2:
            print("WARNING mapped source frames are (near-)frozen: "
                  "check anchors column order (take_s,song_s)", file=sys.stderr)
        dur = len(rows) / fps
        print(f"retimed: {out}")
        print(f"frames: {len(rows)} at {fps:g} fps ({dur:.2f}s) | take {len(src_frames)} frames @ "
              f"{take_info['fps']:g} fps | audio: {'master' if master_info['has_audio'] else 'none'}")
        print(f"interp: {'off (pure frames)' if factor == 1 else f'minterpolate mci/aobmc x{factor} -> {src_fps:g} fps'}"
              f" | slowest speed {min_speed:g}%")
        print(f"mapped source frames: {mapped[0]}..{mapped[-1]} "
              f"({len(set(mapped))} unique)"
              + (f" | song start {rows[0][0]:.2f}s" if rows[0][0] > 0 else ""))
    finally:
        if args.keep_scratch:
            print(f"scratch kept: {scratch}", file=sys.stderr)
        elif scratch_preexisting:
            # caller-owned empty dir: remove only what we put in it
            for child in scratch.iterdir():
                shutil.rmtree(child, ignore_errors=True) if child.is_dir() \
                    else child.unlink(missing_ok=True)
        else:
            shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    main()
