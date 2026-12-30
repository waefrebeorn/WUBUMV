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

# no take dead, long song breath: neighbour-stretch merges prev
# syllable + breath into one eased segment (0.5/(0.5+1.0)=33%, in
# syllable band) -- slow morph, NO freeze, onsets unmoved (wave3)
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 0.5, 1.0, 11.5, 12.0)], 10, 12.0)
assert not gap_segs(g), g
light = [x for x in g if x['label'] == 'light'][0]
assert light['policy'] == 'syllable+neighbour-stretch', light
assert abs(light['speed_pct'] - 33.3) < 0.1 and 'SLOW-SYLLABLE' in light['verdict'], light  # in-band, under 40% floor: warn, not BAD
assert [x[1] for x in a] == [10, 11.5, 12.0], a  # he onset unmoved
# merged speed out of band (0.5/2.5=20%) -> hold past cap = BAD-GAP
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 0.5, 1.0, 12.5, 13.0)], 10, 13.0)
gs = gap_segs(g)
assert gs and gs[0]['type'] == 'hold' and 'BAD-GAP' in gs[0]['verdict'], gs
# gap secant >200% with borrow caps exhausted (short prev syllable,
# long take pause) but merged in syllable band -> neighbour-stretch
a, g = segs([W('off', 0, 0.9, 10, 11.0), W('your', 2.9, 3.2, 11.0, 11.3)], 10, 11.3)
assert not gap_segs(g), g
off = [x for x in g if x['label'] == 'off'][0]
assert 'neighbour-stretch' in off['policy'] and off['verdict'] == 'ok', off
assert off['speed_pct'] == 290.0, off  # merged speed, not 244% gap secant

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
# final sustain uses real take footage at natural speed (0.8), no
# invented gap/borrow (MV-22 S09 tail, 2026-12-26)
assert a[-1][0] == 0.8 and a[-1][1] == 10.8, a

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
assert all(x['policy'] == 'syllable' for x in g), g  # no stretch label noise


# zero-duration song word dropped, not dx=0 crash (MV-15 yet, MV-17 grid)
a, g = segs([W('the', 0, 0.16, 63.12, 63.12),
             W('group', 0.16, 0.6, 63.12, 63.8)], 63.12, 63.8)
assert [x['label'] for x in g] == ['group'], g
assert all(x['verdict'] == 'ok' for x in g), g


# overlapping word ends clamp, not crash (MV-16 singing 60.02 > the 60.00)
a, g = segs([W('singing', 0, 0.84, 59.5, 60.02),
             W('the', 0.84, 1.0, 60.0, 60.2)], 59.5, 60.2)
assert all(x['verdict'].startswith('ok') for x in g), g

# --- sub-span selection: take sings the line twice ---
def TW(word, t0, dur=0.4):
    return {'word': word, 'start': t0, 'end': t0 + dur}
song_line = [TW(w, i * 0.5) for i, w in enumerate('he looks for victims'.split())]
# identical renditions: earliest wins, span is first copy only
take2 = song_line + [TW(w['word'], 3.0 + w['start']) for w in song_line]
pairs, span = ss.select_take_span(take2, song_line)
assert span == (0, 4), (pairs, span)
assert [t for t, s in pairs if t is not None] == [0, 1, 2, 3], pairs
# second rendition at song tempo, first sung 2x slow: second wins
slow = [TW(w['word'], i * 1.0, 0.8) for i, w in enumerate(song_line)]
take2b = slow + [TW(w['word'], 5.0 + w['start']) for w in song_line]
pairs, span = ss.select_take_span(take2b, song_line)
assert span == (4, 8), (pairs, span)
# chatter prefix/suffix discarded; extra word INSIDE span still counted
take3 = [TW('yeah', 0)] + [TW(w['word'], 1 + w['start']) for w in song_line] \
        + [TW('woo', 4)]
pairs, span = ss.select_take_span(take3, song_line)
assert span == (1, 5), (pairs, span)
take4 = [TW('he', 0), TW('uh', 0.5), TW('looks', 1.0), TW('for', 1.5),
         TW('victims', 2.0)]
pairs, span = ss.select_take_span(take4, song_line)
assert span == (0, 5) and (1, None) in pairs, (pairs, span)
# single rendition: span is the whole take (old behavior preserved)
pairs, span = ss.select_take_span(song_line, song_line)
assert span == (0, 4) and pairs == [(0, 0), (1, 1), (2, 2), (3, 3)], (pairs, span)
assert ss.select_take_span([], song_line) == ([], (0, 0))

