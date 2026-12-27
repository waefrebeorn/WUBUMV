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
