#!/usr/bin/env python3
"""Synthetic known-answer test for render_retime.py."""
import json, os, shutil, subprocess, sys
from pathlib import Path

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
    print("RENDER_RETIME-OK")
finally:
    shutil.rmtree(WORK, ignore_errors=True)
