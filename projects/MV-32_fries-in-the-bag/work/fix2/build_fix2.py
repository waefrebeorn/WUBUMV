#!/usr/bin/env python3
"""MV-32 FIX2 segment builder + concat.
- Segments outside any re-chunk run, C members of split runs, and
  all B (callback) segments: copied BYTE-IDENTICAL from the fix1
  segment build (work/fix/segments/) — the edit cannot drift.
- Merged runs: ONE segment rendered from the run's capped map
  (MV-30 fix2 render_capped.py) over the run's member frame total.
- Split runs: each W member rendered from its own capped map.
Frame counts per shot are identical to fix1 by construction;
joined_fix2.mp4 asserted 4138 frames / 172.417s before any master
encode (MV-17 lesson). Exactly ONE assembly pass owns it.
Resumable: work/fix2/segments/segments_fix2.json ledger."""
import json, os, shutil, subprocess, sys, hashlib

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
FIX2 = os.path.join(P, "work/fix2")
SEG1 = os.path.join(FIX, "segments")
SEG2 = os.path.join(FIX2, "segments")
MAPS = os.path.join(FIX2, "maps")
RENDER = os.path.join(FIX2, "render_capped.py")
os.makedirs(SEG2, exist_ok=True)
plan = json.load(open(os.path.join(FIX, "plan_fix1.json")))["segments"]
summary = json.load(open(os.path.join(FIX2, "map_summary.json")))
choices = {c["run"]: c for c in summary["choices"]}
assert summary["histogram_gate"]["gate"] == "PASS", "histogram gate not passed"

# rebuild run membership (same grouping rule as build_maps_fix2)
runs = []
i = 0
while i < len(plan):
    s = plan[i]
    if s["kind"] in ("W", "C"):
        j = i
        mem = []
        while (j < len(plan) and plan[j]["shot"] == s["shot"]
               and plan[j]["kind"] in ("W", "C")
               and plan[j]["take"] == s["take"]):
            mem.append(j)
            j += 1
        if any(plan[m]["kind"] == "W" for m in mem):
            runs.append(mem)
            i = j
            continue
    i += 1
run_of = {}
for ri, mem in enumerate(runs):
    for m in mem:
        run_of[m] = ri


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_cmd(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:])
        sys.exit(f"{what} failed")
    return r


def probe_frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-count_frames", "-show_entries", "stream=nb_read_frames",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return int(r.stdout.strip())


def probe_dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def count_pngs(d):
    return len([f for f in os.listdir(d) if f.endswith(".png")]) if os.path.isdir(d) else 0


LEDGER = os.path.join(SEG2, "segments_fix2.json")
ledger = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}


def copy_seg(idx):
    s = plan[idx]
    src = os.path.join(SEG1, f"seg_{idx:03d}_s{s['scene']:02d}.mp4")
    out = os.path.join(SEG2, f"out_{idx:03d}.mp4")
    n = s["frames"][1] - s["frames"][0]
    if ledger.get(f"copy{idx}") == out and os.path.exists(out) \
            and probe_frames(out) == n:
        return out
    shutil.copyfile(src, out)
    got = probe_frames(out)
    assert got == n, f"copy seg {idx}: {got} frames != {n}"
    ledger[f"copy{idx}"] = out
    json.dump(ledger, open(LEDGER, "w"), indent=1)
    print(f"[{idx}] copied fix1 segment ({n}f)", flush=True)
    return out