# --- borrow from next syllable when the previous tail is not enough ---
# prev 'a' song 0.2/take 0.42: tail cap 0.06. Gap take 0.36 song 0:
# need 0.18 for 200% secant -> 0.06 prev + 0.06 next (ceiling,
# lowered 0.12->0.06 2026-12-25: 120ms delayed onset read as late
# singing). Secant 300% now refuses BAD-GAP instead of displacing
# the onset; next onset delayed only 0.06.
a, g = segs([W('a', 0, 0.42, 10, 10.2), W('b', 0.78, 1.28, 10.2, 10.7)],
            10, 10.7)
gs = gap_segs(g)
assert len(gs) == 1 and gs[0]['policy'] == 'morph-borrow-both', gs
assert gs[0]['speed_pct'] == 300.0 and gs[0]['song0'] == 10.14, gs
assert 'BAD-GAP' in gs[0]['verdict'], gs
b_seg = [x for x in g if x['label'] == 'b'][0]
assert b_seg['song0'] == 10.26, b_seg
# prev tail alone enough -> next onset NOT delayed (old behavior)
a, g = segs([W('light', 0, 0.36, 10, 10.5), W('he', 0.86, 1.1, 10.5, 11.0)],
            10, 11.0)
assert [x for x in g if x['label'] == 'he'][0]['song0'] == 10.5, g
# borrow-next ceiling: huge dead span still BAD-GAP, never delays >60ms
a, g = segs([W('a', 0, 0.42, 10, 10.2), W('b', 2.42, 2.92, 10.2, 10.7)],
            10, 10.7)
gs = gap_segs(g)
assert gs and 'BAD-GAP' in gs[0]['verdict'], gs
assert [x for x in g if x['label'] == 'b'][0]['song0'] == 10.26, g

# --- take floor/ceiling: dead footage stops at discarded rendition ---
a, g = plan_segments([W('he', 5.0, 5.5, 10.5, 11.0)], 10.0, 11.6,
                     take_dur=9.0, take_floor=4.8, take_ceil=6.0)
assert a[0][0] >= 4.8 and a[-1][0] <= 6.0, a

# --- SyncNet-style windowed offset scan (synthetic known answer) ---
rng = np.random.default_rng(7)
t24 = np.arange(0, 6, 1 / 24)
av = np.zeros_like(t24)
for c in (0.5, 1.3, 2.1, 2.9, 3.8, 4.6, 5.4):  # onset pulses
    av += np.exp(-((t24 - c) ** 2) / (2 * 0.03 ** 2))
av += 0.05 * rng.standard_normal(len(t24))
# mouth late by 0.125s: mv(t) = av(t-0.125) -> offset (audio-mouth) -0.125
mv = np.interp(t24 - 0.125, t24, av) + 0.05 * rng.standard_normal(len(t24))
sc = ss.windowed_offset_scan(t24, mv, t24, av, fps=24)
assert sc and abs(sc['offset_s'] + 0.125) <= 1 / 24, sc
assert sc['confidence'] > 0.15 and sc['windows'] >= 10, sc
# synced mouth: offset ~0
sc0 = ss.windowed_offset_scan(t24, av.copy(), t24, av, fps=24)
assert sc0 and abs(sc0['offset_s']) <= 1 / 24, sc0
# flat mouth signal: no usable windows, never a fake score
assert ss.windowed_offset_scan(t24, np.ones_like(t24), t24, av) is None
# audio onset series fires at level jumps, quiet elsewhere
x = np.zeros(16000); x[8000:] = 0.5 * np.sin(np.arange(8000) * 0.3)
ot, ov = ss.audio_onset_series(x, 16000, fps=24)
assert len(ot) == len(ov) and ov.max() > 1.0
assert int(np.argmax(ov)) in (11, 12, 13), np.argmax(ov)

print('TESTS-OK syllable_sync')

# load_words: every canonical SONG_WORDS shape in the repo (wave2)
import json as _json
for _raw in ([{"w": "he", "s": 1, "e": 2}], [{"w": "he", "start": 1, "end": 2}],
             [{"word": "he", "t0": 1, "t1": 2}], [["he", 1, 2]],
             {"words": [{"w": "he", "s": 1, "e": 2}]}):
    _fd, _fn = tempfile.mkstemp(suffix=".json")
    os.write(_fd, _json.dumps(_raw).encode()); os.close(_fd)
    assert ss.load_words(_fn) == [{"word": "he", "start": 1, "end": 2}], _raw
    os.unlink(_fn)
print('TESTS-OK load_words formats')

# zero song gap + take pause + borrow caps exhausted: collapse, no
# duplicate-song anchor (MV-32 S18 syl_warp exit-1 crash)
def _W(word, ts, te, ss_, se):
    return {"word": word, "take_start": ts, "take_end": te,
            "song_start": ss_, "song_end": se,
            "syllables": [(word, ts, ss_)]}
_a, _g = plan_segments([_W("off", 2.12, 2.76, 102.4, 102.5),
                        _W("off", 3.32, 4.20, 102.5, 102.6)],
                       102.4, 103.0, take_dur=5.0)
