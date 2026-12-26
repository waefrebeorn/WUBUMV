#!/usr/bin/env python3
"""Phoneme grouping + HARD GATE tests (SAUCE/38)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from phoneme import grapheme_units, phoneme_spans, hard_gate

# grapheme units: digraphs, silent e, doubled consonant, ranges sane
u = grapheme_units("spaghetti")
assert [x[0] for x in u] == ["s", "p", "a", "gh", "e", "tt", "i"], u
assert u[-1][4] == len("spaghetti")
assert [x[0] for x in grapheme_units("love")] == ["l", "o", "ve"]
assert [x[0] for x in grapheme_units("cheese")] == ["ch", "ee", "se"]
assert [x[1] for x in grapheme_units("singing")] == \
    ["S", "IH", "NG", "IH", "NG"]

# phoneme spans inherit aligned char spans; nucleus = first vowel
cs = [(i * 0.05, i * 0.05 + 0.05, 0.9) for i in range(9)]
ph = phoneme_spans("spaghetti", cs, [(0, 4), (4, 7), (7, 9)])
nuc = [p for p in ph if p["nucleus"]]
assert [p["phoneme"] for p in nuc] == ["AE", "EH", "IH"], ph
assert nuc[0]["start"] == 0.10 and not nuc[0]["syllable_onset"]
assert ph[0]["syllable_onset"] and ph[4]["syllable_onset"]

GOOD = dict(bad=False, align_frac=0.95, mouth_inconclusive=False,
            mouth_lag_ok=True, scan_falsifies=False,
            peak_errs_ms=[20, 30, 40, 50], n_syllables=4,
            phon_errs_ms=[10, 20, 30, 40, 50],
            nucleus_errs_ms=[20, 30])
ok, reasons, stats = hard_gate(**GOOD)
assert ok and not reasons, (reasons, stats)

# Splice map (2026-12-26): take audio is lip-synced to its video,
# so a proven per-phoneme FA splice passes even when the generic
# mouth ROI is INCONCLUSIVE; conclusive mouth disagreement rejects.
ok, reasons, _ = hard_gate(**{**GOOD, "mouth_inconclusive": True,
                              "peak_errs_ms": []})
assert ok and not reasons, reasons
ok, reasons, _ = hard_gate(**{**GOOD, "mouth_lag_ok": False})
assert not ok and any("conclusively" in r for r in reasons), reasons

# phoneme squish: median/p90/nucleus over threshold rejects
ok, reasons, _ = hard_gate(**{**GOOD,
                              "phon_errs_ms": [90, 100, 110, 200],
                              "nucleus_errs_ms": [200]})
assert not ok and len(reasons) >= 3, reasons

# mouth peaks sparse / late rejects
ok, reasons, _ = hard_gate(**{**GOOD, "peak_errs_ms": [200],
                              "n_syllables": 10})
assert not ok and len(reasons) >= 2, reasons

# BAD segment / low alignment rejects even if everything else good
ok, _, _ = hard_gate(**{**GOOD, "bad": True})
assert not ok
ok, _, _ = hard_gate(**{**GOOD, "align_frac": 0.5})
assert not ok

# no phonemes measured (legacy whisper path) can never pass
ok, reasons, _ = hard_gate(**{**GOOD, "phon_errs_ms": [],
                              "nucleus_errs_ms": []})
assert not ok, reasons

print("test_phoneme OK")

# ENDPOINT ALIGNMENT: every phoneme carries start AND end spans;
# a bad END error alone (onsets perfect) must REJECT via the gate
assert all(p["end"] > p["start"] for p in ph), ph
ok, reasons, _ = hard_gate(**{**GOOD,
                              "phon_errs_ms": [5, 5, 5, 5, 300, 300],
                              "nucleus_errs_ms": [5, 300]})
assert not ok, reasons
print("test_phoneme endpoint OK")

# endpoint tiling: phoneme end = next phoneme onset, never the
# peaky CTC char end (sauce~AO 3.2%/325% pair, MV-22 S22)
from phoneme import phoneme_spans
sp = phoneme_spans("sauce", [(0.0,0.02,0.9),(0.02,0.04,0.9),
                             (0.04,0.06,0.9),(0.5,0.52,0.9),
                             (0.52,0.54,0.9)], [(0,5)])
for cur, nxt in zip(sp, sp[1:]):
    assert cur["end"] == nxt["start"], sp
assert sp[-1]["end"] >= 0.54, sp
print("test_phoneme tiling OK")
