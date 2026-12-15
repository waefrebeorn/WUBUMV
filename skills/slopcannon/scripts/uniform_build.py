#!/usr/bin/env python3

"""Uniform 1.0x segment builder + master mux for a Slopcannon cut.

Use when the whole cut plays at native speed (no sung-word PCHIP warp needed).
Every segment is forced to exactly round(s1*24) - round(s0*24) frames, the count is
verified with -count_frames, and the concat is muxed under the untouched track with the
caption layer burned. Fails loudly instead of shipping a drifted master.

Usage:
  python uniform_build.py plan.json [V01 V02 ...]
  python uniform_build.py plan.json --no-master

plan.json:
{
  "project": "C:/path/to/project",        # takes/ and masters/ live here
  "song":    "C:/path/to/track.wav",
  "captions": "work/kinetic.ass",          # relative to project/work
  "fps": 24,
  "out": "masters/<name>.mp4",
  "slots": [["V01", 0.0, 4.091, {"take": "slug_t1", "t0": 0.4, "note": "..."}], ...]
}

Checks run before any encode: every take exists, every t0 + slot <= take duration, the
slot grid is contiguous, and the caption file's last event ends within 1 s of the track.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

FF = "ffmpeg"
FP = "ffprobe"


def probe_duration(path, stream="a:0"):
    out = subprocess.run([FP, "-v", "error", "-select_streams", stream,
                          "-show_entries", "stream=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    if not out:
        out = subprocess.run([FP, "-v", "error", "-show_entries", "format=duration",
                              "-of", "csv=p=0", str(path)], capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def count_frames(path):
    out = subprocess.run([FP, "-v", "error", "-count_frames", "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    return int(out or 0)


def md5(path):
    return hashlib.md5(pathlib.Path(path).read_bytes()).hexdigest()


def ass_last_event(path):
    txt = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    hits = re.findall(r"Dialogue: \d+,(\d+):(\d+):([\d.]+),(\d+):(\d+):([\d.]+)", txt)
    if not hits:
        return None, None
    def sec(h, m, s):
        return int(h) * 3600 + int(m) * 60 + float(s)
    return min(sec(*h[:3]) for h in hits), max(sec(*h[3:]) for h in hits)


def preflight(cfg):
    proj = pathlib.Path(cfg["project"])
    fps = cfg.get("fps", 24)
    song_len = probe_duration(cfg["song"])
    errors = []
    seen = set()
    prev_end = None
    for name, s0, s1, piece in cfg["slots"]:
        take = proj / "takes" / f"{piece['take']}.mp4"
        if not take.exists():
            errors.append(f"{name}: missing take {take}")
            continue
        tlen = probe_duration(take, "v:0")
        slot = s1 - s0
        if piece["t0"] + slot > tlen + 0.02:
            errors.append(f"{name}: t0 {piece['t0']:.3f} + slot {slot:.3f} = "
                          f"{piece['t0'] + slot:.3f} > take {tlen:.3f} ({piece['take']})")
        if prev_end is not None and abs(s0 - prev_end) > 1e-3:
            errors.append(f"{name}: gap/overlap at {s0:.3f}, previous ended {prev_end:.3f}")
        prev_end = s1
        seen.add(piece["take"])
    if prev_end is not None and abs(prev_end - song_len) > 0.05:
        errors.append(f"grid ends {prev_end:.3f} but track is {song_len:.3f}")
    cap = proj / cfg["captions"]
    if cap.exists():
        _, last = ass_last_event(cap)
        if last is not None and abs(last - song_len) > 1.0:
            errors.append(f"captions end {last:.2f}s but track is {song_len:.2f}s — rebuild the word times")
    else:
        errors.append(f"captions missing: {cap}")
    if len(seen) != len(cfg["slots"]):
        errors.append(f"reused takes: {len(seen)} distinct for {len(cfg['slots'])} slots")
    return errors, song_len


def build(cfg, only=None):
    proj = pathlib.Path(cfg["project"])
    fps = cfg.get("fps", 24)
    seg = proj / "work" / "seg"
    seg.mkdir(parents=True, exist_ok=True)
    built = []
    for name, s0, s1, piece in cfg["slots"]:
        if only and name not in only:
            continue
        n = round(s1 * fps) - round(s0 * fps)
        dur = s1 - s0
        dst = seg / f"{name}.mp4"
        cmd = [FF, "-v", "error", "-y", "-ss", f"{piece['t0']:.3f}", "-t", f"{dur:.3f}",
               "-i", str(proj / "takes" / f"{piece['take']}.mp4"),
               "-vf", f"scale=1280:720:flags=lanczos,fps={fps}", "-frames:v", str(n),
               "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
               "-pix_fmt", "yuv420p", str(dst)]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit(f"{name}: ffmpeg failed: {r.stderr[-300:]}")
        got = count_frames(dst)
        if got != n:
            raise SystemExit(f"{name}: wrote {got}f, contract {n}f")
        print(f"{name}: {got}f md5={md5(dst)}  {piece['take']}", flush=True)
        built.append(dst)
    return built


def master(cfg):
    proj = pathlib.Path(cfg["project"])
    seg = proj / "work" / "seg"
    order = [s[0] for s in cfg["slots"]]
    lst = proj / "work" / "concat.txt"
    lst.write_text("".join(f"file '{(seg / (n + '.mp4')).as_posix()}'\n" for n in order), encoding="utf-8")
    body = proj / "work" / "_picture.mp4"
    subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(body)], check=True)
    out = proj / cfg["out"]
    out.parent.mkdir(exist_ok=True)
    # ass= must be a bare filename: a Windows drive colon inside the filter value breaks parsing.
    subprocess.run([FF, "-v", "error", "-y", "-i", str(body), "-i", cfg["song"],
                    "-vf", f"ass={pathlib.Path(cfg['captions']).name}",
                    "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)],
                   cwd=str((proj / cfg["captions"]).parent), check=True)
    song_len = probe_duration(cfg["song"])
    got = count_frames(out)
    dur = probe_duration(out, "v:0")
    print(f"MASTER {out} {out.stat().st_size} B md5={md5(out)} frames={got} dur={dur:.3f} song={song_len:.3f}")
    if abs(dur - song_len) > 0.05:
        raise SystemExit(f"master {dur:.3f}s != track {song_len:.3f}s")
    return out


def main():
    cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    only = [a for a in sys.argv[2:] if not a.startswith("-")] or None
    errors, song_len = preflight(cfg)
    print(f"track {song_len:.3f}s, {len(cfg['slots'])} slots")
    if errors:
        for e in errors:
            print("  FAIL", e)
        raise SystemExit("preflight failed — nothing encoded")
    build(cfg, only)
    if "--no-master" not in sys.argv:
        master(cfg)


if __name__ == "__main__":
    main()
