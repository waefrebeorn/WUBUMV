#!/usr/bin/env python3
"""MV-30 FIX2 segment builder — same contract as build_segments.py
(exact plan frame counts, 1280x720 24fps CRF16 no-audio segments)
but: WARP segments render from the FIX2 capped maps (work/fix2/maps)
into work/segments_fix2/; TRIM/COVER segments are copied
byte-identical from the fix1 build (work/segments/) — the edit
record cannot drift. Resumable: skips segments already correct.
"""
import json, math, os, shutil, subprocess, sys

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
SWING = os.path.join(P, "work/swing")
SEG_OLD = os.path.join(P, "work/segments")
SEG = os.path.join(P, "work/segments_fix2")
WARP_OLD = os.path.join(SWING, "warp")
WARP2 = os.path.join(SWING, "warp_fix2")
FIX2 = os.path.join(P, "work/fix2")
RENDER = os.path.join(FIX2, "render_capped.py")
CONFORM = "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720"
FPS = 24.0

os.makedirs(SEG, exist_ok=True)
os.makedirs(WARP2, exist_ok=True)
plan = json.load(open(os.path.join(SWING, "plan_v3_fix1.json")))["plan"]


def run(cmd, log=False):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", " ".join(cmd))
        print(r.stderr[-2000:])
        raise SystemExit(1)
    if log and r.stdout.strip():
        print(r.stdout.strip())
    return r


def frames_of(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
                        "-select_streams", "v:0",
                        "-show_entries", "stream=nb_read_frames",
                        "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return int(r.stdout.strip())


def build_warp(seg_path, entry, idx):
    stem = entry["take"]
    n = entry["frames"]
    cmap = json.load(open(os.path.join(FIX2, "maps", f"seg{idx:03d}_capped.json")))
    t1_used = float(cmap["take_span"][1])
    wd_old = os.path.join(WARP_OLD, f"seg{idx:03d}")
    src = os.path.join(wd_old, "src")
    wd = os.path.join(WARP2, f"seg{idx:03d}")
    out = os.path.join(wd, "out")
    os.makedirs(wd, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    # src frames: reuse fix1 extraction; re-extract if a cut-point
    # move pushed t1 past the real extracted range (files = need+2
    # pads where need = ceil(plan_t1*24)+2)
    files = sorted(os.listdir(src)) if os.path.isdir(src) else []
    if not files or int(math.ceil(t1_used * FPS)) > len(files) - 4:
        os.makedirs(src, exist_ok=True)
        for f in os.listdir(src):
            os.remove(os.path.join(src, f))
        need = int(math.ceil(t1_used * FPS)) + 2
        run(["ffmpeg", "-y", "-nostdin", "-loglevel", "error",
             "-i", os.path.join(P, "takes", stem + ".mp4"),
             "-vf", f"{CONFORM},fps=24", "-frames:v", str(need),
             "-start_number", "0", os.path.join(src, "src_%03d.png")])
        if not os.path.exists(os.path.join(src, "src_000.png")):
            raise SystemExit(f"warp seg{idx:03d}: src frames are not 0-based")
        files = sorted(os.listdir(src))
        last = os.path.join(src, files[-1])
        for k in range(1, 3):
            shutil.copyfile(last, os.path.join(
                src, f"src_{len(files) + k - 1:03d}.png"))
        print(f"  seg{idx:03d}: src re-extracted ({need} frames, t1_used={t1_used})")
    if len(os.listdir(out)) < n:
        for f in os.listdir(out):
            os.remove(os.path.join(out, f))
        r = run(["python3", RENDER, "--src-frames", src,
                 "--map", os.path.join(FIX2, "maps", f"seg{idx:03d}_capped.json"),
                 "--song-words", os.path.join(wd_old, "song_words.json"),
                 "--take-words", os.path.join(wd_old, "take_words.json"),
                 "--out-dir", out,
                 "--log-out", os.path.join(wd, "warp_log_fix2.json")], log=True)
        print(f"  seg{idx:03d} S{entry['scene']:02d} warp: "
              f"{r.stdout.strip().splitlines()[0] if r.stdout.strip() else ''}")
    run(["ffmpeg", "-y", "-nostdin", "-loglevel", "error",
         "-framerate", "24", "-i", os.path.join(out, "frame_%03d.png"),
         "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "medium",
         "-crf", "16", "-pix_fmt", "yuv420p", seg_path])


report = []
for i, entry in enumerate(plan):
    seg_path = os.path.join(SEG, f"seg_{i:03d}.mp4")
    n = entry["frames"]
    if os.path.exists(seg_path):
        try:
            if frames_of(seg_path) == n:
                print(f"seg_{i:03d} S{entry['scene']:02d} {entry['kind']} "
                      f"already built ({n}f) — skip")
                report.append((i, entry["scene"], entry["kind"], n, n))
                continue
        except Exception:
            pass
    if entry["kind"] in ("TRIM", "COVER"):
        shutil.copyfile(os.path.join(SEG_OLD, f"seg_{i:03d}.mp4"), seg_path)
    elif entry["kind"] == "WARP":
        build_warp(seg_path, entry, i)
    else:
        raise SystemExit(f"unknown kind {entry['kind']}")
    got = frames_of(seg_path)
    flag = "" if got == n else f"  !! FRAMES {got} != {n}"
    print(f"seg_{i:03d} S{entry['scene']:02d} {entry['kind']} {n}f built{flag}")
    report.append((i, entry["scene"], entry["kind"], n, got))

bad = [r for r in report if r[3] != r[4]]
print(f"\nsegments ready: {len(report)}, frame mismatches: {len(bad)}")
for r in bad:
    print("  MISMATCH", r)
print("SEGMENTS_DONE")