assert all(_a[i][1] > _a[i-1][1] for i in range(1, len(_a))), _a
assert any("BAD" in x["verdict"] for x in _g), _g
print('TESTS-OK zero-song-gap collapse')

# --- slow floor (SAUCE/32): borrow neighbour take footage, flag rest ---
# slow syllable 30% eats 50ms into following dead span -> exactly 40%,
# gap 120% -> 110% (never under floor), every onset song time unmoved
a, g = segs([W('light', 0, 0.15, 10, 10.5), W('he', 0.75, 1.25, 11, 11.5)],
            10, 11.5)
light = [x for x in g if x['label'] == 'light'][0]
gap = gap_segs(g)[0]
assert light['speed_pct'] == 40.0 and light['policy'] == 'syllable+slow-borrow', light
assert gap['speed_pct'] == 110.0 and gap['policy'].endswith('+slow-lent'), gap
assert [x[1] for x in a] == [10, 10.5, 11, 11.5], a  # onsets unmoved
assert not any('SLOW-' in x['verdict'] for x in g), g
# slow gap 30% eats into previous syllable tail: 100% -> 90%, gap -> 40%
a, g = segs([W('light', 0, 0.5, 10, 10.5), W('he', 0.65, 1.15, 11, 11.5)],
            10, 11.5)
gap = gap_segs(g)[0]
assert gap['speed_pct'] == 40.0 and gap['policy'].endswith('+slow-borrow'), gap
assert [x for x in g if x['label'] == 'light'][0]['speed_pct'] == 90.0, g
assert [x[1] for x in a] == [10, 10.5, 11, 11.5], a
# partial borrow: lender stops AT the floor, borrower stays flagged
a, g = segs([W('light', 0, 0.125, 10, 10.5), W('he', 0.375, 0.875, 11, 11.5)],
            10, 11.5)
light = [x for x in g if x['label'] == 'light'][0]
assert light['speed_pct'] == 35.0 and 'SLOW-SYLLABLE' in light['verdict'], light
assert gap_segs(g)[0]['speed_pct'] == 40.0, g  # lender never under floor
# no neighbour to borrow from: flagged warn, verdict still ok-prefixed
a, g = segs([W('light', 0, 0.15, 10, 10.5), W('he', 0.15, 0.65, 10.5, 11)],
            10, 11)
assert 'SLOW-SYLLABLE' in g[0]['verdict'] and g[0]['verdict'].startswith('ok'), g
# slow_floor=0 disables borrow + flag (old behaviour exactly)
a, g = plan_segments([W('light', 0, 0.15, 10, 10.5),
                      W('he', 0.75, 1.25, 11, 11.5)], 10, 11.5, slow_floor=0)
assert g[0]['speed_pct'] == 30.0 and g[0]['verdict'] == 'ok', g
assert a[1][0] == 0.15, a
# bad slow_floor refused, not silently clamped
try:
    plan_segments([W('a', 0, 0.5, 10, 10.5)], 10, 10.5, slow_floor=1.0)
    raise AssertionError('slow_floor=1 accepted')
except ValueError:
    pass
print('TESTS-OK slow-floor borrow/flag')

# --- desync fixes 2026-12-25 ---
# lead-in < GAP_MIN_DUR must still anchor at song_start, else the
# clip starts at first-word time and assembly places it early
a, g = segs([W('hi', 0.5, 0.9, 10.1, 10.5)], 10.0, 10.5, dur=2.0)
assert a[0][1] == 10.0, a  # first anchor song time == scene start
a, g = segs([W('hi', 0.05, 0.45, 10.1, 10.5)], 10.0, 10.5, dur=2.0)
assert a[0][1] == 10.0, a  # no take dead footage: hold/transition anchor
# borrow-next ceiling: onset delay never past 60ms
assert ss.NEXT_BORROW_MAX <= 0.06
# onset refinement: whisper start bleeding over silence moves to voice
sr = 16000
x = np.zeros(sr * 2); x[int(1.06 * sr):int(1.5 * sr)] = 0.5 * np.sin(
    2 * np.pi * 220 * np.arange(int(0.44 * sr)) / sr)
words, moves = ss.refine_word_onsets(
    [{'word': 'I', 'start': 0.0, 'end': 1.16}], x, sr)
assert 1.0 < words[0]['start'] < 1.12, words
# full-mix word (no silence) untouched
x2 = 0.3 * np.sin(2 * np.pi * 220 * np.arange(sr * 2) / sr)
words, moves = ss.refine_word_onsets(
    [{'word': 'I', 'start': 0.0, 'end': 1.16}], x2, sr)
assert words[0]['start'] == 0.0, words
print('desync-fix tests ok')

