#!/usr/bin/env python3
"""Lyric-anchor mode tests for syl_warp (--lyrics)."""
import json, subprocess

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
             'warn': 0, 'bad': 0}, d

# regression: custom --max band accepted without tripping default warn bounds
r = subprocess.run(['./syl_warp', '-', '--max', '1.5'],
                   input='0,0,a\n0.5,0.5,b\n1,1,c\n', capture_output=True, text=True)
assert r.returncode == 0, r.stderr

# regression: unknown options and missing option values exit 2
for args in (['-', '--bogus'], ['-', '--fps']):
    r = subprocess.run(['./syl_warp', *args],
                       input='0,0,a\n0.5,0.5,b\n1,1,c\n', capture_output=True, text=True)
    assert r.returncode == 2, (args, r.returncode, r.stdout, r.stderr)
print('SYL_WARP-LYRICS-OK')
