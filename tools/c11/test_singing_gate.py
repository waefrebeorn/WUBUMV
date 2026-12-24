#!/usr/bin/env python3
"""Unit tests for singing_gate pure functions (no media needed)."""
import sys
sys.path.insert(0, '.')
import numpy as np
from singing_gate import vocal_fracs, slots
import tempfile, os

# 10s take (200x50ms): sings first 5s loud, dead tail.
# Whole-take scoring refused shipped lips takes like this (0.50);
# span-window scoring must see the singing.
e = np.concatenate([np.full(100, 0.2), np.full(100, 0.001)])
whole, win = vocal_fracs(e, span_s=5.0)
assert whole == 0.5 and win == 1.0, (whole, win)
# no span = whole-take behaviour preserved
assert vocal_fracs(e) == (0.5, 0.5)
# span >= take = whole
assert vocal_fracs(e, span_s=30.0) == (0.5, 0.5)
# sparse held line: loud 1s in every 5s window stays refused
e2 = np.full(200, 0.001); e2[::5] = 0.2
whole, win = vocal_fracs(e2, span_s=5.0)
assert win < 0.70, (whole, win)
# silent / empty do not crash or pass
assert vocal_fracs(np.zeros(10), span_s=1.0)[1] == 0.0
assert vocal_fracs(np.array([]), span_s=1.0) == (0.0, 0.0)

# slots: lips/SINGING/SINGER only, S01 included, reversed dropped, deduped
fd, fn = tempfile.mkstemp(suffix='.md')
os.write(fd, b"| S01 | 0.00-5.00 | lips |\n"
             b"| S04 | 18.48-25.04 | lips |\n"
             b"| S04 | 18.48-25.04 | lips |\n"
             b"| S08 | 50.44-44.80 | lips |\n"
             b"| S11 | 82.54-88.72 | SINGING |\n"
             b"| S12 | 88.72-96.04 | cover |\n"
             b"| S13 | 96.04-102.00 | SINGER |\n")
os.close(fd)
assert slots(fn) == [('S01', 0.0, 5.0), ('S04', 18.48, 25.04), ('S11', 82.54, 88.72), ('S13', 96.04, 102.0)], slots(fn)
os.unlink(fn)

print('TESTS-OK singing_gate')
