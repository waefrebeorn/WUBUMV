import json, os, subprocess, hashlib
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEG = os.path.join(P, "work/segments"); os.makedirs(SEG, exist_ok=True)
FPS = 24
F = lambda fr: fr / 24.0
# MV-24 segment plan. (scene, take, [(kind, take_start, k, out_frame_start, out_frame_end)])
# W = warped sung span (k from ASR word-span alignment, phrase-level smooth);
# N = natural/gentle cover (whole-take slow for ~10s windows, k=1 slices for
# short windows). SEGMENT LAW: setpts warp FIRST, then fps=24 resample; every
# segment asserted for frames AND duration. Target total = 3994 frames.
PLAN = [
 (1,  "mv24_s01_t1.mp4", [("N",0.00,1.05833,F(0),F(254))]),
 (2,  "mv24_s02_t1.mp4", [("N",0.00,1.06250,F(254),F(509))]),
 (3,  "mv24_s03_t1.mp4", [("N",0.00,1.05833,F(509),F(763))]),
 (4,  "mv24_s04_t1.mp4", [("N",0.00,1.06250,F(763),F(1018))]),
 (5,  "mv24_s05_t1.mp4", [("N",0.00,1.05833,F(1018),F(1272))]),
 (6,  "mv24_s06_t1.mp4", [("N",0.00,1.05000,F(1272),F(1524))]),
 (7,  "mv24_s07_t2.mp4", [("W",0.00,0.72464,F(1524),F(1668))]),
 (8,  "mv24_s08_t3.mp4", [("N",3.00,1.00000,F(1668),F(1745))]),
 (9,  "mv24_s09_t1.mp4", [("N",1.80,1.00000,F(1745),F(1836))]),
 (10, "mv24_s10_t1.mp4", [("N",1.50,1.00000,F(1836),F(1981))]),
 (11, "mv24_s11_t1.mp4", [("W",0.00,0.90421,F(1981),F(2129))]),
 (12, "mv24_s12_t1.mp4", [("W",0.84,1.14583,F(2129),F(2305))]),
 (13, "mv24_s13_t1.mp4", [("N",0.00,0.87500,F(2305),F(2515))]),
 (14, "mv24_s14_t1.mp4", [("N",0.00,0.86667,F(2515),F(2723))]),
 (15, "mv24_s15_t1.mp4", [("N",2.00,1.00000,F(2723),F(2840))]),
 (16, "mv24_s16_t1.mp4", [("N",2.80,1.00000,F(2840),F(2991))]),
 (17, "mv24_s17_t1.mp4", [("N",0.00,0.80417,F(2991),F(3184))]),
 (18, "mv24_s18_t2.mp4", [("N",1.00,1.00000,F(3184),F(3339))]),
 (19, "mv24_s19_t1.mp4", [("W",0.00,0.74020,F(3339),F(3490))]),
 (20, "mv24_s20_t1.mp4", [("N",3.40,1.00000,F(3490),F(3564))]),
 (21, "mv24_s21_t1.mp4", [("W",0.00,0.95663,F(3564),F(3699))]),
 (22, "mv24_s22_t1.mp4", [("N",0.00,1.00000,F(3699),F(3720)),("W",0.875,1.19960,F(3720),F(3814))]),
 (23, "mv24_s23_t1.mp4", [("N",1.20,1.00000,F(3814),F(3994))]),
]
def frames(o0, o1): return round(o1*FPS) - round(o0*FPS)
def md5f(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()
def seg(take, start, k, n_frames, out):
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
notes = open(os.path.join(P,"work/assembly_notes.md"),"a")
manifest_path = os.path.join(SEG,"segments.json")
segs_meta, concat, total = [], [], 0
for n, takef, parts in PLAN:
    take = os.path.join(P, "takes", takef)
    for i, (kind, ts, k, o0, o1) in enumerate(parts):
        nfr = frames(o0, o1)
        out = os.path.join(SEG, f"seg_{len(segs_meta):02d}_s{n:02d}_{i}.mp4")
        got, dur = seg(take, ts, k, nfr, out)
        msg = f"S{n}.{i} {kind} k={k} want {nfr}f got {got} dur {dur:.3f} (want {nfr/24:.3f})"
        print(msg, flush=True); log.write(msg+"\n"); log.flush()
        assert got == nfr, f"frame mismatch S{n}.{i}: want {nfr} got {got}"
        assert abs(dur - nfr/24) < 0.08, f"duration mismatch S{n}.{i}: {dur} vs {nfr/24}"
        total += got
        concat.append(out)
        segs_meta.append({"scene":n,"part":i,"kind":kind,"take":takef,"take_start":ts,"k":k,"out":[o0,o1],"frames":got,"md5":md5f(out)})
        json.dump(segs_meta, open(manifest_path,"w"), indent=1)
        notes.write(f"segment S{n}.{i} built: {nfr}f md5 {segs_meta[-1]['md5']}\n"); notes.flush()
print("TOTAL planned frames:", total, "target 3994", flush=True)
log.write(f"TOTAL planned frames: {total} target 3994\n"); log.close()
assert total == 3994, f"TOTAL {total} != 3994"
with open(os.path.join(SEG,"concat.txt"),"w") as f:
    for c in concat: f.write(f"file '{c}'\n")
joined = os.path.join(P,"work/swing/joined.mp4")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",
                os.path.join(SEG,"concat.txt"),"-c","copy",joined], check=True)
notes.write(f"joined.mp4 built: total {total}f\n"); notes.close()
print("SEGMENTS DONE ->", joined, flush=True)