def render_span(key, map_path, take, song_words, take_words, target_frames):
    out = os.path.join(SEG2, f"out_{key}.mp4")
    if ledger.get(f"render{key}") == out and os.path.exists(out) \
            and probe_frames(out) == target_frames:
        print(f"[{key}] cached render ({target_frames}f)", flush=True)
        return out
    stem = take[:-4] if take.endswith(".mp4") else take
    fdir = os.path.join(SEG1, f"frames_{stem}")
    assert count_pngs(fdir) == 240, f"{take}: frames dir has {count_pngs(fdir)}"
    wdir = os.path.join(SEG2, f"warp_{key}")
    os.makedirs(wdir, exist_ok=True)
    sw_p = os.path.join(wdir, "song_words.json")
    tw_p = os.path.join(wdir, "take_words.json")
    json.dump(song_words, open(sw_p, "w"))
    json.dump(take_words, open(tw_p, "w"))
    m = json.load(open(map_path))
    n_warp = int(round((m["song_span"][1] - m["song_span"][0]) * 24))
    assert abs(n_warp - target_frames) <= 8, \
        f"{key}: warp frames {n_warp} vs target {target_frames}"
    if count_pngs(wdir) != n_warp:
        run_cmd(["python3", RENDER, "--src-frames", fdir, "--map", map_path,
                 "--song-words", sw_p, "--take-words", tw_p,
                 "--out-dir", wdir,
                 "--log-out", os.path.join(wdir, "warp_render_log.json")],
                f"capped render {key}")
        assert count_pngs(wdir) == n_warp, \
            f"{key}: rendered {count_pngs(wdir)} frames, expected {n_warp}"
    run_cmd(["ffmpeg", "-nostdin", "-v", "error", "-y",
             "-framerate", "24", "-i", os.path.join(wdir, "frame_%03d.png"),
             "-vf", "format=yuv420p,tpad=stop_mode=clone:stop_duration=3",
             "-frames:v", str(target_frames), "-an",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", out],
            f"span encode {key}")
    got = probe_frames(out)
    assert got == target_frames, f"{key}: {got} frames != {target_frames}"
    ledger[f"render{key}"] = out
    json.dump(ledger, open(LEDGER, "w"), indent=1)
    print(f"[{key}] rendered capped span ({target_frames}f)", flush=True)
    return out


built = []
i = 0
while i < len(plan):
    if i not in run_of:
        built.append(copy_seg(i))
        i += 1
        continue
    ri = run_of[i]
    mem = runs[ri]
    choice = choices[ri]["choice"]
    if choice == "merged":
        pairs = []
        for m in mem:
            s = plan[m]
            if s["kind"] == "W":
                pairs.extend(zip(s["take_words"], s["song_words"]))
        pairs.sort(key=lambda p: p[1]["start"])
        target = sum(plan[m]["frames"][1] - plan[m]["frames"][0] for m in mem)
        built.append(render_span(
            f"{mem[0]:03d}", os.path.join(MAPS, f"run{ri:03d}_capped.json"),
            plan[mem[0]]["take"],
            [p[1] for p in pairs], [p[0] for p in pairs], target))
    else:  # split: W members rendered, C members copied
        for m in mem:
            s = plan[m]
            if s["kind"] == "W":
                target = s["frames"][1] - s["frames"][0]
                built.append(render_span(
                    f"{m:03d}", os.path.join(MAPS, f"seg{m:03d}_capped.json"),
                    s["take"], s["song_words"], s["take_words"], target))
            else:
                built.append(copy_seg(m))
    i = mem[-1] + 1

total = sum(probe_frames(b) for b in built)
print(f"segments: {len(built)}  total frames: {total} (target 4138)")
assert total == 4138, f"total {total} != 4138"
lst = os.path.join(SEG2, "concat.txt")
with open(lst, "w") as f:
    for b in built:
        f.write(f"file '{b}'\n")
joined = os.path.join(FIX2, "joined_fix2.mp4")
run_cmd(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat",
         "-safe", "0", "-i", lst, "-c", "copy", joined], "concat")
jf, jd = probe_frames(joined), probe_dur(joined)
print(f"joined_fix2.mp4: {jf} frames, {jd:.3f}s, md5 {md5(joined)}")
assert jf == 4138, f"joined frames {jf} != 4138"
assert abs(jd - 4138 / 24) < 0.1, f"joined duration {jd} != {4138/24:.3f}"
print("JOINED ASSERT PASS: 4138 frames AND duration OK — safe to encode master")
json.dump({"joined": joined, "md5": md5(joined), "frames": jf,
           "duration_s": round(jd, 3), "segments": len(built)},
          open(os.path.join(FIX2, "joined_fix2.json"), "w"), indent=1)
