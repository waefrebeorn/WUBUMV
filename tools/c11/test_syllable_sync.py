#!/usr/bin/env python3
"""Unit tests for syllable_sync pure functions (no ASR/media needed)."""
import sys
sys.path.insert(0, '.')
from syllable_sync import split_syllables, align_words, syllable_onsets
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
print('TESTS-OK syllable_sync')
