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

    # jump cut (gap trim): take_s jumps 0.3s at output frame 2.
    # Morph blend must soften it: max adjacent-frame color step with
    # morph < hard-cut step, and join frames are blends, not pure colors.
    jump = WORK / "jump.csv"
    jump.write_text("0,0,100\n0.1,0.1,100\n0.2,0.4,100\n0.3,0.4,100\n")
    out_hard, out_morph = WORK / "hard.mp4", WORK / "morph.mp4"
    sh([sys.executable, str(SCRIPT), "--framemap", str(jump), "--take", str(take),
        "--master", str(master), "--out", str(out_hard), "--fps", "10",
        "--morph-frames", "0"])
    r = sh([sys.executable, str(SCRIPT), "--framemap", str(jump), "--take", str(take),
            "--master", str(master), "--out", str(out_morph), "--fps", "10",
            "--morph-frames", "4"])
    assert "jump cuts hidden by morph blend" in r.stdout, r.stdout
    def max_step(path):
        fr = frames_rgb(path)
        return max(sum(abs(a[k] - b[k]) for k in range(3))
                   for a, b in zip(fr, fr[1:]))
    assert max_step(out_morph) < max_step(out_hard), \
        (frames_rgb(out_morph), frames_rgb(out_hard))
    print("RENDER_RETIME-OK")
finally:
    shutil.rmtree(WORK, ignore_errors=True)
