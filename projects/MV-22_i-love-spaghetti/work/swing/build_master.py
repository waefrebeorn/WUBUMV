import json, os, subprocess, sys
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEG = os.path.join(P, "work/segments"); os.makedirs(SEG, exist_ok=True)
FPS = 24
# (scene, take, [(kind, take_start, k, out_start, out_end)])
# k values final (incl. the S09/S12/S16 timeline-span corrections).
PLAN = [
 (1,  "mv22_s01_t2.mp4", [("N",0.00,1.470,0.00,3.38),("W",2.30,0.613,3.38,5.44),("N",5.66,1.0,5.44,8.10)]),
 (2,  "mv22_s02_t1.mp4", [("N",0.30,1.0,8.10,14.72)]),
 (3,  "mv22_s03_t1.mp4", [("W",1.76,1.208,14.72,19.72)]),
 (4,  "mv22_s04_t1.mp4", [("W",0.00,0.640,19.72,25.44)]),
 (5,  "mv22_s05_t1.mp4", [("W",0.00,0.836,25.44,31.24)]),
 (6,  "mv22_s06_t1.mp4", [("W",0.00,0.949,31.24,39.88),("N",9.10,2.0,39.88,41.68)]),
 (7,  "mv22_s07_t1.mp4", [("W",0.00,0.824,41.68,47.02)]),
 (8,  "mv22_s08_t1.mp4", [("W",0.00,0.765,47.02,51.76)]),
 (9,  "mv22_s09_t1.mp4", [("W",0.00,1.080,51.76,56.88),("N",4.74,1.0,56.88,57.32)]),
 (10, "mv22_s10_t2.mp4", [("W",0.00,0.513,57.32,61.16)]),
 (11, "mv22_s11_t1.mp4", [("W",0.88,0.841,61.16,67.40)]),
 (12, "mv22_s12_t1.mp4", [("W",0.00,0.686,67.40,72.64),("N",7.64,1.0,72.64,73.62)]),
 (13, "mv22_s13_t1.mp4", [("W",0.00,0.928,73.62,81.86),("N",8.88,1.607,81.86,83.66)]),
 (14, "mv22_s14_t1.mp4", [("W",0.42,0.932,83.66,89.10)]),
 (15, "mv22_s15_t1.mp4", [("W",0.00,0.672,89.10,93.78)]),
 (16, "mv22_s16_t1.mp4", [("W",0.00,0.963,93.78,99.04),("N",5.46,1.0,99.04,99.96)]),
 (17, "mv22_s17_t1.mp4", [("N",0.20,1.0,99.96,101.56),("N",2.00,1.0,101.56,102.58),("N",3.02,1.0,102.58,104.24),("N",5.00,1.0,104.24,105.16),("N",6.00,1.0,105.16,106.14),("N",7.00,1.0,106.14,107.02),("N",8.60,1.0,107.02,107.86)]),
 (18, "mv22_s18_t1.mp4", [("N",0.40,1.0,107.86,116.00)]),
 (19, "mv22_s19_t1.mp4", [("N",0.30,1.0,116.00,124.24)]),
 (20, "mv22_s20_t1.mp4", [("W",0.00,0.735,124.24,128.46)]),
 (21, "mv22_s21_t1.mp4", [("W",0.00,0.801,128.46,134.50),("N",7.54,1.0,134.50,135.74)]),
 (22, "mv22_s22_t1.mp4", [("W",0.00,1.157,135.74,142.96)]),
 (23, "mv22_s23_t1.mp4", [("N",0.98,1.0,142.96,143.40),("W",1.42,0.995,143.40,151.44)]),
 (24, "mv22_s24_t1.mp4", [("W",0.00,0.849,151.44,157.52),("N",7.16,1.768,157.52,162.54)]),
 (25, "mv22_s25_t1.mp4", [("W",0.00,1.351,162.54,171.70),("N",6.78,1.0,171.70,174.40)]),
]
def frames(o0, o1): return round(o1*FPS) - round(o0*FPS)
def seg(take, start, k, n_frames, out):
    # setpts FIRST (warp the timeline), then fps=24 resamples the warped timeline
    # to uniform 24fps -> exactly n_frames spanning the design output duration.
    vf = f"setpts={k}*(PTS-STARTPTS),fps=24,scale=1280:720:flags=lanczos,format=yuv420p,tpad=stop_mode=clone:stop_duration=3"
    cmd = ["ffmpeg","-y","-loglevel","error","-ss",str(start),"-i",take,"-vf",vf,
           "-frames:v",str(n_frames),"-an","-c:v","libx264","-preset","veryfast","-crf","14",out]
    subprocess.run(cmd, check=True)
    got = int(subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-count_frames",
        "-show_entries","stream=nb_read_frames","-of","csv=p=0",out], capture_output=True, text=True).stdout.strip())
    dur = float(subprocess.run(["ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","stream=duration","-of","csv=p=0",out], capture_output=True, text=True).stdout.strip())
    return got, dur
log = open(os.path.join(P,"work/swing/build.log"),"w")
segs_meta, concat, total = [], [], 0
for n, takef, parts in PLAN:
    take = os.path.join(P, "takes", takef)
    for i, (kind, ts, k, o0, o1) in enumerate(parts):
        nfr = frames(o0, o1)
        out = os.path.join(SEG, f"seg_{n:02d}_{i}.mp4")
        got, dur = seg(take, ts, k, nfr, out)
        msg = f"S{n}.{i} {kind} k={k} want {nfr}f got {got} dur {dur:.3f} (want {nfr/24:.3f})"
        print(msg, flush=True); log.write(msg+"\n"); log.flush()
        assert got == nfr, f"frame mismatch S{n}.{i}: want {nfr} got {got}"
        assert abs(dur - nfr/24) < 0.08, f"duration mismatch S{n}.{i}: {dur} vs {nfr/24}"
        total += got
        concat.append(out)
        segs_meta.append({"scene":n,"part":i,"kind":kind,"take":takef,"take_start":ts,"k":k,"out":[o0,o1],"frames":got})
print("TOTAL planned frames:", total, "target", round(174.40*24), flush=True)
log.write(f"TOTAL planned frames: {total} target {round(174.40*24)}\n"); log.close()
assert total == round(174.40*24), f"TOTAL {total} != 4186"
with open(os.path.join(P,"work/segments/concat.txt"),"w") as f:
    for c in concat: f.write(f"file '{c}'\n")
joined = os.path.join(P,"work/swing/joined.mp4")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",
                os.path.join(P,"work/segments/concat.txt"),"-c","copy",joined], check=True)
json.dump(segs_meta, open(os.path.join(P,"work/segments/segments.json"),"w"), indent=1)
print("SEGMENTS DONE ->", joined, flush=True)
