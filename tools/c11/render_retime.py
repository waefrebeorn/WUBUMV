#!/usr/bin/env python3
"""Retime a take to the master timeline via a framemap.csv from syl_warp.

framemap.csv (song_s,take_s,speed_pct) -> retimed mp4:
  1. extract every take frame to jpg in a workspace scratch dir
  2. for each output frame, pick the take frame at its mapped take_s
  3. encode the mapped jpg sequence with the master's audio and length

Scratch lives in the workspace (never /tmp) and is removed on exit.

Jump-cut hiding (user verdict 2026-12-24: gap trim hard cut = "noooo"):
framemap discontinuities (gap trims/cuts, take_s jumps far beyond the
local per-frame delta) are rendered as a morph blend, not a hard cut.
Over --morph-frames output frames centered on the join, the pre-cut
stream (continued at its local speed) crossfades with smoothstep alpha
into the post-cut stream (started early at its local speed) -- the
CPU-feasible form of Premiere's Morph Cut (Keenable research
2026-12-24: morph cut / frame interpolation is the standard talking-
head jump-cut fix; plain dissolve ghosts, optical flow/RIFE needs GPU
this shard lacks). --morph-frames 0 restores the hard cut.
"""
import argparse, json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True)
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
    num, den = v.get("avg_frame_rate", v["r_frame_rate"]).split("/")
    fps = float(num) / float(den) if float(den) else 0.0
    return {
        "fps": fps,
        "width": int(v["width"]),
        "height": int(v["height"]),
        "has_audio": a is not None,
    }


def load_framemap(path):
    rows = []
    for lineno, line in enumerate(Path(path).read_text().splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [p.strip() for p in s.split(",")]
        try:
            song_s, take_s = float(parts[0]), float(parts[1])
            speed = float(parts[2]) if len(parts) > 2 and parts[2] else 100.0
        except (ValueError, IndexError):
            if not rows:
                continue  # header row
            raise SystemExit(f"framemap row {lineno} is not numeric: {line!r}")
        if not all(math.isfinite(x) for x in (song_s, take_s, speed)):
            raise SystemExit(f"framemap row {lineno}: non-finite value: {line!r}")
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
    ap.add_argument("--morph-frames", type=int, default=8,
                    help="morph-blend window (output frames) hiding framemap "
                         "jump cuts from gap trims (default 8, 0 = hard cut)")
    args = ap.parse_args()

    framemap, take, master, out = map(Path, (args.framemap, args.take, args.master, args.out))
    for p in (framemap, take, master):
        if not p.is_file():
            raise SystemExit(f"missing input: {p}")
    rows = load_framemap(framemap)

    fps = args.fps if args.fps else infer_fps(rows)
    if not math.isfinite(fps) or fps <= 0:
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
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)

    try:
        src_dir = scratch / "src"
        out_dir = scratch / "out"
        src_dir.mkdir()
        out_dir.mkdir()

        run(["ffmpeg", "-v", "error", "-i", str(take), "-fps_mode", "passthrough",
             "-q:v", "1", str(src_dir / "f_%06d.jpg")], "extract take frames")
        src_frames = sorted(src_dir.glob("f_*.jpg"))
        if not src_frames:
            raise RuntimeError("no frames extracted from take")

        def src_idx(take_s):
            return max(0, min(len(src_frames) - 1, round(take_s * take_info["fps"])))

        # Detect jump cuts: take_s delta far beyond local per-frame motion.
        deltas_t = [rows[i][1] - rows[i - 1][1] for i in range(1, len(rows))]
        pos = sorted(d for d in deltas_t if d > 0)
        med = pos[len(pos) // 4] if pos else 1.0 / fps  # low quartile: cuts skew median
        cuts = [i for i in range(1, len(rows))
                if abs(deltas_t[i - 1]) > max(2.5 * med, 3.0 / take_info["fps"])]
        morph = {}  # output index -> (pre_take_s, post_take_s, alpha)
        W = max(0, args.morph_frames)
        if W and cuts:
            for c in cuts:
                pre_rate = deltas_t[c - 2] if c >= 2 and abs(deltas_t[c - 2]) <= 2.5 * med else med
                post_rate = deltas_t[c] if c < len(deltas_t) and abs(deltas_t[c]) <= 2.5 * med else med
                for j in range(max(0, c - W // 2), min(len(rows), c + (W - W // 2))):
                    a = (j - (c - W // 2) + 0.5) / W
                    a = a * a * (3 - 2 * a)  # smoothstep
                    morph[j] = (rows[c - 1][1] + (j - (c - 1)) * pre_rate,
                                rows[c][1] + (j - c) * post_rate, a)
            print(f"jump cuts hidden by morph blend ({W} frames): "
                  + ", ".join(f"song {rows[c][0]:.2f}s jump {deltas_t[c-1]:+.2f}s"
                              for c in cuts))

        mapped = []
        for i, (song_s, take_s, _speed) in enumerate(rows):
            idx = src_idx(take_s)
            dst = out_dir / f"m_{i:06d}.jpg"
            if i in morph:
                from PIL import Image
                pre_s, post_s, alpha = morph[i]
                pre = Image.open(src_frames[src_idx(pre_s)]).convert("RGB")
                post = Image.open(src_frames[src_idx(post_s)]).convert("RGB")
                if post.size != pre.size:
                    post = post.resize(pre.size)
                Image.blend(pre, post, alpha).save(dst, quality=95)
            else:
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
            w, h = master_info["width"], master_info["height"]
            filters.append(f"scale={w}:{h}:force_original_aspect_ratio=decrease")
            filters.append(f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2")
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

        dur = len(rows) / fps
        print(f"retimed: {out}")
        print(f"frames: {len(rows)} at {fps:g} fps ({dur:.2f}s) | take {len(src_frames)} frames @ "
              f"{take_info['fps']:g} fps | audio: {'master' if master_info['has_audio'] else 'none'}")
        print(f"mapped source frames: {mapped[0]}..{mapped[-1]} "
              f"({len(set(mapped))} unique)"
              + (f" | song start {rows[0][0]:.2f}s" if rows[0][0] > 0 else ""))
    finally:
        if args.keep_scratch:
            print(f"scratch kept: {scratch}", file=sys.stderr)
        else:
            shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    main()
