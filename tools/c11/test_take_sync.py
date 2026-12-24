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
