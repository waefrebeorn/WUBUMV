#!/usr/bin/env python3
"""Unit tests for syllable_sync pure functions (no ASR/media needed)."""
import sys
sys.path.insert(0, '.')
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

print('TESTS-OK syllable_sync')
