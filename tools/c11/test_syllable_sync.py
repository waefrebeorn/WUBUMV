#!/usr/bin/env python3
"""Unit tests for syllable_sync pure functions (no ASR/media needed)."""
import sys
sys.path.insert(0, '.')
import syllable_sync as ss
from syllable_sync import split_syllables, align_words, syllable_onsets, plan_segments
import numpy as np

assert split_syllables('victims') == ['vic', 'tims']
assert split_syllables('better') == ['bet', 'ter']
assert split_syllables('likes') == ['likes']      # silent e in -es
assert split_syllables('horses') == ['hor', 'ses']  # but not after s
assert split_syllables('glue') == ['glue']
assert split_syllables('light') == ['light']
assert split_syllables('beautiful') == ['beau', 'ti', 'ful']
assert split_syllables('wanted') == ['wan', 'ted']

take = [{'word': w} for w in 'he looks for victims'.split()]
song = [{'word': w} for w in 'he looks for victims'.split()]
assert align_words(take, song) == [(0,0),(1,1),(2,2),(3,3)]
song2 = [{'word': w} for w in 'he looks victims'.split()]
pairs = align_words(take, song2)
assert (2, None) in pairs, pairs  # gap reported, not silently paired

env = np.zeros(200); env[60:80] = 1.0
on = syllable_onsets({'word': 'victims', 'start': 0.0, 'end': 1.0}, env, 0.01)
assert on[0] == ('vic', 0.0) and 0.35 < on[1][1] < 0.55, on

# --- gap/breath timing: TIME MORPHING ONLY, no cut/fade/hold ---
def W(word, t0, t1, s0, s1):
    return {'word': word, 'take_start': t0, 'take_end': t1,
            'song_start': s0, 'song_end': s1,
            'syllables': [(word, t0, s0)]}
def segs(words, s0, s1, dur=None):
    a, g = plan_segments(words, s0, s1, dur)
    return a, g
def gap_segs(g):
    return [x for x in g if x['type'] in ('gap', 'hold', 'cut')]

# direct: song breath 0.5s, take breath 0.55s -> gap at 110%, no cut/hold
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 1.05, 1.5, 11.0, 11.5)], 10, 11.5)
gs = gap_segs(g)
assert len(gs) == 1 and gs[0]['policy'] == 'direct' and gs[0]['speed_pct'] == 110.0, gs
assert ('light-end', 'gap') in [(x[2], x[3]) for x in a], a

# morph-borrow: take pause 0.5s, song gap 0, prev syllable slow (72%)
# -> borrow 0.25s from light's tail, ramp 100->243->100, onsets unmoved
a, g = segs([W('light', 0, 0.36, 10, 10.5), W('he', 0.86, 1.1, 10.5, 11.0)], 10, 11.0)
gs = gap_segs(g)
assert len(gs) == 1 and gs[0]['type'] == 'gap' and gs[0]['policy'] == 'morph-borrow', gs
assert gs[0]['speed_pct'] == 200.0 and 'time-morph' in gs[0]['verdict'], gs
assert gs[0]['song0'] == 10.25 and gs[0]['song1'] == 10.5, gs  # he onset unmoved
light = [x for x in g if x['label'] == 'light'][0]
assert light['speed_pct'] == 144.0, light  # tail compressed 72% -> 144%
assert not any(x['type'] in ('cut', 'hold') for x in g), g

# morph-fast/borrow: take dead 1.5s, song breath 0.5s -> borrow 0.25, secant 200%
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 2.0, 2.5, 11.0, 11.5)], 10, 11.5)
gs = gap_segs(g)
assert [x['type'] for x in gs] == ['gap'] and gs[0]['speed_pct'] == 200.0, gs

# morph-slow: take dead 0.2s, song breath 0.5s -> ramp down, NO hold
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 0.7, 1.2, 11.0, 11.5)], 10, 11.5)
gs = gap_segs(g)
assert [x['type'] for x in gs] == ['gap'] and gs[0]['policy'] == 'morph-slow', gs
assert gs[0]['speed_pct'] == 40.0 and 'time-morph' in gs[0]['verdict'], gs

