#!/usr/bin/env python3
"""Known-answer tests for splice_plan.c (C11 core). Deterministic."""
import csv, json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
BIN = HERE / "splice_plan"
HDR = ("word_idx,word,phoneme,grapheme,syllable,nucleus,vowel,"
       "syllable_onset,song_start,song_end,take_start,take_end,"
       "word_song_start,word_song_end,word_take_start,word_take_end")

def run(rows, start=10.0, end=12.7, dur=6.0, align=1.0):
    d = Path(tempfile.mkdtemp())
    (d / "in.csv").write_text(HDR + "\n" + "\n".join(rows) + "\n")
    r = subprocess.run([str(BIN), str(d / "in.csv"), "--song-start", str(start),
                        "--song-end", str(end), "--take-dur", str(dur),
                        "--align-frac", str(align), "--out-dir", str(d)],
                       capture_output=True, text=True)
    gate = json.loads((d / "gate.json").read_text()) if (d / "gate.json").exists() else {}
    segs = list(csv.DictReader(open(d / "segments.csv"))) if (d / "segments.csv").exists() else []
    return r, gate, segs, d

def W(i, word, ss, se, ts, te):
    # one phoneme = whole word, nucleus vowel
    return (f"{i},{word},AA,{word},0,1,1,1,{ss},{se},{ts},{te},"
            f"{ss},{se},{ts},{te}")

# direct: identical timing -> PASS, zero error, deterministic
rows = [W(0,"a",10,10.5,0,0.5), W(1,"b",10.5,11,0.5,1.0),
        W(2,"c",11,11.5,1.0,1.5), W(3,"d",11.5,12,1.5,2.0),
        W(4,"e",12.2,12.7,2.2,2.7)]
r, gate, segs, d = run(rows)
assert r.returncode == 0 and gate["pass"], (r.stdout, gate)
assert gate["phon_median_ms"] == 0 and gate["bad_syllable"] == 0, gate
r2, gate2, _, d2 = run(rows)
assert (d/"anchors.csv").read_text() == (d2/"anchors.csv").read_text()
assert (d/"framemap.csv").read_text() == (d2/"framemap.csv").read_text()

# long take pause: phrase borrow brings gap into band
rows = [W(0,"a",10,10.5,0,0.9), W(1,"b",10.5,11,0.9,1.8),
        W(2,"c",11,11.5,1.8,2.7), W(3,"d",11.5,12,2.7,3.6),
        W(4,"e",12.2,12.7,5.0,5.9)]
r, gate, segs, d = run(rows)
gaps = [s for s in segs if s["type"] == "gap"]
assert gaps and "BAD" not in gaps[0]["verdict"], segs
assert "phrase-borrow" in gaps[0]["policy"], gaps

# impossible pause -> REJECTED exit 4, never PASS
rows = [W(0,"a",10,10.5,0,0.5), W(1,"b",10.5,11,4.5,5.0)]
r, gate, segs, d = run(rows, end=11.0)
assert r.returncode == 4 and not gate["pass"], (r.stdout, gate)

# endpoint tiling: phoneme char ends peaky, ends tile to next onset
rows = [
 "0,sauce,S,s,0,0,0,1,10.0,10.02,0.0,0.02,10.0,10.5,0.0,0.5",
 "0,sauce,AO,au,0,1,1,0,10.02,10.04,0.02,0.04,10.0,10.5,0.0,0.5",
 "0,sauce,S,c,0,0,0,0,10.5,10.52,0.5,0.52,10.0,10.5,0.0,0.5",
 W(1,"e",10.5,11.0,0.5,1.0)]
r, gate, segs, d = run(rows, end=11.0, dur=2.0)
assert not any("BAD" in s["verdict"] for s in segs), segs

# truncation clamp: endpoint past scene end clamps, no backwards crash
rows = [W(0,"a",10,10.5,0,0.5), W(1,"b",10.5,13.5,0.5,1.0)]
r, gate, segs, d = run(rows, end=11.0, dur=2.0)
assert r.returncode in (0, 4), r.stdout + r.stderr

# low alignment rejects
r, gate, segs, d = run([W(0,"a",10,10.5,0,0.5)], end=10.5, align=0.5)
assert r.returncode == 4 and not gate["pass"], gate
print("test_splice_plan OK")

# constrained solver: tiny-phoneme endpoint spike (20ms take vs
# 100ms song = 20% BAD exact) redistributes within error budget
rows = [
 "0,aa,AA,a,0,1,1,1,10.0,10.1,0.0,0.02,10.0,10.5,0.0,0.5",
 "0,aa,B,b,0,0,0,0,10.1,10.5,0.02,0.5,10.0,10.5,0.0,0.5",
 W(1,"e",10.5,11.0,0.5,1.0)]
r, gate, segs, d = run(rows, end=11.0, dur=2.0)
assert not any("BAD" in s["verdict"] for s in segs), segs
assert gate["solver_max_shift_ms"] <= 60, gate
print("test_splice_plan solver OK")

