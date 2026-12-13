#!/usr/bin/env python3
"""MV-31 segment builder + concat.
WARP segments: full-take 240-frame PNG extraction (src_%03d.png,
frame 0 = take t=0, 1280x720) + render_warp.py --mode nearest
(renderer B, PCHIP frame-map, nearest-frame, earlier-frame bias),
then PNG sequence -> segment mp4.
COVER segments: setpts from the MV-31 take (MV-29 pattern).
CALLBACK segments (kind B, msg 932): setpts k=1.0 from the MV-30
take file (seg["src"]); MV-30 callback sources are 1152x768 (3:2),
so the scale is aspect-safe (scale-to-cover + center crop to
1280x720 — no distortion, top/bottom cropped, disclosed).
STILL segments: deterministic ffmpeg zoompan Ken Burns
(push-in / pull-out / pan-left / pan-right) from the PASS-graded
storyboard still; 3:2 stills are center-cropped to 16:9 first.
(A crop-expression push-in does NOT work — crop's w/h are fixed at
configure time; zoompan evaluates z/x/y per frame.)
Filter order everywhere: setpts warp FIRST, then fps=24 (MV-22
lesson). Per-segment frame-count AND duration asserts; joined.mp4
asserted for frame count AND duration before any master encode
(MV-17 lesson). Target: 4579 frames / 190.792s.
Resumable: work/segments/segments.json ledger; take-frame
extractions and warp renders are cached and reused."""
import json, os, subprocess, hashlib, sys

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(P, "work/swing")
SEG = os.path.join(P, "work/segments")
TAKES = os.path.join(P, "takes")
STILLS = os.path.join(P, "work/stills/stack")
RENDER_WARP = ("/home/hatch/workspace/research_notes/lipsync-fix-20261122"
               "/prototype_warp/render_warp.py")
os.makedirs(SEG, exist_ok=True)
plan = json.load(open(os.path.join(SW, "plan.json")))
LIMIT = int(os.environ.get("MV31_SEG_LIMIT", "0"))
if LIMIT:
    plan = plan[:LIMIT]
    print(f"LIMITED RUN: first {LIMIT} segments only (concat skipped)")
LEDGER = os.path.join(SEG, "segments.json")
ledger = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()
def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:]); sys.exit(f"{what} failed")
    return r
def probe_frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-count_frames", "-show_entries", "stream=nb_read_frames",
        "-of", "csv=p=0", path], capture_output=True, text=True)
    return int(r.stdout.strip())
def probe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())
def count_pngs(d):
    return len([f for f in os.listdir(d) if f.endswith(".png")]) if os.path.isdir(d) else 0

def ensure_take_frames(take_file):
    """Extract the take's full 240-frame PNG sequence (frame 0 = t=0)."""
    stem = os.path.splitext(take_file)[0]
    fdir = os.path.join(SEG, f"frames_{stem}")
    if count_pngs(fdir) == 240:
        return fdir
    os.makedirs(fdir, exist_ok=True)
    src = os.path.join(TAKES, take_file)
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src,
         "-vf", ("scale=1280:720:force_original_aspect_ratio=increase:"
                "flags=lanczos,crop=1280:720,format=yuv420p"),
         "-start_number", "0", "-compression_level", "1",
         os.path.join(fdir, "src_%03d.png")],
        f"frame extraction {take_file}")
    n = count_pngs(fdir)
    assert n == 240, f"{take_file}: extracted {n} frames, expected 240"
    return fdir

# Ken Burns via zoompan (the crop filter cannot vary its output window
# size per frame — its w/h are fixed at configure time, so a crop-based
# push-in fails with "Error when evaluating the expression". zoompan
# evaluates z/x/y per output frame; `on` is the 0-based output frame
# index, NM1 = n-1 so the move completes on the last frame. Input is
# pre-scaled to 2560x1440 (16:9, center-cropped) for zoom-in quality.
KB = {
  "push-in":  ("zoompan=z='1+0.15*on/{NM1}':x='iw/2-(iw/zoom/2)':"
              "y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24"),
  "pull-out": ("zoompan=z='1.15-0.15*on/{NM1}':x='iw/2-(iw/zoom/2)':"
              "y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=24"),
  "pan-left": ("zoompan=z='1.15':x='(iw-iw/zoom)*(1-on/{NM1})':"
              "y='(ih-ih/zoom)/2':d=1:s=1280x720:fps=24"),
  "pan-right": ("zoompan=z='1.15':x='(iw-iw/zoom)*(on/{NM1})':"
               "y='(ih-ih/zoom)/2':d=1:s=1280x720:fps=24"),
}

def seg_key(seg, n):
    parts = [seg["kind"], seg["take"], str(seg["take_start"]), str(seg["k"]),
             str(seg["out"][0]), str(seg["out"][1]), str(n),
             str(seg.get("take_span", "")), str(seg.get("cb_id", "")),
             str(seg.get("move", ""))]
    return "|".join(parts)