# no take dead, long song breath -> hold past cap = BAD-GAP, not slow pan
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 0.5, 1.0, 11.5, 12.0)], 10, 12.0)
gs = gap_segs(g)
assert gs and gs[0]['type'] == 'hold' and 'BAD-GAP' in gs[0]['verdict'], gs

# small transition stays syllable-typed (easing allowed, no gap machinery)
a, g = segs([W('a', 0, 0.4, 10, 10.4), W('b', 0.45, 0.9, 10.45, 10.9)], 10, 10.9)
assert not gap_segs(g), g

# lead-in + tail dead time classified too
a, g = segs([W('he', 1.0, 1.5, 10.5, 11.0)], 10.0, 11.6, dur=2.2)
types = [(x['label'], x['type'], x['policy']) for x in g]
assert types[0][0] == 'lead' and types[0][1] == 'gap', types
assert any(x['label'] == 'he-end' for x in g), types
assert all(x['verdict'].startswith('ok') for x in g), g


# zero song tail must NOT invent 0.5s dead footage (MV-24 S07 land bug)
a, g = segs([W('land', 0, 0.6, 10, 10.8)], 10, 10.8, dur=10.0)
assert not gap_segs(g), g
assert a[-1][0] == 0.6 and a[-1][1] == 10.8, a

# norm keeps unicode/digits; empty never exact-matches
assert ss.norm('200') == '200' and ss.norm('caf\u00e9') == 'caf\u00e9'
assert ss.norm('\u6771\u4eac') == '\u6771\u4eac' and ss.norm('!!!') == ''

# load_words accepts project dict format; parse_roi rejects degenerate
import json, tempfile, os
fd, fn = tempfile.mkstemp(suffix='.json'); os.write(fd, json.dumps(
    {"duration": 9, "words": [{"word": "he", "start": 1, "end": 2}]}).encode()); os.close(fd)
assert ss.load_words(fn)[0]["word"] == "he"; os.unlink(fn)
for bad_roi in ("0.5,0.5,0.4,0.9", "0.1,0.1,0.11,0.9", "x,y,z,w", "0,0,1"):
    try:
        ss.parse_roi(bad_roi, "--mouth-roi"); raise AssertionError(bad_roi)
    except SystemExit:
        pass
assert ss.parse_roi("0.1,0.1,0.5,0.5", "--mouth-roi") == (0.1, 0.1, 0.5, 0.5)


# tiny transition, extreme secant: 20ms song gap, 120ms take pause
# is dead time -> gap morph-borrow, NOT 600% BAD-SYLLABLE (MV-24 S21)
a, g = segs([W('you', 2.40, 2.72, 150.04, 150.26),
             W('i', 2.84, 2.92, 150.28, 150.58)], 150.04, 150.58)
gs = gap_segs(g)
assert len(gs) == 1 and gs[0]['type'] == 'gap' and gs[0]['policy'] == 'morph-borrow', gs
assert gs[0]['speed_pct'] == 200.0 and gs[0]['song1'] == 150.28, gs  # onset unmoved
assert all(x['verdict'].startswith('ok') for x in g), g
# contiguous words (zero gap both sides) still dedupe to syllables only
a, g = segs([W('a', 0, 0.4, 10, 10.4), W('b', 0.4, 0.9, 10.4, 10.9)], 10, 10.9)
assert not gap_segs(g) and all(x['verdict'] == 'ok' for x in g), g


# zero-duration song word dropped, not dx=0 crash (MV-15 yet, MV-17 grid)
a, g = segs([W('the', 0, 0.16, 63.12, 63.12),
             W('group', 0.16, 0.6, 63.12, 63.8)], 63.12, 63.8)
assert [x['label'] for x in g] == ['group'], g
assert all(x['verdict'] == 'ok' for x in g), g


# overlapping word ends clamp, not crash (MV-16 singing 60.02 > the 60.00)
a, g = segs([W('singing', 0, 0.84, 59.5, 60.02),
             W('the', 0.84, 1.0, 60.0, 60.2)], 59.5, 60.2)
assert all(x['verdict'].startswith('ok') for x in g), g

print('TESTS-OK syllable_sync')
