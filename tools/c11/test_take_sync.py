#!/usr/bin/env python3
"""Synthetic known-answer tests for take_sync (44.1 kHz, find-start, JSON)."""
import json, math, random, struct, subprocess, sys, wave

random.seed(7)
SR = 44100
song = [0.0] * (SR * 40)
for b in range(80):
    t0 = b * 0.5 + random.uniform(0, 0.2)
    f = random.choice([220, 330, 440, 550]); dur = random.uniform(0.08, 0.25)
    for i in range(int(dur * SR)):
        idx = int(t0 * SR) + i
        if idx < len(song):
            song[idx] += 0.6 * math.sin(2 * math.pi * f * i / SR) * (1 - i / (dur * SR))

def write(path, x):
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b''.join(struct.pack('<h', max(-32767, min(32767, int(v * 32767)))) for v in x))
    w.close()

write('/tmp/ts_song.wav', song)
take = [0.0] * int(0.32 * SR) + song[int(12 * SR):int(20 * SR) - int(0.32 * SR)]
write('/tmp/ts_take.wav', take)

def run(*args):
    out = subprocess.run(['./take_sync', '/tmp/ts_take.wav', '/tmp/ts_song.wav', *args],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)  # JSON mode must be pure JSON

r = run('--song-start', '12', '--envelope', '--json')
assert abs(r['median_lag_ms'] + 320) < 15, r  # exact at 44.1 kHz, not -353
r = run('--find-start', '--json')
assert abs(r['song_start_s'] - 11.68) < 0.05, r
assert r['verdict'] == 'IN SYNC', r
print('TAKE_SYNC-TESTS-OK')

# --- beat aliasing + confidence honesty (16 kHz periodic fixtures) ---
SR = 16000
def bursts(dur, pattern, beat=0.5, seed=1):
    rnd = random.Random(seed); x = [0.0] * int(dur * SR); b = 0
    while b * beat < dur - 0.3:
        amp = pattern[b % len(pattern)]; t0 = b * beat
        for i in range(int(0.18 * SR)):
            idx = int(t0 * SR) + i
            if 0 <= idx < len(x):
                x[idx] += amp * math.sin(2 * math.pi * 330 * i / SR) * (1 - i / (0.18 * SR))
        b += 1
    return x

def run2(take, song, *args):
    write('/tmp/ts2_take.wav', take); write('/tmp/ts2_song.wav', song)
    out = subprocess.run(['./take_sync', '/tmp/ts2_take.wav', '/tmp/ts2_song.wav', *args],
                         capture_output=True, text=True)
    assert out.returncode == 0, out.stderr
    return json.loads(out.stdout)

song = bursts(40, [1, .3, .6, .3, .9, .3, .5, .2])  # phrase over the beat
take = song[int(10*SR):int(18*SR)]
r = run2(take, song, '--song-start', '10', '--envelope', '--json')
assert abs(r['median_lag_ms']) < 30 and r['confidence'] == 'high', r
assert r['beat_period_ms'] >= 250 and r['global_margin'] > 0.05, r
# content one beat late: true lag -500 must beat the alias at 0
late = [0.0] * int(.5*SR) + song[int(10*SR):int(18*SR) - int(.5*SR)]
r = run2(late, song, '--song-start', '10', '--envelope', '--json',
         '--anchors-out', '/tmp/ts2_anchors.csv')
assert abs(r['median_lag_ms'] + 500) < 30, r
rows = [l for l in open('/tmp/ts2_anchors.csv') if not l.startswith('#')]
assert rows[0].startswith('0.500,0.000,start'), rows[:2]  # no negative song rows
assert all(float(l.split(',')[1]) >= 0 for l in rows), rows
# pure periodic envelope: alias is a true tie, confidence must not be high
pure = bursts(40, [1, .3])
r = run2(pure[int(10*SR):int(18*SR)], pure, '--song-start', '10', '--envelope', '--json')
assert r['global_margin'] < 0.01 and r['confidence'] != 'high', r
assert abs(r['median_lag_ms']) < 30, r  # tie broken to asserted start
# repeated chorus: perfect windows, ambiguous location -> low
seg = bursts(8, [1, .4, .7, .2, .9, .5], seed=3)
r = run2(seg, seg + [0.0]*int(4*SR) + seg + [0.0]*int(4*SR), '--find-start', '--json')
assert r['ambiguous'] == 1 and r['confidence'] == 'low', r
assert r['confidence_score'] <= 0.39, r
# unrelated periodic take: windows alias happily, global corr exposes it
r = run2(bursts(8, [.2, .9, .3, 1, .4], beat=0.37, seed=9), song,
         '--song-start', '10', '--envelope', '--json')
assert r['confidence'] == 'low' and r['global_corr'] < 0.12, r
# raw waveform mode: no global lag, must not read low by construction
r = run2(take, song, '--song-start', '10', '--json')
assert r['confidence'] == 'high' and abs(r['median_lag_ms']) < 30, r
print('TAKE_SYNC-ALIAS-CONFIDENCE-OK')
