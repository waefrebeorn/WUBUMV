"""Template: cut a planned slot table into segments, concat, mux the untouched song,
burn the caption track. Copy next to a `plan_vN.py` and edit the CONFIG block.

The plan module must expose `SLOTS`: a list of
`(name, s0, s1, [piece, ...])` where each piece is a dict with either
`{"take": "<slug>", "t0", "t1"}` (file `<takes>/<slug>.mp4`) or
`{"kind": "clip", "clip": "assets/broll/x.mp4", "t0", "t1"}`.
`s0/s1` are absolute song seconds; every segment is forced to
`round(s1*24) - round(s0*24)` frames, so the concat cannot drift.

Run it:  python assembly_build.py            # all slots + master
         python assembly_build.py V07 V08    # rebuild named slots only
         python assembly_build.py --no-master
"""
import hashlib
import importlib.util
import pathlib
import subprocess
import sys

# ---- CONFIG -------------------------------------------------------------
PROJECT = pathlib.Path(r"C:/Users/<user>/wubu/loremotion/projects/<MV-slug>")
WORK = PROJECT / "work"
ASM = WORK / "assembly"            # segment tree for this build
TAKES = PROJECT / "takes"
PLAN = WORK / "plan.py"
SONG = pathlib.Path(r"C:/Users/<user>/wubu/loremotion/album/ogg/trackNN.ogg")
ASS = "captions.ass"               # relative to WORK; an absolute Windows path breaks ass=
MASTER = PROJECT / "masters" / "<MV-slug>_master_16x9.mp4"
FF = r"C:/Users/<user>/wubu/tools/bin/ffmpeg.exe"
FP = r"C:/Users/<user>/wubu/tools/bin/ffprobe.exe"
FPS = 24
WIDTH, HEIGHT = 1280, 720
# -------------------------------------------------------------------------

SEG = ASM / "seg"
SEG.mkdir(parents=True, exist_ok=True)
MASTER.parent.mkdir(parents=True, exist_ok=True)

spec = importlib.util.spec_from_file_location("plan", PLAN)
plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plan)


def md5(path):
    return hashlib.md5(pathlib.Path(path).read_bytes()).hexdigest()


def count_frames(path):
    out = subprocess.run([FP, "-v", "error", "-count_frames", "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True).stdout.strip()
    return int(out or 0)


def encode(src, t0, t1, frames, dst, clip=False):
    if clip:
        # vertical b-roll: the centre 9:16 crop also removes a baked caption band
        vf = f"crop=iw:iw*9/16:0:(ih-iw*9/16)/2,scale={WIDTH}:{HEIGHT}:flags=lanczos,fps={FPS}"
    else:
        vf = f"scale={WIDTH}:{HEIGHT}:flags=lanczos,fps={FPS}"
    cmd = [FF, "-v", "error", "-y", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", str(src),
           "-vf", vf, "-frames:v", str(frames), "-an", "-c:v", "libx264", "-preset", "medium",
           "-crf", "14", "-pix_fmt", "yuv420p", str(dst)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"{dst.name}: ffmpeg failed: {r.stderr[-300:]}")
    got = count_frames(dst)
    if got != frames:
        raise SystemExit(f"{dst.name}: wrote {got}f, contract {frames}f — the take is shorter "
                         f"than the slot; split the slot, never stretch the take")
    return dst


def build(name, s0, s1, pieces):
    frames = round(s1 * FPS) - round(s0 * FPS)
    dst = SEG / f"{name}.mp4"
    p = pieces[0]
    if p.get("kind") == "clip":
        src = PROJECT / p["clip"]
        encode(src, p["t0"], p["t1"], frames, dst, clip=True)
    else:
        src = TAKES / f"{p['take']}.mp4"
        if not src.exists():
            raise SystemExit(f"{name}: missing take {src}")
        encode(src, p["t0"], p["t1"], frames, dst)
    print(f"{name}: {frames}f md5={md5(dst)}  {p.get('take') or p.get('clip')}", flush=True)
    return dst


def assemble(order):
    lst = ASM / "concat.txt"
    lst.write_text("".join(f"file '{(SEG / (n + '.mp4')).as_posix()}'\n" for n in order), encoding="utf-8")
    body = ASM / "_picture.mp4"
    subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(body)], check=True)
    # cwd=WORK + relative ass name: a Windows drive colon inside ass= is parsed as options
    subprocess.run([FF, "-v", "error", "-y", "-i", str(body), "-i", str(SONG),
                    "-vf", f"ass={ASS}", "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    str(MASTER)], cwd=str(WORK), check=True)
    print("MASTER", MASTER, MASTER.stat().st_size, "md5", md5(MASTER))
    print("frames", count_frames(MASTER))


def main():
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    for name, s0, s1, pieces in plan.SLOTS:
        if only and name not in only:
            continue
        build(name, s0, s1, pieces)
    if "--no-master" not in sys.argv:
        assemble([n for n, _, _, _ in plan.SLOTS])


if __name__ == "__main__":
    main()
