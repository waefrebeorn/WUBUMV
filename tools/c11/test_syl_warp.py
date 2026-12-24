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
             'cuts': 0}, d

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


# --- gap segments: dead-to-dead, trim/hold, BAD-GAP ---
def warp(inp, *args):
    return subprocess.run(['./syl_warp', '-', *args], input=inp,
                          capture_output=True, text=True)
# trim fixture: dead plays 100%, 1.4s cut, resumes 100% -- no slow pan
r = warp('0,0,he,syllable\n0.5,0.5,light-end,gap\n0.55,0.55,gap-trim,cut\n'
         '1.95,0.55,gap-trim,gap\n2.0,0.6,he2,syllable\n2.5,1.1,end,syllable\n',
         '--out', '/tmp/gap_map.csv', '--strict')
assert r.returncode == 0 and 'BAD-GAP 0' in r.stdout, r.stdout
rows = [l.split(',') for l in open('/tmp/gap_map.csv').read().splitlines()[1:]]
assert all(abs(float(x[2]) - 100.0) < 0.01 for x in rows), rows
# off-speed gap (10% slow pan) is BAD-GAP and strict refuses
r = warp('0,0,a,syllable\n0.5,0.5,a-end,gap\n0.6,1.5,b,syllable\n1.1,2.0,end,syllable\n',
         '--strict')
assert r.returncode == 4 and 'BAD-GAP 1' in r.stdout, (r.returncode, r.stdout)
# hold past cap is BAD-GAP; short hold ok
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
# lyrics mode emits gap anchors: take pause 1.0s vs song gap 0 -> cut
r = run('0.0,0.5,0.0,0.5,light\n0.5,1.0,1.5,2.0,he\n')
assert 'light-end,cut' in r.stdout and '1 gaps' in r.stderr, (r.stdout, r.stderr)
w = warp(r.stdout, '--strict')
assert w.returncode == 0 and 'BAD-GAP 0' in w.stdout, w.stdout
# lyrics extend: song breath 0.5, take dead 0.2 -> gap + hold anchors
r = run('0.0,0.5,0.0,0.5,light\n1.0,1.5,0.7,1.2,he\n')
assert 'light-end,gap' in r.stdout and 'gap-hold,hold' in r.stdout, r.stdout
w = warp(r.stdout, '--strict')
assert w.returncode == 0, w.stdout

print('SYL_WARP-LYRICS-OK')
