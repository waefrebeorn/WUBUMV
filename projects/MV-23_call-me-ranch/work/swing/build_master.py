import json, os, subprocess, sys, hashlib
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SEG = os.path.join(P, "work/segments"); os.makedirs(SEG, exist_ok=True)
FPS = 24
# (scene, take, [(kind, take_start, k, out_start, out_end)])
# k = phrase warp (song span / take span) from work/qc/take_qc.json (chosen takes).
# W = warped sung span; N = natural cover (head/tail/montage). setpts FIRST, then fps=24.
PLAN = [
 (1,  "mv23_s01_t1.mp4", [("W",0.00,1.017,0.00,8.56)]),
 (2,  "mv23_s02_t1.mp4", [("W",0.00,1.425,8.56,18.02),("N",6.64,1.0,18.02,18.70)]),
 (3,  "mv23_s03_t1.mp4", [("W",0.00,0.882,18.70,24.98)]),
 (4,  "mv23_s04_t1.mp4", [("W",0.00,0.626,24.98,29.86)]),  # head 0.38 folded into warp (span k 0.577)
 (5,  "mv23_s05_t1.mp4", [("N",1.06,1.0,29.86,30.00),("W",1.20,0.770,30.00,34.82)]),
 (6,  "mv23_s06_t2.mp4", [("W",1.80,0.686,34.82,39.84)]),
 (7,  "mv23_s07_t1.mp4", [("W",0.00,1.102,39.84,49.58)]),
 (8,  "mv23_s08_t1.mp4", [("W",1.02,0.961,49.58,57.04)]),
 (9,  "mv23_s09_t1.mp4", [("W",0.00,0.913,57.04,64.60)]),
 (10, "mv23_s10_t1.mp4", [("W",0.00,1.023,64.60,70.92)]),
 (11, "mv23_s11_t1.mp4", [("W",1.28,0.860,70.92,77.66)]),
 (12, "mv23_s12_t1.mp4", [("N",0.96,1.0,77.66,78.16),("W",1.46,0.855,78.16,85.00)]),
 (13, "mv23_s13_t2.mp4", [("W",0.00,0.655,85.00,90.02)]),  # head 0.30 folded into warp (span k 0.616)
 (14, "mv23_s14_t2.mp4", [("W",0.00,1.008,90.02,100.00),("N",8.90,1.0,100.00,101.00)]),  # tail: held-look second re-used (take ends 9.90)
 (15, "mv23_s15_t1.mp4", [("W",0.70,0.935,101.00,108.54)]),
 (16, "mv23_s16_t1.mp4", [("W",0.00,0.786,108.54,115.72)]),  # head 0.26 folded into warp (span k 0.757)
 (17, "mv23_s17_t1.mp4", [("W",1.18,0.718,115.72,122.04)]),
 (18, "mv23_s18_t2.mp4", [("N",0.00,1.0,122.04,123.30),("N",1.50,1.0,123.30,125.72),("N",3.00,1.0,125.72,127.18),("N",4.50,1.0,127.18,128.10),("N",5.80,1.0,128.10,129.44),("N",7.20,1.0,129.44,130.78),("N",8.60,1.0,130.78,131.88)]),  # chant-relay montage sub-cuts on chant onsets
 (19, "mv23_s19_t1.mp4", [("W",0.00,1.094,131.88,136.76),("N",4.46,1.094,136.76,142.82)]),  # song sings hook 2x; take 1x -> 2nd iteration = disclosed reveal cover
 (20, "mv23_s20_t2.mp4", [("W",0.00,0.820,142.82,150.04)]),
 (21, "mv23_s21_t1.mp4", [("W",0.00,0.815,150.04,157.60)]),
 (22, "mv23_s22_t1.mp4", [("W",0.00,0.604,157.60,163.24)]),
 (23, "mv23_s23_t1.mp4", [("W",0.00,0.969,163.24,169.42),("N",6.38,1.0,169.42,170.74)]),
 (24, "mv23_s24_t1.mp4", [("W",0.00,0.726,170.74,174.76),("N",5.54,1.0,174.76,176.80)]),  # lyric span ends 174.76; grid tail is documented ASR hallucination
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
        out = os.path.join(SEG, f"seg_{n:02d}_{i}.mp4")
        got, dur = seg(take, ts, k, nfr, out)
        msg = f"S{n}.{i} {kind} k={k} want {nfr}f got {got} dur {dur:.3f} (want {nfr/24:.3f})"
        print(msg, flush=True); log.write(msg+"\n"); log.flush()
        assert got == nfr, f"frame mismatch S{n}.{i}: want {nfr} got {got}"
        assert abs(dur - nfr/24) < 0.08, f"duration mismatch S{n}.{i}: {dur} vs {nfr/24}"
        total += got
        concat.append(out)
        segs_meta.append({"scene":n,"part":i,"kind":kind,"take":takef,"take_start":ts,"k":k,"out":[o0,o1],"frames":got,"md5":md5f(out)})
        # checkpoint after EVERY segment (daemon-restart hardening)
        json.dump(segs_meta, open(manifest_path,"w"), indent=1)
        notes.write(f"segment S{n}.{i} built: {nfr}f md5 {segs_meta[-1]['md5']}\n"); notes.flush()
print("TOTAL planned frames:", total, "target", round(176.80*24), flush=True)
log.write(f"TOTAL planned frames: {total} target {round(176.80*24)}\n"); log.close()
assert total == round(176.80*24), f"TOTAL {total} != 4243"
with open(os.path.join(SEG,"concat.txt"),"w") as f:
    for c in concat: f.write(f"file '{c}'\n")
joined = os.path.join(P,"work/swing/joined.mp4")
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",
                os.path.join(SEG,"concat.txt"),"-c","copy",joined], check=True)
notes.write(f"joined.mp4 built: total {total}f\n"); notes.close()
print("SEGMENTS DONE ->", joined, flush=True)
