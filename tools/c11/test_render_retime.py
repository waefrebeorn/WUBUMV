#!/usr/bin/env python3
"""Synthetic known-answer test for render_retime.py."""
import json, os, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_retime as rr

# --- SLERM slow-span planning (SAUCE/32, pure math) ---
# fps ratio matters: 25% needs x8 for 24->48fps, x4 for 24->24, x2 48->24
assert rr.required_interp_factor(25, 24, 48) == 8
assert rr.required_interp_factor(25, 24, 24) == 4
assert rr.required_interp_factor(25, 48, 24) == 2
assert rr.required_interp_factor(100, 24, 24) == 1
# trough rows under 40% detected even inside a healthy secant; hold excluded
rows = [(i / 24, i / 24, v) for i, v in
        enumerate([100, 60, 35, 25, 35, 60, 100, 0, 0, 100])]
sp = rr.slow_spans(rows)
assert len(sp) == 1 and sp[0]['i0'] == 2 and sp[0]['i1'] == 4, sp
assert sp[0]['min_speed'] == 25, sp
# all-segment uniqueness (2026-12-26): base covers slowest
# non-slow speed (cap 8), slow spans stronger (cap 16)
plan = rr.plan_interp(rows, 24, 24)
assert plan['base_factor'] == 2 and not plan['base_starved'], plan
assert plan['spans'][0]['factor'] == 8, plan  # SLERM floor
plan = rr.plan_interp(rows, 24, 24, max_factor=4)
assert plan['spans'][0]['factor'] == 4 and plan['spans'][0]['starved'], plan
rows10 = [(i / 24, i / 240, 10.0) for i in range(24)]
assert rr.plan_interp(rows10, 24, 24)['spans'][0]['factor'] == 10
rows125 = [(i / 48, i / 384, 12.5) for i in range(48)]
assert rr.plan_interp(rows125, 24, 48)['spans'][0]['factor'] == 16
rows60 = [(i / 48, i / 80, 60.0) for i in range(48)]
assert rr.plan_interp(rows60, 24, 48)['base_factor'] == 4
rows100 = [(i / 48, i / 48, 100.0) for i in range(48)]
assert rr.plan_interp(rows100, 24, 48)['base_factor'] == 2
# one trough row must not force whole-span factor: base stays low
rows_trough = [(i / 48, i / 48, 100.0) for i in range(96)]
rows_trough[50] = (50 / 48, 50 / 48, 10.7)
plan = rr.plan_interp(rows_trough, 24, 48)
assert plan['base_factor'] == 2 and plan['spans'][0]['factor'] == 16, plan

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).resolve().parent / "render_retime.py"
WORK = ROOT / ".scratch" / f"test_render_retime-{os.getpid()}"
COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255), (255, 255, 0)]
NAMES = ["red", "lime", "blue", "white", "yellow"]


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 0, (cmd, r.stdout, r.stderr)
    return r


def frames_rgb(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path),
                        "-vf", "scale=1:1,format=rgb24", "-f", "rawvideo", "-"],
                       capture_output=True)
    assert r.returncode == 0, r.stderr.decode()
    data = r.stdout
    return [tuple(data[i:i + 3]) for i in range(0, len(data), 3)]


def close(c, want, tol=40):
    return all(abs(c[k] - want[k]) <= tol for k in range(3))


