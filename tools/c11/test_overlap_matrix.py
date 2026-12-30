#!/usr/bin/env python3
"""Known-answer test: reject take with green syllables gets picked."""
import json, os, tempfile
import overlap_matrix as om

HDR = ('word,phoneme,syllable,nucleus,song_start,song_end,'
       'take_start,take_end,start_err_ms,end_err_ms\n')


def take(root, rnd, name, rows, align=1.0, passed=False):
    d = os.path.join(root, rnd, name)
    os.makedirs(d)
    open(os.path.join(d, 'phoneme_errors.csv'), 'w').write(HDR + rows)
    json.dump({'pass': passed, 'align_frac': align},
              open(os.path.join(d, 'gate.json'), 'w'))
    open(d + '.mp4', 'w').close()
    return d


with tempfile.TemporaryDirectory() as root:
    # take A: syllable 1 green, syllable 2 nucleus 200ms (red)
    a = take(root, 'v2', 'sub01_1',
             'lemons,L,0,0,1.0,1.1,0,0,+0,+0\n'
             'lemons,EH,0,1,1.1,1.2,0,0,+10,+10\n'
             'lemons,M,1,0,1.2,1.3,0,0,+0,+0\n'
             'lemons,AH,1,1,1.3,1.4,0,0,+200,+0\n')
    # take B (reject overall): syllable 1 red, syllable 2 green
    b = take(root, 'v3', 'sub01_1_reroll',
             'lemons,L,0,0,1.0,1.1,0,0,+0,+0\n'
             'lemons,EH,0,1,1.1,1.2,0,0,+180,+0\n'
             'lemons,M,1,0,1.2,1.3,0,0,+0,+0\n'
             'lemons,AH,1,1,1.3,1.4,0,0,+20,+20\n')
    # take C stand-in: only first syllable said
    c = take(root, 'v4', 'sub01_1_standin',
             'lemons,L,0,0,1.0,1.1,0,0,+0,+0\n'
             'lemons,EH,0,1,1.1,1.2,0,0,+5,+5\n', align=0.5)
    m = om.build([a, b, c])['1']
    assert m['stats']['n_syllables'] == 2, m['stats']
    assert m['stats']['combined_pass'], m['stats']
    spans = m['director_spans']
    assert len(spans) == 2 and 'v3' in spans[1]['take'], spans
    crow = [r for r in m['takes'] if 'standin' in r['take']][0]
    assert crow['cells'][1] is None  # absent, never green
    assert '✅' in om.to_md({'1': m})
print('overlap_matrix OK')
