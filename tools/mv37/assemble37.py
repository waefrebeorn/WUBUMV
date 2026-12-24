"""assemble37.py — MV-37 assembly (house law).
Per-slot conform (trim/tpad, 1280x720 24fps CFR CRF18, silent) -> concat copy -> burn karaoke (ass filter, caption LAST)
-> mux MASTER audio loudnorm two-pass (-14 LUFS / TP -1.0). Gen audio never used. Alterations logged per segment.
Usage: python assemble37.py <segments.json> <out_name>
segments.json: [{"take": name, "t0": sec, "t1": sec, "label": str}] in timeline order; every slot must be covered contiguously from 0.
"""
import json, os, pathlib, re, subprocess, sys
P = pathlib.Path(os.path.expandvars(r"$WUBU_HOME/wubu/loremotion/projects/MV-37_intake_20261213"))
FF = os.path.expandvars(r"$WUBU_HOME/wubu/tools/bin/ffmpeg.exe")
MASTER = str(P/"track.mp3")
ASS = str((P/"work/qc_g1/karaoke37.ass").resolve()).replace("\\","/").replace(":","\\:")
def run(cmd, tag=""):
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(tag, "rc", r.returncode, flush=True)
    if r.returncode: print((r.stdout+r.stderr)[-1200:]); raise SystemExit(1)
    return r
def main():
    segs = json.loads(pathlib.Path(sys.argv[1]).read_text()); outname = sys.argv[2]
    OUT = P/"work/qc_g1/assemble37"; OUT.mkdir(parents=True, exist_ok=True)
    # coverage check
    t = 0.0
    for s in segs:
        assert abs(s["t0"]-t) < 0.05, f"gap/overlap at {s['take']}: slot starts {s['t0']} expected {t}"
        t = s["t1"]
    print("coverage 0 ->", t, "segments", len(segs))
    files=[]
    for i,s in enumerate(segs):
        dur = s["t1"]-s["t0"]; src = P/f"takes/{s['take']}.mp4"
        vf = "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=24,setsar=1,tpad=stop_mode=clone:stop_duration=60,trim=duration=%.3f,setpts=PTS-STARTPTS,format=yuv420p" % dur
        o = OUT/f"seg_{i:03d}.mp4"
        run([FF,"-v","error","-y","-i",str(src),"-vf",vf,"-an","-c:v","libx264","-crf","18","-preset","medium",str(o)], f"seg{i} {s['take']}")
        files.append(str(o.resolve()).replace("\\","/"))
    lst = OUT/"concat.txt"; lst.write_text("".join(f"file '{f}'\n" for f in files))
    joined = OUT/"joined.mp4"
    run([FF,"-v","error","-y","-f","concat","-safe","0","-i",str(lst),"-c","copy",str(joined)], "concat")
    # pass1 measure master
    r = run([FF,"-hide_banner","-i",MASTER,"-af","loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json","-f","null","-"], "loudnorm-measure")
    m = json.loads(re.search(r"\{[^}]*\}", r.stderr, re.S).group(0))
    print("measured:", m)
    ln = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    final = P/outname
    run([FF,"-v","error","-y","-i",str(joined),"-i",MASTER,
         "-vf",f"ass='{ASS}'","-map","0:v","-map","1:a",
         "-af",ln,"-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","192k","-ar","48000",
         "-movflags","+faststart",str(final)], "final")
    print("DONE", final)
if __name__=="__main__": main()
