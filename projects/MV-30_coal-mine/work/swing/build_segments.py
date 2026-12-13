#!/usr/bin/env python3
"""MV-30 segment builder — reads work/swing/plan.json, builds every segment
as work/segments/seg_NNN.mp4 (1280x720, 24fps, CRF 16, no audio, EXACTLY
the plan's frame count). Resumable: skips segments already built correctly.
WARP segments use the standing renderer (render_warp.py, mode nearest)."""
import json, math, os, shutil, subprocess, sys

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
SWING = os.path.join(P, "work/swing")
SEG = os.path.join(P, "work/segments")
WARP = os.path.join(SWING, "warp")
RENDER = os.path.expanduser(
    "~/workspace/research_notes/lipsync-fix-20261122/prototype_warp/render_warp.py")
STACK = os.path.join(P, "work/stills/stack")
FPS = 24.0
CONFORM = "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720"
FORCE = "--force" in sys.argv

os.makedirs(SEG, exist_ok=True)
os.makedirs(WARP, exist_ok=True)

plan = json.load(open(os.path.join(SWING, "plan.json")))["plan"]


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


def take_path(stem, proj="mv30"):
    if proj == "mv31":
        base = os.path.expanduser(
            "~/workspace/wubutv-network/musicvideo/MV-31_gta6-happened")
    else:
        base = P
    return os.path.join(base, "takes", stem + ".mp4")


def build_trim(seg_path, stem, a, b, n, proj="mv30"):
    cmd = ["ffmpeg", "-y", "-nostdin", "-loglevel", "error", "-i",
           take_path(stem, proj),
           "-vf", f"trim=start={a}:end={b},{CONFORM},setpts=N/(24*TB),fps=24,tpad=stop_mode=clone:stop_duration=1",
           "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "medium",
           "-crf", "16", "-pix_fmt", "yuv420p", seg_path]
    run(cmd)


def build_still(seg_path, name, z0, z1, n):
    dur = n / FPS
    zexpr = f"{z0}+({z1 - z0})*on/{n}"
    vf = (f"{CONFORM},zoompan=z='{zexpr}':d=1:x='iw/2-(iw/zoom/2)'"
          f":y='ih/2-(ih/zoom/2)':s=1280x720,trim=end_frame={n},"
          f"setpts=N/(24*TB),fps=24,tpad=stop_mode=clone:stop_duration=1")
    cmd = ["ffmpeg", "-y", "-nostdin", "-loglevel", "error",
           "-loop", "1", "-t", f"{dur:.4f}", "-i", os.path.join(STACK, name),
           "-vf", vf, "-frames:v", str(n), "-an", "-c:v", "libx264",
           "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", seg_path]
    run(cmd)


def build_warp(seg_path, entry, idx):
    sc = entry["scene"]
    stem = entry["take"]
    t0, t1 = entry["take_span"]
    s0, s1 = entry["song_span"]
    n = entry["frames"]
    wd = os.path.join(WARP, f"seg{idx:03d}")
    src = os.path.join(wd, "src")
    out = os.path.join(wd, "out")
    os.makedirs(src, exist_ok=True)
    os.makedirs(out, exist_ok=True)
    # 1. extract conformed src frames from take time 0
    need = int(math.ceil(t1 * FPS)) + 2
    if not os.listdir(src) or len(os.listdir(src)) < need - 2:
        for f in os.listdir(src):
            os.remove(os.path.join(src, f))
        run(["ffmpeg", "-y", "-nostdin", "-loglevel", "error",
             "-i", take_path(stem), "-vf", f"{CONFORM},fps=24",
             "-frames:v", str(need), "-start_number", "0",
             os.path.join(src, "src_%03d.png")])
        # the renderer indexes src_files[0] as take frame 0 — numbering
        # MUST be 0-based; fail loudly if it is not
        if not os.path.exists(os.path.join(src, "src_000.png")):
            raise SystemExit(f"warp S{sc:02d}: src frames are not 0-based")
        # pad with last-frame copies so a nearest-rounding idx past the
        # last real frame can never IndexError the renderer
        files = sorted(os.listdir(src))
        last = os.path.join(src, files[-1])
        for k in range(1, 3):
            shutil.copyfile(last, os.path.join(
                src, f"src_{len(files) + k - 1:03d}.png"))
    # 2. word lists
    sw = os.path.join(wd, "song_words.json")
    tw = os.path.join(wd, "take_words.json")
    json.dump(entry["song_words"], open(sw, "w"))
    json.dump(entry["take_words"], open(tw, "w"))
    # 3. render (standing renderer, mode nearest); re-render if the out
    # dir is missing or short (a killed run leaves partial frames)
    if len(os.listdir(out)) < n:
        for f in os.listdir(out):
            os.remove(os.path.join(out, f))
        r = run(["python3", RENDER, "--src-frames", src,
                 "--song-words", sw, "--take-words", tw,
                 "--seg-take-span", f"{t0},{t1}",
                 "--seg-song-span", f"{s0},{s1}",
                 "--mode", "nearest", "--out-dir", out,
                 "--map-out", os.path.join(wd, "warp_map.json"),
                 "--log-out", os.path.join(wd, "warp_log.json")], log=True)
        print(f"  S{sc:02d} warp: {r.stdout.strip().splitlines()[0] if r.stdout.strip() else ''}")
    # 4. encode PNG sequence to segment
    run(["ffmpeg", "-y", "-nostdin", "-loglevel", "error",
         "-framerate", "24", "-i", os.path.join(out, "frame_%03d.png"),
         "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "medium",
         "-crf", "16", "-pix_fmt", "yuv420p", seg_path])


report = []
for i, entry in enumerate(plan):
    seg_path = os.path.join(SEG, f"seg_{i:03d}.mp4")
    n = entry["frames"]
    if not FORCE and os.path.exists(seg_path):
        try:
            if frames_of(seg_path) == n:
                print(f"seg_{i:03d} S{entry['scene']:02d} {entry['kind']} "
                      f"already built ({n}f) — skip")
                continue
        except Exception:
            pass
    kind = entry["kind"]
    if kind == "TRIM":
        build_trim(seg_path, entry["take"], *entry["take_span"], n)
    elif kind == "WARP":
        build_warp(seg_path, entry, i)
    elif kind == "COVER":
        donor = entry["donor"]
        if donor[0] == "take":
            _, stem, a, b, k = donor
            build_trim(seg_path, stem, a, b, n)
        elif donor[0] == "take31":  # msg 932 callback: MV-31 keep as cover
            _, stem, a, b, k = donor
            build_trim(seg_path, stem, a, b, n, proj="mv31")
        else:
            _, name, z0, z1, nf = donor
            build_still(seg_path, name, z0, z1, n)
    else:
        raise SystemExit(f"unknown kind {kind}")
    got = frames_of(seg_path)
    flag = "" if got == n else f"  !! FRAMES {got} != {n}"
    print(f"seg_{i:03d} S{entry['scene']:02d} {kind} {n}f built{flag}")
    report.append((i, entry["scene"], kind, n, got))

bad = [r for r in report if r[3] != r[4]]
print(f"\nsegments built this run: {len(report)}, frame mismatches: {len(bad)}")
for r in bad:
    print("  MISMATCH", r)
print("SEGMENTS_DONE")
