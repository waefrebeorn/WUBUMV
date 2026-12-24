#!/usr/bin/env python3
"""Regression tests for the 2026-12-24 code-quality wave.

Each check pins a bug found by audit: silent acceptance of typo'd
segment types / partial numbers / corrupt framemap rows, DTW
unreachable-path garbage anchors, framemap frame-count overflow,
1-char and case-mismatched cast names, scratch-dir deletion,
stale singing-gate frames, traceback-on-usage in gate/testbed.
"""
import subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def run(cmd, inp=None):
    return subprocess.run(cmd, cwd=HERE, input=inp,
                          capture_output=True, text=True, timeout=60)


def tmp(text, suffix=".csv"):
    f = tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False)
    f.write(text); f.close()
    return f.name


# --- syl_warp: typo'd type refused, trailing space trimmed ---
r = run(["./syl_warp", "-"], "0,0,a,gapp\n1,1,b\n")
assert r.returncode == 2 and "unknown segment type" in r.stderr, (r.returncode, r.stderr)
r = run(["./syl_warp", "-"], "0,0,a,gap \n1,0.5,b\n")
assert r.returncode == 0 and "gap" in r.stdout, (r.returncode, r.stdout)
# partial numbers refused
r = run(["./syl_warp", "-", "--fps", "24abc"], "0,0,a\n1,1,b\n")
assert r.returncode == 2, r.returncode
# framemap frame-count overflow refused, not negative frames
r = run(["./syl_warp", "-", "--fps", "240", "--out", "/tmp/cq_huge.map"],
        "0,0,a\n100000000,100000000,b\n")
assert r.returncode == 2 and "frames" in r.stderr, (r.returncode, r.stderr)
# --json does not apply to dtw/lyrics
r = run(["./syl_warp", "--lyrics", "-", "--json"], "0,1,0,1,glue\n")
assert r.returncode == 2, r.returncode
# DTW unreachable inside a tiny band: refuse, no garbage anchors
a = tmp("\n".join(f"{i/100},{i%5}" for i in range(1001)))
b = tmp("\n".join(f"{i/100},{i%5}" for i in range(101)))
r = run(["./syl_warp", "--dtw", a, b, "--band", "0.01", "--out", "/tmp/cq_dtw.csv"])
assert r.returncode == 2 and "no path" in r.stderr, (r.returncode, r.stdout, r.stderr)

# --- take_sync: strict --song-start ---
for bad in ("inf", "abc", "-1"):
    r = run(["./take_sync", "/tmp/ts_take.wav", "/tmp/ts_song.wav",
             "--song-start", bad])
    assert r.returncode == 2, (bad, r.returncode, r.stdout)
r = run(["./take_sync", "/tmp/ts_take.wav", "/tmp/ts_song.wav", "--anchors-out"])
assert r.returncode == 2 and "needs a value" in r.stderr, (r.returncode, r.stderr)

# --- lint_cast: 1-char cast, case-insensitive, heading exactness, negation ---
plan = ("## CAST\n- X -- desc\n- ALICE -- d\n## SCENE 1 -- t\n"
        "SINGER: ALICE\nCAST LIMIT: ALICE\nX sings with ALICE.\n")
r = run(["./lint_cast", "/dev/stdin"], plan)
assert r.returncode == 1 and "cast-leak" in r.stdout, r.stdout
plan = ("## CAST\n- ALICE -- d\n- BOB -- d\n## SCENE 1 -- t\n"
        "SINGER: alice\nCAST LIMIT: alice, bob\n"
        "ALICE sings. BOB mouth remains closed. BOB never sings.\n")
r = run(["./lint_cast", "/dev/stdin"], plan)
assert r.returncode == 0, r.stdout
r = run(["./lint_cast", "/dev/stdin"], "## CASTLE\n- ALICE -- d\n")
assert r.returncode == 1 and "no ## CAST" in r.stdout, r.stdout

# --- render_retime: corrupt/negative framemap rows refused ---
import render_retime as rr
for txt in ("1.0\n0,0,100\n1,1,100\n", "0,-5,-100\n1,1,100\n",
            "0,0,100,extra\n1,1,100\n"):
    try:
        rr.load_framemap(tmp(txt))
        raise AssertionError(f"accepted bad framemap {txt!r}")
    except SystemExit:
        pass
assert rr.load_framemap(tmp("song_s,take_s,speed_pct\n0,0,100\n1,1,100\n"))

# --- syllable_sync: empty plan / bad span / malformed words refused ---
import syllable_sync as ss
for call in (lambda: ss.plan_segments([], 0, 1),
             lambda: ss.plan_segments(
                 [{"word": "a", "take_start": 0, "take_end": 1,
                   "song_start": 5, "song_end": 4,
                   "syllables": [("a", 0, 5)]}], 0, 10)):
    try:
        call(); raise AssertionError("plan_segments accepted bad input")
    except ValueError:
        pass
try:
    ss.load_words(tmp('[{"word": "x", "start": 2, "end": 1}]', ".json"))
    raise AssertionError("load_words accepted end<start")
except SystemExit:
    pass
assert ss.envelope(ss.np.array([]), 16000)[0].size == 0

# --- singing_gate: reversed span skipped, dupes folded, clean usage ---
import singing_gate as sg
plan = tmp("S02 lips 5.0-2.0\nS03 SINGING 1.0-4.0\nS03 SINGING 1.0-4.0\n", ".md")
assert sg.slots(plan) == [("S03", 1.0, 4.0)], sg.slots(plan)
assert sg.scores("/nonexistent.mp4") is False
r = run([sys.executable, "singing_gate.py"])
assert r.returncode == 2 and "usage" in r.stderr, (r.returncode, r.stderr)

# --- testbed: arg validation, nan framemap refused ---
import testbed as tb
for args in (["--out"], ["--bogus"], ["--jobs", "0"], ["--jobs", "x"]):
    r = run([sys.executable, "testbed.py"] + args)
    assert r.returncode == 2 and "usage" in r.stderr, (args, r.returncode, r.stderr)
assert tb.warp_wav("/tmp/ts_take.wav", tmp("0,nan\n1,1\n"), "/tmp/cq_w.wav") is False
assert tb.candidates("/nonexistent-dir") == (None, None, False)

print("CODE-QUALITY-OK")
