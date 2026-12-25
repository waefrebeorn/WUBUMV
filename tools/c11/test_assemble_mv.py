#!/usr/bin/env python3
"""assemble_mv timing: non-grid scene starts, position frame counts."""
import subprocess, sys, tempfile
from pathlib import Path
import numpy as np

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    assert r.returncode == 0, (cmd, r.stderr[-500:])
    return r

with tempfile.TemporaryDirectory(dir='.') as td:
    td = Path(td)
    # master: red 0-1s, green 1-2, blue 2-3 at 24fps + sine audio
    run(['ffmpeg','-v','error','-y',
         '-f','lavfi','-i','color=red:s=128x72:r=24:d=1',
         '-f','lavfi','-i','color=green:s=128x72:r=24:d=1',
         '-f','lavfi','-i','color=blue:s=128x72:r=24:d=1',
         '-f','lavfi','-i','sine=frequency=440:d=3',
         '-filter_complex','[0][1][2]concat=n=3:v=1:a=0[v]',
         '-map','[v]','-map','3:a','-c:v','libx264','-pix_fmt','yuv420p',
         '-c:a','aac',str(td/'master.mp4')])
    (td/'scenes.csv').write_text(
        'scene,start_s,end_s,clip\nS1,0,0.52,\nS2,0.52,1.52,\nS3,1.52,3.0,\n')
    run([sys.executable,'assemble_mv.py','--master',str(td/'master.mp4'),
         '--scenes',str(td/'scenes.csv'),'--out',str(td/'out.mp4'),
         '--scratch',str(td/'scratch')])
    # extract frames at 48fps, check colors at key times
    run(['ffmpeg','-v','error','-y','-i',str(td/'out.mp4'),
         '-vf','scale=16:9','-fps_mode','passthrough','-pix_fmt','rgb24',str(td/'f_%04d.raw')])
    frames = sorted(td.glob('f_*.raw'))
    assert abs(len(frames) - 144) <= 1, len(frames)  # position-based total
    def color_at(t):
        f = frames[min(int(t * 48), len(frames) - 1)]
        a = np.fromfile(f, dtype=np.uint8).reshape(9, 16, 3).mean(axis=(0, 1))
        return 'rgb'[int(np.argmax(a))]
    # covering frame kept: just after non-grid scene start still red,
    # color switches at the true 1s/2s boundaries, not a scene early
    assert color_at(0.51) == 'r' and color_at(0.55) == 'r', color_at(0.55)
    assert color_at(0.95) == 'r' and color_at(1.05) == 'g'
    assert color_at(1.51) == 'g' and color_at(1.55) == 'g'
    assert color_at(1.95) == 'g' and color_at(2.05) == 'b'
print('TESTS-OK assemble_mv timing')
