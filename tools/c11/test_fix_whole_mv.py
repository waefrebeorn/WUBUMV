#!/usr/bin/env python3
"""Known-answer tests for fix_whole_mv cutlist parsing / take picking."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fix_whole_mv import parse_cutlist, pick_master, pick_take

MV22 = """
| Scene | Window (s) | Take | Lines | Event | Assembly |
|---|---|---|---|---|---|
| S01 | 0.00–8.10 | t2 | L01 | Lid | x |
| S02 | 8.10–14.72 | t1 | — (instrumental) | Machine | x |
| S10 | 57.32–61.16 | t2 | L22–L23 | Batch | x |
| S18 | 107.86–116.00 | t1 | — (instrumental) | Strand | x |
"""
s = parse_cutlist(MV22)
assert [x["scene"] for x in s] == ["S01", "S02", "S10", "S18"], s
assert s[0]["take"] == "t2" and s[0]["singing"]
assert not s[1]["singing"] and not s[3]["singing"]
assert s[2]["start"] == 57.32 and s[2]["end"] == 61.16

paths = ["musicvideo/MV-22_x/masters/mv22_x_16x9_subs.mp4",
         "musicvideo/MV-22_x/masters/mv22_x_16x9.mp4",
         "musicvideo/MV-22_x/takes/mv22_s01_t1.mp4",
         "musicvideo/MV-22_x/takes/mv22_s01_t2.mp4",
         "musicvideo/MV-22_x/takes/mv22_s10_t2.mp4"]
assert pick_master(paths).endswith("mv22_x_16x9.mp4")
assert pick_take(paths, "S01", "t2").endswith("s01_t2.mp4")
assert pick_take(paths, "S10", "t2").endswith("s10_t2.mp4")
assert pick_take(paths, "S99", "t1") is None
assert parse_cutlist("no table here") == []
print("test_fix_whole_mv OK")

# --- alternate takes: all-projects naming schemes (2026-12-26) ---
from fix_whole_mv import (take_id, alternate_takes, alt_rank,
                          word_overlap)
assert take_id("mv22_s04_t2.mp4") == (4, 2)
assert take_id("media-generation-mv11-s07-t3-0-093ca5cf-8be6.mp4") == (7, 3)
assert take_id("mv24_s12_t1.mp4") == (12, 1)
assert take_id("mv22_i_love_spaghetti_16x9.mp4") is None
assert take_id("seg_11_s12_0.mp4") is None
paths2 = ["musicvideo/X/takes/media-generation-mv11-s07-t1-0-aa.mp4",
          "musicvideo/X/takes/media-generation-mv11-s07-t2-0-bb.mp4",
          "musicvideo/X/takes/mv11_s07_t2.mp4",
          "musicvideo/X/takes/.thumbnails/media-generation-mv11-s07-t3-0-cc.jpg",
          "musicvideo/X/work/segments/seg_06_s07_0.mp4",
          "musicvideo/X/takes/mv11_s08_t1.mp4"]
alts = alternate_takes(paths2, "S07", exclude=paths2[0])
assert alts == ["musicvideo/X/takes/mv11_s07_t2.mp4"], alts
assert pick_take(paths2, "S07", "t2").endswith("mv11_s07_t2.mp4")
# proven-impossible must not outrank merely-bad on BAD alone
bad_cert = {"bad": "0/0", "cert": 602,
            "phoneme": "PHONEME-GATE p90=461ms nucleus_max=661ms"}
bad_plain = {"bad": "0/1", "cert": 100,
             "phoneme": "PHONEME-GATE p90=119ms nucleus_max=306ms"}
assert alt_rank(bad_plain) < alt_rank(bad_cert)

# --- coverage selection quality ---
MV24 = """
| # | Slot | Frames | Time (s) | Take | Kind | k / slice | Content |
|---|---|---|---|---|---|---|---|
| 8 | S08 | 1668-1745 | 69.52-72.72 | s08_t3 | cover L03 | slice 3.0, k 1 | Twist |
| 12 | S12 | 2129-2305 | 88.72-96.04 | s12_t1 | SINGING L08+L09 | W | Hush |
| 13 | S13 | 2305-2515 | 96.04-104.79 | s13_t1 | cover | k 0.875 | Dawn |
| 22 | S22 | 3699-3814 | 154.14-158.92 | s22_t1 | head cover + SINGING L19 | W | Final |
"""
sc = parse_cutlist(MV24)
kinds = {x["scene"]: x["kind"] for x in sc}
assert kinds == {"S08": "cover", "S12": "singing",
                 "S13": "cover", "S22": "singing"}, kinds
# --- coverage: unique unused footage only (2026-12-27) ---
# Old coverage replayed master instrumental spans already in
# the assembly ("bad scene reuse"). Master spans are never
# eligible; coverage is a montage of wordless take segments
# the assembly does not show, each allocated once ever.
from fix_whole_mv import free_intervals, plan_coverage
assert free_intervals([(2.0, 5.0)], 0.0, 10.0) == [(0.0, 2.0),
                                                  (5.0, 10.0)]
assert free_intervals([(0.0, 9.0)], 0.0, 10.0) == []
segs = [
    {"take": "a.mp4", "scene": "S09", "start": 5.6, "end": 10.0,
     "motion": 30.0},
    {"take": "b.mp4", "scene": "S08", "start": 6.4, "end": 10.0,
     "motion": 25.0},
    {"take": "c.mp4", "scene": "S20", "start": 6.3, "end": 10.0,
     "motion": 20.0},
    {"take": "d.mp4", "scene": "S14", "start": 6.6, "end": 10.0,
     "motion": 15.0},
]
# 11.86s hole (MV-22 S25): montage of unique pieces, adjacent
# source scenes differ, ratios near-natural, total exact
plan = plan_coverage(segs, 11.86, [], {"S24", "S25"})
assert plan and abs(sum(p[3] for p in plan) - 11.86) < 0.01, plan
assert all(0.85 <= p[3] / p[2] <= 1.18 for p in plan), plan
assert all(plan[i][0]["scene"] != plan[i + 1][0]["scene"]
           for i in range(len(plan) - 1)), plan
# allocated intervals are never reused for the next hole
used = [(p[0]["take"], p[1], p[1] + p[2]) for p in plan]
plan2 = plan_coverage(segs, 5.34, used, {"S06", "S08"})
if plan2:
    for seg, a, ln, _ in plan2:
        for t, ua, ub in used:
            assert not (t == seg["take"] and a < ub
                        and ua < a + ln), (plan2, used)
# segment bounds survive allocation (render pad clamp reads
# seg_start; allocation mutates start -- MV-22 coverage clips
# rendered 0.3s truncated when render clamped to mutated start)
assert all(p[0]["seg_start"] <= p[1] for p in plan), plan
# exhaustion = None (caller keeps master timing, labelled)
assert plan_coverage(segs, 60.0, [], set()) is None
assert plan_coverage([], 5.0, [], set()) is None
# neighbour scenes excluded (no jump pop / apparent reuse)
plan3 = plan_coverage(segs, 3.0, [], {"S09", "S08", "S20"})
assert plan3 and all(p[0]["scene"] == "S14" for p in plan3), plan3
assert word_overlap([{"word": " x", "start": 70.0, "end": 71.0}], 69.52, 72.72) == 1
print("test_fix_whole_mv coverage/alternate OK")

# --- duplicate audit: replay detection (2026-12-27) ---
from duplicate_audit import duplicate_spans
base = [hash(i * 2654435761 % (2 ** 64)) for i in range(200)]
# replay frames 20-29 at position 120 (2fps: 10-15s -> 60-65s)
replay = base[:120] + base[20:30] + base[130:]
spans = duplicate_spans(replay, fps=2.0)
assert spans and abs(spans[0][0] - 10.0) < 1.0 \
    and abs(spans[0][2] - 60.0) < 1.0, spans
assert duplicate_spans(base, fps=2.0) == []
print("test_fix_whole_mv duplicate audit OK")