def probe(path):
    r = sh(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams", str(path)])
    return json.loads(r.stdout)["streams"]


os.makedirs(WORK, exist_ok=True)
try:
    take = WORK / "take.mp4"
    for i, name in enumerate(NAMES, 1):
        sh(["ffmpeg", "-v", "error", "-y", "-f", "lavfi",
            "-i", f"color=c={name}:s=64x48:r=10", "-frames:v", "1",
            str(WORK / f"take_{i:04d}.png")])
    sh(["ffmpeg", "-v", "error", "-y", "-framerate", "10", "-i",
        str(WORK / "take_%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p", str(take)])

    master = WORK / "master.mp4"
    sh(["ffmpeg", "-v", "error", "-y",
        "-f", "lavfi", "-i", "color=c=black:s=64x48:r=10:d=0.5",
        "-f", "lavfi", "-i", "sine=frequency=440:duration=0.5",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(master)])

    # reversed mapping: output frame i <- take frame 4-i, at 10 fps
    fm = WORK / "framemap.csv"
    lines = ["song_s,take_s,speed_pct"]
    for i in range(5):
        lines.append(f"{i / 10:.4f},{(4 - i) / 10:.4f},100.00")
    fm.write_text("\n".join(lines) + "\n")

    out = WORK / "retimed.mp4"
    scratch = WORK / "scratch_dir"
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(fm), "--take", str(take),
            "--master", str(master), "--out", str(out), "--scratch", str(scratch)])
    assert not scratch.exists(), "scratch was not cleaned up"
    assert "frames: 5 at 10 fps (0.50s)" in r.stdout, r.stdout

    got = frames_rgb(out)
    assert len(got) == 5, got
    for i, c in enumerate(got):
        assert close(c, COLORS[4 - i]), (i, c, COLORS[4 - i])
    streams = probe(out)
    assert any(s["codec_type"] == "audio" for s in streams), "master audio missing"

    # scratch in /tmp is refused, framemap going backwards is refused
    r = subprocess.run([sys.executable, str(SCRIPT), "--framemap", str(fm),
                        "--take", str(take), "--master", str(master),
                        "--out", str(out), "--scratch", "/tmp/rt_bad"],
                       capture_output=True, text=True)
    assert r.returncode != 0 and "not /tmp" in r.stderr, (r.returncode, r.stderr)
    bad = WORK / "bad.csv"
    bad.write_text("0,0,100\n0.1,0.1,100\n0.05,0.05,100\n")
    r = subprocess.run([sys.executable, str(SCRIPT), "--framemap", str(bad),
                        "--take", str(take), "--master", str(master), "--out", str(out)],
                       capture_output=True, text=True)
    assert r.returncode != 0 and "not increasing" in r.stderr, (r.returncode, r.stderr)

    # song offset: framemap starts at 1.0s, master is padded to 2.0s -> audio seeked
    sh(["ffmpeg", "-v", "error", "-y",
        "-f", "lavfi", "-i", "color=c=black:s=64x48:r=10:d=2.0",
        "-f", "lavfi", "-i", "sine=frequency=440:duration=2.0",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
        str(WORK / "master2.mp4")])
    off = WORK / "offset.csv"
    off.write_text("1.0,0.0,100\n1.1,0.1,100\n1.2,0.2,100\n")
    out2 = WORK / "retimed2.mp4"
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(off), "--take", str(take),
            "--master", str(WORK / "master2.mp4"), "--out", str(out2), "--fps", "10"])
    assert "song start 1.00s" in r.stdout, r.stdout
    assert len(frames_rgb(out2)) == 3

    # TIME MORPHING ONLY: a framemap jump cut is a planner bug.
    # Renderer must warn loudly and render PURE frames -- never a
    # fade/blend/ghost (user verdict: "FADE EWWW").
    jump = WORK / "jump.csv"
    jump.write_text("0,0,100\n0.1,0.1,100\n0.2,0.4,100\n0.3,0.4,100\n")
    out_jump = WORK / "jump.mp4"
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(jump), "--take", str(take),
            "--master", str(master), "--out", str(out_jump), "--fps", "10"])
    assert "jump cut" in r.stderr and "no fade" in r.stderr, r.stderr
    src_colors = {tuple(c) for c in frames_rgb(take)}
    for c in frames_rgb(out_jump):
        # every output frame matches a pure source color (codec slack),
        # none is a blend of two source colors
        assert min(sum(abs(c[k] - sc[k]) for k in range(3))
                   for sc in src_colors) < 60, (c, src_colors)
    # STUTTER FIX: 50% slowdown of a moving box. Nearest-frame picking
    # repeats every other frame; minterpolate (auto) must not.
    box = WORK / "box.mp4"
    sh(["ffmpeg", "-v", "error", "-y", "-f", "lavfi",
        "-i", "testsrc2=size=128x96:rate=10:duration=2",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", str(box)])
    slow = WORK / "slow.csv"
    slow.write_text("song_s,take_s,speed_pct\n" + "\n".join(
        f"{i/10:.4f},{i/20:.4f},50.00" for i in range(20)) + "\n")
    def repeat_frac(path):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf",
                            "scale=64:48,format=gray", "-f", "rawvideo", "-"],
                           capture_output=True)
        n = 64 * 48
        fr = [r.stdout[i:i+n] for i in range(0, len(r.stdout)-n+1, n)]
        d = [sum(abs(x-y) for x, y in zip(a, b))/n
             for a, b in zip(fr, fr[1:])]
        return sum(x < 0.35 for x in d) / len(d)
    for mode, want in (("off", 0.3), ("auto", None)):
        o = WORK / f"slow_{mode}.mp4"
        r = sh([sys.executable, str(SCRIPT), "--framemap", str(slow),
                "--take", str(box), "--master", str(master),
                "--out", str(o), "--interp", mode])
        rf = repeat_frac(o)
        if want is not None:
            assert rf > want, (mode, rf)  # off really does stutter
            assert "pure frames" in r.stdout, r.stdout
        else:
            assert rf < 0.1, (mode, rf)   # auto removes the repeats
            assert "minterpolate" in r.stdout, r.stdout
    # SLERM: 25% slow span (x0.25) synthesizes >=8x span-locally,
    # every output frame unique; explicit x4 cap starves loudly;
    # --interp off warns instead of silently repeating
    mixed = WORK / "mixed.csv"
    mixed.write_text("song_s,take_s,speed_pct\n" + "\n".join(
        [f"{i/10:.4f},{i/10:.4f},100.00" for i in range(10)] +
        [f"{i/10:.4f},{1.0 + (i-10)/40:.4f},25.00" for i in range(10, 30)]) + "\n")
    o = WORK / "mixed_slerm.mp4"
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(mixed),
            "--take", str(box), "--master", str(master), "--out", str(o)])
    assert "SLERM slow span" in r.stdout and "x8" in r.stdout, r.stdout
    assert "0 adjacent repeats" in r.stdout, r.stdout
    assert repeat_frac(o) < 0.1, repeat_frac(o)
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(mixed),
            "--take", str(box), "--master", str(master),
            "--out", str(WORK / "mixed_cap.mp4"), "--interp-max-factor", "4"])
    assert "starved" in r.stderr and "needs x8" in r.stderr, r.stderr
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(mixed),
            "--take", str(box), "--master", str(master),
            "--out", str(WORK / "mixed_off.mp4"), "--interp", "off"])
    assert "no SLERM synthesis" in r.stderr, r.stderr
    print("RENDER_RETIME-OK")
finally:
    shutil.rmtree(WORK, ignore_errors=True)
