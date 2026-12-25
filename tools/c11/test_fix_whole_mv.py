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