built = []
for i, seg in enumerate(plan):
    n = seg["frames"][1] - seg["frames"][0]
    key = seg_key(seg, n)
    out = os.path.join(SEG, f"seg_{i:03d}_s{seg['scene']:02d}.mp4")
    if ledger.get(key) == out and os.path.exists(out) and probe_frames(out) == n:
        built.append(out); print(f"[{i}] cached {out}", flush=True); continue
    kind = seg["kind"]
    if kind == "W":
        fdir = ensure_take_frames(seg["take"])
        wdir = os.path.join(SEG, f"warp_{i:03d}")
        os.makedirs(wdir, exist_ok=True)
        sw_p = os.path.join(wdir, "song_words.json")
        tw_p = os.path.join(wdir, "take_words.json")
        json.dump(seg["song_words"], open(sw_p, "w"))
        json.dump(seg["take_words"], open(tw_p, "w"))
        t0, t1 = seg["take_span"]; s0, s1 = seg["song_span"]
        n_warp = int(round((s1 - s0) * 24))
        assert abs(n_warp - n) <= 1, \
            f"segment {i}: warp frames {n_warp} vs plan {n}"
        if count_pngs(wdir) != n_warp:
            run(["python3", RENDER_WARP, "--mode", "nearest",
                 "--src-frames", fdir, "--song-words", sw_p,
                 "--take-words", tw_p,
                 "--seg-take-span", f"{t0},{t1}",
                 "--seg-song-span", f"{s0},{s1}",
                 "--out-dir", wdir,
                 "--map-out", os.path.join(wdir, "warp_map.json"),
                 "--log-out", os.path.join(wdir, "warp_render_log.json")],
                f"warp render segment {i}")
            assert count_pngs(wdir) == n_warp, \
                f"segment {i}: warp produced {count_pngs(wdir)} frames, expected {n_warp}"
        run(["ffmpeg", "-nostdin", "-v", "error", "-y",
             "-framerate", "24", "-i", os.path.join(wdir, "frame_%03d.png"),
             "-vf", "format=yuv420p,tpad=stop_mode=clone:stop_duration=3",
             "-frames:v", str(n), "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", out],
            f"warp encode segment {i}")
    elif kind in ("C", "B"):
        src = seg["src"] if kind == "B" else os.path.join(TAKES, seg["take"])
        vf = (f"setpts=(PTS-STARTPTS)*{seg['k']:.5f},fps=24,"
              "scale=1280:720:force_original_aspect_ratio=increase:"
              "flags=lanczos,crop=1280:720,format=yuv420p,"
              "tpad=stop_mode=clone:stop_duration=3")
        run(["ffmpeg", "-nostdin", "-v", "error", "-y",
             "-ss", f"{seg['take_start']:.3f}", "-i", src,
             "-vf", vf, "-frames:v", str(n), "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", out],
            f"cover/callback encode segment {i}")
    elif kind == "S":
        still = os.path.join(STILLS, seg["take"][len("STILL:"):])
        dur = n / 24.0
        nm1 = max(1, n - 1)
        kb = KB[seg.get("move", "push-in")].format(NM1=nm1)
        vf = (f"scale=2560:-2,crop=2560:1440,{kb},fps=24,"
              "format=yuv420p,tpad=stop_mode=clone:stop_duration=3")
        run(["ffmpeg", "-nostdin", "-v", "error", "-y",
             "-loop", "1", "-framerate", "24", "-t", f"{dur:.4f}", "-i", still,
             "-vf", vf, "-frames:v", str(n), "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", out],
            f"still encode segment {i}")
    else:
        sys.exit(f"segment {i}: unknown kind {kind!r}")
    got = probe_frames(out)
    assert got == n, f"segment {i}: {got} frames != {n}"
    dur = probe_dur(out)
    assert abs(dur - n / 24) < 0.05, f"segment {i}: dur {dur} != {n/24}"
    ledger[key] = out; built.append(out)
    json.dump(ledger, open(LEDGER, "w"), indent=1)
    print(f"[{i}] built {out} ({n}f, {dur:.3f}s, kind {kind})", flush=True)

if LIMIT:
    print(f"LIMITED RUN done: {len(built)} segments built (concat skipped)")
    sys.exit(0)
lst = os.path.join(SEG, "concat.txt")
with open(lst, "w") as f:
    for b in built: f.write(f"file '{b}'\n")
joined = os.path.join(SW, "joined.mp4")
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat",
     "-safe", "0", "-i", lst, "-c", "copy", joined], "concat")
jf, jd = probe_frames(joined), probe_dur(joined)
print(f"joined.mp4: {jf} frames, {jd:.3f}s, md5 {md5(joined)}")
assert jf == 4579, f"joined frames {jf} != 4579"
assert abs(jd - 4579 / 24) < 0.1, f"joined duration {jd} != {4579/24:.3f}"
print("JOINED ASSERT PASS: 4579 frames AND duration OK — safe to encode master")
