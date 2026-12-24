#!/usr/bin/env python3
"""Lyric-anchor mode tests for syl_warp (--lyrics)."""
import json, os, re, shutil, subprocess, tempfile

def run(inp, *args):
    r = subprocess.run(['./syl_warp', '--lyrics', '-', *args],
                       input=inp, capture_output=True, text=True)
    return r

def anchors(out):
    rows = []
    for line in out.splitlines():
        if line.startswith('#') or not line.strip():
            continue
        t, s, label = line.split(',', 2)
        rows.append((float(t), float(s), label))
    return rows

# span form: syllable counts + splits (silent e, consonant+le, clusters)
r = run('0.0,0.9,0.1,1.3,beautiful\n0.9,1.2,1.3,1.7,glue\n'
        '1.2,2.1,1.7,2.9,syllable\n2.1,2.5,2.9,3.4,smooth\n')
assert r.returncode == 0, r.stderr
rows = anchors(r.stdout)
labels = [x[2] for x in rows]
assert labels == ['beau', 'ti', 'ful', 'glue', 'syl', 'la', 'ble',
                  'smooth', 'end'], labels
assert all(rows[i][0] < rows[i+1][0] and rows[i][1] < rows[i+1][1]
           for i in range(len(rows) - 1)), rows
assert abs(rows[1][1] - 0.3) < 1e-9 and abs(rows[1][0] - 0.5) < 1e-9, rows
assert '8 syllables' in r.stderr and 'proposal' in r.stdout, (r.stdout, r.stderr)

# onset form + explicit syllable override + tail
r = run('0,0.1,hello\n0.5,0.7,fire,2\n', '--lyric-tail', '0.6')
assert r.returncode == 0, r.stderr
rows = anchors(r.stdout)
assert [x[2] for x in rows] == ['hel', 'lo', 'fire#1', 'fire#2', 'end'], rows
assert abs(rows[-1][1] - 1.1) < 1e-9 and abs(rows[-1][0] - 1.3) < 1e-9, rows

# anchors feed the warp directly
r = run('0.0,0.9,0.1,1.3,beautiful\n0.9,1.2,1.3,1.7,glue\n')
w = subprocess.run(['./syl_warp', '-', '--out', '/tmp/lyr_map.csv'],
                   input=r.stdout, capture_output=True, text=True)
assert w.returncode == 0 and 'warp usable' in w.stdout, w.stdout

# backwards lyric time is an error, never silently reordered
r = run('0.5,0.4,hello\n0.2,0.9,world\n')
assert r.returncode == 3, (r.returncode, r.stdout, r.stderr)
# junk rows skipped and counted; empty input fails
r = run('junk\n0,0,hi\n0.4,0.4,there\n')
assert r.returncode == 0 and '1 skipped' in r.stderr, r.stderr
r = run('# nothing\n')
assert r.returncode == 2, r.returncode
# sub-30ms syllables dropped, not emitted as speed spikes
r = run('0.0,0.05,0.0,0.05,beautiful\n0.05,0.6,0.05,0.6,glue\n')
assert r.returncode == 0 and 'dropped' in r.stderr, r.stderr
rows = anchors(r.stdout)
assert all(rows[i+1][1] - rows[i][1] >= 0.03 for i in range(len(rows) - 1)), rows

# regression: --json is pure JSON (no human table before it)
r = subprocess.run(['./syl_warp', '-', '--json'],
                   input='0,0,a\n0.5,0.5,b\n1,1,c\n', capture_output=True, text=True)
assert r.returncode == 0, r.stderr
d = json.loads(r.stdout)
assert d == {'anchors': 3, 'speed_min_pct': 100.0, 'speed_max_pct': 100.0,
             'warn': 0, 'bad': 0, 'bad_gap': 0, 'gaps': 0, 'holds': 0,
             'cuts': 0, 'slow': 0, 'slow_trough': 0}, d

# regression: custom --max band accepted without tripping default warn bounds
r = subprocess.run(['./syl_warp', '-', '--max', '1.5'],
                   input='0,0,a\n0.5,0.5,b\n1,1,c\n', capture_output=True, text=True)
assert r.returncode == 0, r.stderr

# regression: unknown options and missing option values exit 2
for args in (['-', '--bogus'], ['-', '--fps']):
    r = subprocess.run(['./syl_warp', *args],
                       input='0,0,a\n0.5,0.5,b\n1,1,c\n', capture_output=True, text=True)
    assert r.returncode == 2, (args, r.returncode, r.stdout, r.stderr)