# --- whole-video fall-apart fixes 2026-12-26 ---
# phrase borrow: take pause 1.4s vs song gap 0.2s after a 4-word
# phrase; one-syllable borrow caps out, phrase ramp must bring the
# gap secant into band without any segment leaving its band
words = [W('a', 0, 0.9, 10, 10.5), W('b', 0.9, 1.8, 10.5, 11.0),
         W('c', 1.8, 2.7, 11.0, 11.5), W('d', 2.7, 3.6, 11.5, 12.0),
         W('e', 4.75, 5.65, 12.2, 12.7)]
a, g = segs(words, 10, 12.7, dur=6.0)
gs = gap_segs(g)
assert gs and 'BAD' not in gs[0]['verdict'], gs
assert 'phrase-borrow' in gs[0]['policy'], gs
assert all('BAD' not in x['verdict'] for x in g), g
# marginal 320% syllable: <=40ms endpoint shift brings it to 300%
a, g = segs([W('a', 0, 0.64, 10, 10.2), W('b', 0.64, 1.14, 10.2, 10.7)],
            10, 10.7, dur=2.0)
assert all('BAD' not in x['verdict'] for x in g), g
print('whole-video phrase-borrow tests ok')

# sheet transcript authority: ASR 'and for the old mouse' must
# become sheet 'Penne for the older mouths', windows in scene
import tempfile as _tf
from pathlib import Path
from syllable_sync import sheet_song_words
_tl = Path(_tf.mkdtemp()) / "LYRIC_TIMELINE.md"
_tl.write_text("| L24 | Verse | — | — | unmatched | Penne for the older mouths |\n"
               "| L25 | Verse | 63.46 | 65.48 | confirmed | Easy to eat that way |\n")
_asr = [{"word": w, "start": s, "end": e} for w, s, e in
        [("and", 0, .7), ("for", .7, 1), ("the", 1, 1.2),
         ("old", 1.2, 1.6), ("mouse", 1.6, 2.3), ("easy", 2.3, 2.9)]]
_sheet = sheet_song_words(_tl, "L24-L25", 61.16, 65.48, _asr)
assert [w["word"] for w in _sheet][:5] == \
    ["Penne", "for", "the", "older", "mouths"], _sheet
assert all(-0.15 <= w["start"] < w["end"] <= 4.47 for w in _sheet), _sheet
print('sheet transcript tests ok')

assert ss.fa_transcript(["vitamin", "C", "penne"]) == ["vitamin", "see", "penne"]

# sheet window cap (SAUCE/45): proportional prior over a long line
# span must not exceed 1.2s per word -- a wider window is no prior
# and FA drifts onto backing repeats (MV-22 S22 meatballs).
import tempfile, os
with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
    f.write("| L01 | Chorus | 10.00 | 20.00 | confirmed | With the sauce and meatballs |\n")
    _lyr = f.name
_sheet = ss.sheet_song_words(_lyr, "L01", 10.0, 20.0, [])
os.unlink(_lyr)
assert _sheet and all(w["end"] - w["start"] <= 1.2 + 1e-9 for w in _sheet), _sheet
assert [w["word"] for w in _sheet] == ["With", "the", "sauce", "and", "meatballs"]
print("test_syllable_sync window-cap OK")

# symmetric sustain merge (slopswap 2a): one-sided long pause is
# dead time, nucleus end must NOT stretch across it
def _fa(word, s, e):
    return {"word": word, "start": s, "end": e,
            "syllables": [(word, s, e, 1.0)],
            "phonemes": [{"start": s, "end": e}]}
_song = [_fa("no", 0.40, 0.48), _fa("first", 1.80, 2.02)]
_take = [_fa("no", 0.36, 0.48), _fa("first", 1.50, 1.90)]
ss.merge_sustain_ends(_song, _take, 3.78, 5.28)
assert _take[0]["end"] == 0.48 and _song[0]["end"] == 0.48, (_song, _take)
# held vowel BOTH sides (chorus 'I'): long merge still applies
_song = [_fa("i", 0.0, 0.02), _fa("love", 1.0, 1.4)]
_take = [_fa("i", 0.0, 0.02), _fa("love", 1.1, 1.5)]
ss.merge_sustain_ends(_song, _take, 1.4, 1.5)
assert _song[0]["end"] == 1.0 and _take[0]["end"] == 1.1, (_song, _take)
print("test_syllable_sync symmetric sustain OK")

# stand-in mismatch (slopswap 5a/13a): shortened prompt detected
_m = ss.standin_mismatch(
    "billboards that say she wont have sex with you unless youve got lemons".split(),
    [{"word": w} for w in "Billboards love lemons unless got lemons".split()])
assert _m and _m["matched_frac"] < 0.8 and _m["missing_song_spans"], _m
assert ss.standin_mismatch("no first you roll out".split(),
                           [{"word": w} for w in "No first you roll out".split()]) is None
print("test_syllable_sync standin OK")