# impossibility certificate: nucleus target outside feasible
# interval (held take vowel, short song, fixed ends) -> measured
# nucleus_min_possible_ms > 0, gate REJECTED, never PASS
rows = [W(0,"a",10,10.1,0,1.0), W(1,"b",10.1,10.2,1.0,1.1)]
r, gate, segs, d = run(rows, end=10.2, dur=1.1)
assert r.returncode == 4 and not gate["pass"], gate
assert gate["nucleus_min_possible_ms"] > 150, gate
print("test_splice_plan certificate OK")

# budget-box certificate v2: sustain pair (song 1.2s, take 0.18s,
# 25% speed floor) cannot fit nucleus budget in-band ->
# nucleus_scale_min > 1 proven, gate REJECTED
rows = [W(0,"i",10,11.2,0,0.18), W(1,"b",11.2,11.7,0.18,0.68)]
r, gate, segs, d = run(rows, end=11.7, dur=2.0)
assert r.returncode == 4 and not gate["pass"], gate
assert gate["nucleus_scale_min"] > 1, gate
assert gate["budget_scale_min"] >= gate["nucleus_scale_min"], gate
print("test_splice_plan budget-box certificate OK")

# true-target solver: phrase-borrow shifts are initial guesses,
# not targets -- this pause is proven impossible (cert>150) and
# solver shift is measured from true phoneme times
rows = [W(0,"a",10,10.5,0,0.9), W(1,"b",10.5,11,0.9,1.8),
        W(2,"c",11,11.5,1.8,2.7), W(3,"d",11.5,12,2.7,3.6),
        W(4,"e",12.2,12.7,5.0,5.9)]
r, gate, segs, d = run(rows)
assert gate["nucleus_min_possible_ms"] > 150, gate
assert gate["solver_max_shift_ms"] == gate["nucleus_max_ms"], gate
assert not any("BAD" in s["verdict"] for s in segs), segs
print("test_splice_plan true-target borrow OK")

# zero-take plateau endpoint: word-final nucleus end coinciding
# with a hold/transition plateau is measured to the plateau
# interval, and hold segment never exceeds the 0.5s cap
rows = [W(0,"a",10,10.5,0,0.5), W(1,"b",11.5,12,0.5,1.0)]
r, gate, segs, d = run(rows, end=12.0, dur=1.0)
assert not any("BAD" in s["verdict"] for s in segs), segs
print("test_splice_plan plateau/hold OK")

# smoothness warp (2026-12-26 jitter verdict): hold segment
# time-morph excursion -- framemap take_s moves (no freeze
# plateau), endpoints exact, speed peak capped ~315%
rows = [W(0,"a",10,10.5,0,0.5), W(1,"b",11.5,12,0.5,1.0)]
r, gate, segs, d = run(rows, end=12.0, dur=1.0)
fm = [x for x in csv.reader(open(d / "framemap.csv"))
      if x and not x[0].startswith("#")]
sp = [float(x[2]) for x in fm]
tk = [float(x[1]) for x in fm]
assert max(sp) <= 316, max(sp)
# hold window song 10.5-11.0 (solver caps hold 0.495): take moves
hold_tk = [t for (s_, t, _v) in
           [(float(x[0]), float(x[1]), x[2]) for x in fm]
           if 10.55 < s_ < 10.95]
assert hold_tk and max(hold_tk) - min(hold_tk) > 0.02, hold_tk
assert abs(tk[0]) < 0.01 and tk[-1] <= 1.0 - 0.02, (tk[0], tk[-1])
print("test_splice_plan smoothness warp OK")

# symmetric sustain merge (slopswap 2a 'No. First'): take pause
# 1.02s, song pause 1.32s after vowel-final 'no' -- one-sided
# long pause is dead time; nucleus end must not stretch across
# it (was nucleus 489ms solver wall on every reroll)
rows = [
 "0,no,N,n,0,0,0,1,10.40,10.46,0.36,0.46,10.40,10.48,0.36,0.48",
 "0,no,AA,o,0,1,1,0,10.46,10.48,0.46,0.48,10.40,10.48,0.36,0.48",
 "1,first,F,f,0,0,0,1,11.80,11.86,1.50,1.58,11.80,12.02,1.50,1.90",
 "1,first,ER,ir,0,1,1,0,11.86,11.98,1.58,1.80,11.80,12.02,1.50,1.90",
 "1,first,S,s,0,0,0,0,11.98,12.00,1.80,1.88,11.80,12.02,1.50,1.90",
 "1,first,T,t,0,0,0,0,12.00,12.02,1.88,1.90,11.80,12.02,1.50,1.90"]
r, gate, segs, d = run(rows, start=10.0, end=12.02, dur=5.28)
assert gate["nucleus_max_ms"] <= 150, gate
print("test_splice_plan symmetric sustain OK")
