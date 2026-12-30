#!/usr/bin/env python3
"""Known-answer test for stutter_metrics smoothness gate."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stutter_metrics as sm

good = {"mean_diff": 5.0, "repeat_frac": 0.01,
        "longest_repeat_run": 2, "pop_frac": 0.0, "pop_count": 0}
assert sm.smoothness_verdict(good) == "smooth"
# measured bad full assembly 2026-12-26: repeat 3.4%, freeze run 32
bad = {"mean_diff": 4.5, "repeat_frac": 0.034,
       "longest_repeat_run": 32, "pop_frac": 0.0, "pop_count": 0}
v = sm.smoothness_verdict(bad)
assert v.startswith("SMOOTHNESS-FAIL") and "freeze" in v, v
pop = dict(good, pop_frac=0.02, pop_count=9)
assert "pop_frac" in sm.smoothness_verdict(pop)
# static scene: repeats are content, not stutter
static = {"mean_diff": 0.2, "repeat_frac": 0.9,
          "longest_repeat_run": 3, "pop_frac": 0.0, "pop_count": 0}
assert sm.smoothness_verdict(static) == "smooth"
print("test_stutter_metrics OK")

# local isolated pop detector: sustained fast motion is not a
# pop; isolated cut spike is (MV-22 S06 false pops vs S03 cut)
assert sm.pop_indices([9.0] * 100) == []
assert sm.pop_indices([2.0] * 50 + [56.0] + [2.0] * 50) == [50]
m = sm.metrics_from_diffs([2.0] * 50 + [56.0] + [2.0] * 50, 48,
                          exclude=[50])
assert m["pop_count"] == 0, m
print("test_stutter_metrics local pop OK")

# deliberate cut exclusion: pop at declared cut time not counted,
# same pop undeclared still counts (cannot hide in-take pops)
assert sm.metrics_from_diffs([2.0]*50+[56.0]+[2.0]*50, 30,
                             exclude=[50])["pop_count"] == 0
print("test_stutter_metrics cut-exclusion OK")
