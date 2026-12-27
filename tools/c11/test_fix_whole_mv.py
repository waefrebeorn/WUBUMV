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
                          choose_coverage, word_overlap)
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
words = [{"word": " x", "start": 70.0, "end": 71.0}]
tgt = [x for x in sc if x["scene"] == "S12"][0]
pick = choose_coverage(sc, tgt, words, {}, {"S08": 30.0, "S13": 10.0})
# S13 wordless tier0 beats nearer/higher-motion cover-over-lyric S08
assert pick["src"]["scene"] == "S13" and pick["tier"] == 0, pick
assert pick["ratio"] == 1.0  # 8.75s span cropped to 7.32s hole
# word-bearing span with no cover mark is rejected outright
fake = [{"scene": "S01", "start": 0.0, "end": 10.0, "kind": "instrumental",
         "singing": False},
        {"scene": "S02", "start": 10.0, "end": 15.0, "kind": "singing",
         "singing": True}]
assert choose_coverage(fake, fake[1],
                       [{"word": " y", "start": 2.0, "end": 3.0}],
                       {}, {}) is None
assert word_overlap(words, 69.52, 72.72) == 1
# reuse penalty + window rotation: MV-22 cluster must not repeat
# one identical clip; second use of a long span offsets the crop
inst = [{"scene": "S02", "start": 8.10, "end": 14.72,
         "kind": "instrumental", "singing": False},
        {"scene": "S18", "start": 107.86, "end": 116.00,
         "kind": "instrumental", "singing": False},
        {"scene": "S19", "start": 116.00, "end": 124.24,
         "kind": "instrumental", "singing": False}]
hole = {"scene": "S25", "start": 162.54, "end": 174.40,
        "kind": "singing", "singing": True}
p1 = choose_coverage(inst + [hole], hole, [], {},
                     {"S02": 19.1, "S18": 28.2, "S19": 20.1})
# 11.86s hole: longest/highest-motion S18 (ratio 1.46) beats
# nearest S19 (1.44, lower motion) only if score says so; either
# way ratio is a slow morph, never a silent whole-span stretch
assert p1["ratio"] > 1.4 and p1["tier"] == 0, p1
small = {"scene": "S04", "start": 19.72, "end": 25.44,
         "kind": "singing", "singing": True}
pa = choose_coverage(inst + [small], small, [], {},
                     {"S02": 19.1, "S18": 28.2, "S19": 20.1})
assert pa["src"]["scene"] == "S02" and pa["ratio"] == 1.0, pa
pb = choose_coverage(inst + [small], small, [], {"S02": 1},
                     {"S02": 19.1, "S18": 28.2, "S19": 20.1})
# unique footage only (2026-12-26): used S02 ineligible, no offset reuse
assert pb["src"]["scene"] != "S02" and pb["offset"] == 0, pb
assert choose_coverage(inst + [small], small, [],
                       {"S02": 1, "S18": 1, "S19": 1}, {}) is None
print("test_fix_whole_mv coverage/alternate OK")