# regression: --ffmpeg expression is raw, inverted (take->song), setpts-ready
with tempfile.TemporaryDirectory() as td:
    anc = os.path.join(td, 'anchors.csv')
    expr = os.path.join(td, 'setpts.txt')
    with open(anc, 'w') as f:
        f.write('0,0,a\n1,2,b\n')  # 1 s take must stretch over 2 s song
    r = subprocess.run(['./syl_warp', anc, '--ffmpeg', expr],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    text = open(expr).read().strip()
    assert text and '#' not in text and '\n' not in text, repr(text)
    if shutil.which('ffmpeg'):
        # render a synthetic 1 s @ 10 fps take through the expression; the
        # output timeline must run 0..1.8 s (take->song), not 0..0.45 s.
        p = subprocess.run(
            ['ffmpeg', '-hide_banner', '-v', 'info',
             '-f', 'lavfi', '-i', 'testsrc=d=1:r=10',
             '-vf', "setpts='%s',showinfo" % text,
             '-f', 'null', '-'],
            capture_output=True, text=True)
        assert p.returncode == 0, p.stderr
        times = [float(x) for x in re.findall(r'pts_time:([0-9.]+)', p.stderr)]
        assert len(times) == 10, times
        assert abs(times[0]) < 1e-6 and abs(times[-1] - 1.8) < 0.11, times
        assert any(abs(t - 1.0) < 0.11 for t in times), times


# --- gap segments: TIME MORPHING ONLY, no cut/fade/hold ---
def warp(inp, *args):
    return subprocess.run(['./syl_warp', '-', *args], input=inp,
                          capture_output=True, text=True)
# time-morph fixture: 0.5s take dead in 0.25s song (secant 200%):
# plateau ramp 100% -> ~243% mid-gap -> 100%, take time continuous
r = warp('0,0,he,syllable\n0.36,0.5,light-end,gap\n'
         '0.86,0.75,he2,syllable\n1.1,1.25,end,syllable\n',
         '--out', '/tmp/gap_map.csv', '--strict', '--fps', '100')
assert r.returncode == 0 and 'BAD-GAP 0' in r.stdout and 'time-morph' in r.stdout, r.stdout
rows = [l.split(',') for l in open('/tmp/gap_map.csv').read().splitlines()[1:]]
gap_rows = [x for x in rows if 0.5 <= float(x[0]) <= 0.75]
speeds = [float(x[2]) for x in gap_rows]
assert abs(speeds[0] - 100) < 5 and abs(speeds[-2] - 100) < 8, speeds  # [-1] is next syllable
assert 230 < max(speeds) < 260, speeds  # plateau peak, not a spike
deltas = [float(rows[i][1]) - float(rows[i-1][1]) for i in range(1, len(rows))]
assert max(deltas) < 0.05, deltas  # continuous: no jump cut anywhere
# legacy cut anchor = BAD-GAP, strict refuses (jump cuts banned)
r = warp('0,0,he,syllable\n0.5,0.5,light-end,cut\n1.0,0.5,he2,syllable\n'
         '1.5,1.0,end,syllable\n', '--strict')
assert r.returncode == 4 and 'BAD-GAP 1' in r.stdout and 'jump cut' in r.stdout, r.stdout
# secant past morph cap (500%) is BAD-GAP: borrow more or cut away
r = warp('0,0,a,syllable\n0.5,0.5,a-end,gap\n1.5,0.7,b,syllable\n2.0,1.2,end,syllable\n',
         '--strict')
assert r.returncode == 4 and 'BAD-GAP 1' in r.stdout, (r.returncode, r.stdout)
# morph-slow: 0.2s dead stretched over 0.5s song (40%) ramps, no hold
r = warp('0,0,a,syllable\n0.5,0.5,a-end,gap\n0.7,1.0,b,syllable\n1.2,1.5,end,syllable\n',
         '--strict', '--out', '/tmp/gap_map2.csv', '--fps', '100')
assert r.returncode == 0 and 'BAD-GAP 0' in r.stdout, r.stdout
rows = [l.split(',') for l in open('/tmp/gap_map2.csv').read().splitlines()[1:]]
speeds = [float(x[2]) for x in rows if 0.5 <= float(x[0]) <= 1.0]
assert min(speeds) > 5 and abs(speeds[0] - 64) < 5, speeds  # trough, never freeze
# hold past cap is BAD-GAP; short hold (no footage) ok
r = warp('0,0,a,syllable\n0.5,0.5,a-end,hold\n0.5,1.5,b,syllable\n1.0,2.0,end,syllable\n',
         '--strict')
assert r.returncode == 4 and 'BAD-GAP 1' in r.stdout, r.stdout
r = warp('0,0,a,syllable\n0.5,0.5,a-end,hold\n0.5,0.8,b,syllable\n1.0,1.3,end,syllable\n',
         '--strict')
assert r.returncode == 0, r.stdout
# dy=0 without hold type / dx=0 without cut type are errors, not warps
for bad_in in ('0,0,a\n0.5,0.5,b\n0.5,1.0,c\n', '0,0,a\n0.5,0.5,b\n1.0,0.5,c\n'):
    r = warp(bad_in)
    assert r.returncode == 3, (bad_in, r.returncode, r.stdout)
# lyrics: take pause 0.5s vs song gap 0 -> time-morph gap borrowing
# 0.25s from light's tail (anchor at song 0.25), NO cut anchor
r = run('0.0,0.5,0.0,0.5,light\n0.5,1.0,1.0,1.5,he\n')
assert 'light-end,gap' in r.stdout and 'cut' not in r.stdout and '1 gaps' in r.stderr, (r.stdout, r.stderr)
assert '0.500,0.250,light-end,gap' in r.stdout, r.stdout
w = warp(r.stdout, '--strict')
assert w.returncode == 0 and 'BAD-GAP 0' in w.stdout, w.stdout
# lyrics extend: song breath 0.5, take dead 0.2 -> morph-slow gap, no hold
r = run('0.0,0.5,0.0,0.5,light\n1.0,1.5,0.7,1.2,he\n')
assert 'light-end,gap' in r.stdout and 'hold' not in r.stdout, r.stdout
w = warp(r.stdout, '--strict')
assert w.returncode == 0, w.stdout

# easing peak >300% inside in-band secants: warn by default,
# BAD-SYLLABLE + strict refuse with --peak-refuse (opt-in)
peak_inp = ('0,0,a\n0.25,1.0,b\n1.15,1.3,c\n1.4,2.3,d\n')
r = warp(peak_inp, '--strict')
assert r.returncode == 0 and 'warn: easing peak' in r.stdout \
    and 'BAD-SYLLABLE 0' in r.stdout, (r.returncode, r.stdout)
r = warp(peak_inp, '--strict', '--peak-refuse')
assert r.returncode == 4 and 'BAD-SYLLABLE 1' in r.stdout \
    and '--peak-refuse' in r.stdout, (r.returncode, r.stdout)
# --peak-refuse is anchors-mode only
r = run('0.0,0.5,0.0,0.5,light\n', '--peak-refuse')
assert r.returncode == 2, (r.returncode, r.stderr)

# lyrics borrow-next parity with syllable_sync: prev tail cap 0.06,
# gap need 0.18 -> next onset delayed 0.12 (0.20 -> 0.32), gap
# anchor borrowed to 0.14; warped strict-clean, no cut/hold
r = run('0.0,0.2,0.0,0.42,a\n0.2,0.7,0.78,1.28,b\n')
assert '0.420,0.140,a-end,gap' in r.stdout, r.stdout
assert '0.780,0.320,b' in r.stdout, r.stdout
w = warp(r.stdout, '--strict')
assert w.returncode == 0 and 'BAD-GAP 0' in w.stdout, w.stdout

# lyrics neighbour-stretch parity: no take dead, 1.0s song breath,
# merged prev syllable 0.5/1.5=33% in band -> NO hold/gap anchor
r = run('0.0,0.5,0.0,0.5,light\n1.5,2.0,0.5,1.0,he\n')
assert 'light-end' not in r.stdout and 'hold' not in r.stdout, r.stdout
w = warp(r.stdout, '--strict')
assert w.returncode == 0 and 'BAD-GAP 0' in w.stdout, w.stdout
# merged out of band (0.5/2.5=20%) -> hold anchor stays, strict refuses
r = run('0.0,0.5,0.0,0.5,light\n2.5,3.0,0.5,1.0,he\n')
assert 'light-end,hold' in r.stdout, r.stdout
w = warp(r.stdout, '--strict')
assert w.returncode == 4 and 'BAD-GAP 1' in w.stdout, w.stdout

print('SYL_WARP-LYRICS-OK')

# --- slow floor (SAUCE/32): SLOW flag is warn, strict still passes ---
r = warp('0,0,a\n0.15,0.5,b\n0.65,1.0,c\n', '--strict')
assert r.returncode == 0 and 'SLOW-SYLLABLE' in r.stdout, r.stdout
assert 'BAD-SYLLABLE 0' in r.stdout and 'SLOW 1' in r.stdout, r.stdout
# gap secant exactly at floor: trough noted, segment not SLOW-GAP
r = warp('0,0,a\n0.5,0.5,a-end,gap\n0.7,1.0,b\n1.2,1.5,end\n', '--strict')
assert r.returncode == 0 and 'slow-trough' in r.stdout, r.stdout
assert 'SLOW-GAP' not in r.stdout and 'SLOW 0 slow-trough 1' in r.stdout, r.stdout
# slow gap secant under floor flags SLOW-GAP; --slow-floor 0 disables
r = warp('0,0,a\n0.5,0.5,a-end,gap\n0.65,1.0,b\n1.15,1.5,end\n', '--strict')
assert r.returncode == 0 and 'SLOW-GAP' in r.stdout, r.stdout
r = warp('0,0,a\n0.15,0.5,b\n0.65,1.0,c\n', '--slow-floor', '0')
assert 'SLOW-SYLLABLE' not in r.stdout and 'SLOW 0' in r.stdout, r.stdout
# custom floor + json counts; bad floor is usage error
r = warp('0,0,a\n0.15,0.5,b\n0.65,1.0,c\n', '--slow-floor', '0.25', '--json')
assert json.loads(r.stdout)['slow'] == 0, r.stdout
r = warp('0,0,a\n1,1,b\n', '--slow-floor', '1.5')
assert r.returncode == 2, (r.returncode, r.stdout, r.stderr)
print('SYL_WARP-SLOW-OK')
