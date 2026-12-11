#!/usr/bin/env python3
"""MV-29 FIX1 renderer: capped-map frame selection per segment
(render_capped.py, MV-30 fix2 lineage), segment encodes (CRF 14
veryfast intermediate, as shipped), concat, joined probe assert.
Exactly ONE assembly pass owns joined_fix1.mp4. Resumable via
work/fix/segments_fix1.json (atomic writes)."""
import json, os, subprocess, sys

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
MAPS = os.path.join(FIX, "maps")
SEGDIR = os.path.join(FIX, "segments")
FRAMES_ROOT = os.path.join(FIX, "take_frames")
OUTFRAMES = os.path.join(FIX, "seg_frames")
LEDGER = os.path.join(FIX, "segments_fix1.json")
FPS = 24


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", " ".join(cmd)[:300])
        print(r.stdout[-1500:])
        print(r.stderr[-2500:])
        sys.exit(1)
    return r.stdout


def probe_frames(path):
    out = run(["ffprobe", "-v", "error", "-count_frames", "-select_streams",
               "v:0", "-show_entries", "stream=nb_read_frames",
               "-of", "csv=p=0", path])
    return int(out.strip())


def save_ledger(led):
    tmp = LEDGER + ".tmp"
    with open(tmp, "w") as f:
        json.dump(led, f, indent=1)
    json.load(open(tmp))
    os.rename(tmp, LEDGER)


def main():
    plan = json.load(open(os.path.join(FIX, "segment_plan_fix1.json")))
    led = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    os.makedirs(SEGDIR, exist_ok=True)
    os.makedirs(FRAMES_ROOT, exist_ok=True)
    os.makedirs(OUTFRAMES, exist_ok=True)

    # 1. extract take frames once per unique take (1280x720, 24fps)
    takes = {}
    for s in plan:
        takes.setdefault((s["take_dir"], s["take"]), None)
    for (tdir, take) in takes:
        stem = take[:-4]
        fdir = os.path.join(FRAMES_ROOT, stem)
        n = len([f for f in os.listdir(fdir)]) if os.path.isdir(fdir) else 0
        if n != 240:
            src = os.path.join(FIX, "takes", take) if tdir == "fix" \
                else os.path.join(P, "takes", take)
            os.makedirs(fdir, exist_ok=True)
            run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vf",
                 "fps=24,scale=1280:720", os.path.join(fdir, "f_%04d.png")])
            n = len([f for f in os.listdir(fdir)])
            assert n == 240, f"{take}: {n} frames extracted"
        print(f"frames ready: {take} ({n})")

    # 2. per-segment render + encode
    qc = {}
    for s in plan:
        idx = s["idx"]
        key = f"seg{idx:03d}"
        seg_path = os.path.join(SEGDIR, f"{key}.mp4")
        target = s["frames"][1] - s["frames"][0]
        if key in led and os.path.exists(seg_path) \
                and probe_frames(seg_path) == target:
            print(f"{key}: cached ({target}f)")
            continue
        stem = s["take"][:-4]
        fdir = os.path.join(FRAMES_ROOT, stem)
        odir = os.path.join(OUTFRAMES, key)
        rec = json.load(open(os.path.join(MAPS, f"{key}_rec.json")))
        swp = os.path.join(MAPS, f"{key}_songwords.json")
        twp = os.path.join(MAPS, f"{key}_takewords.json")
        swl = [{"word": w["word"], "start": w["song_start"]}
               for w in rec.get("word_residuals", [])]
        twl = [{"word": w["word"], "start": w["take_start"]}
               for w in rec.get("word_residuals", [])]
        json.dump(swl, open(swp, "w"))
        json.dump(twl, open(twp, "w"))
        out = run(["python3", os.path.join(FIX, "render_capped.py"),
                   "--src-frames", fdir,
                   "--map", os.path.join(MAPS, s["map"]),
                   "--song-words", swp, "--take-words", twp,
                   "--out-dir", odir,
                   "--log-out", os.path.join(MAPS, f"{key}_render.json")])
        print(f"{key}: {out.strip()}")
        rlog = json.load(open(os.path.join(MAPS, f"{key}_render.json")))
        qc[key] = {"ratio_min": rlog["per_frame_ratio_min"],
                   "ratio_max": rlog["per_frame_ratio_max"],
                   "word_errors": rlog["per_word_realized_onset_error"]}
        assert FPS // 1 == 24
        run(["ffmpeg", "-y", "-v", "error", "-framerate", "24",
             "-i", os.path.join(odir, "frame_%03d.png"),
             "-vf", "format=yuv420p,tpad=stop_mode=clone:stop_duration=2",
             "-frames:v", str(target), "-c:v", "libx264", "-preset",
             "veryfast", "-crf", "14", seg_path])
        got = probe_frames(seg_path)
        assert got == target, f"{key}: {got} frames != target {target}"
        led[key] = {"frames": got, "scene": s["scene"], "label": s["label"],
                    "kind": s["kind"], "take": s["take"],
                    "method": s["method"]}
        save_ledger(led)
        print(f"{key}: encoded {got}f")

    with open(os.path.join(FIX, "warp_qc_fix1.json.tmp"), "w") as f:
        json.dump(qc, f, indent=1)
    json.load(open(os.path.join(FIX, "warp_qc_fix1.json.tmp")))
    os.rename(os.path.join(FIX, "warp_qc_fix1.json.tmp"),
              os.path.join(FIX, "warp_qc_fix1.json"))
    rmin = min((v["ratio_min"] for v in qc.values()), default=1.0)
    rmax = max((v["ratio_max"] for v in qc.values()), default=1.0)
    print(f"per-frame ratio across rendered segments: [{rmin}, {rmax}]")

    # 3. concat + joined assert (single assembly pass)
    lst = os.path.join(FIX, "concat_fix1.txt")
    with open(lst, "w") as f:
        for s in plan:
            f.write(f"file '{os.path.join(SEGDIR, 'seg%03d.mp4' % s['idx'])}'\n")
    joined = os.path.join(FIX, "joined_fix1.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
         "-i", lst, "-c", "copy", joined])
    nf = probe_frames(joined)
    dur = float(run(["ffprobe", "-v", "error", "-show_entries",
                     "format=duration", "-of", "csv=p=0", joined]).strip())
    assert nf == 4445, f"joined frames {nf} != 4445"
    assert abs(dur - 185.208) < 0.05, f"joined duration {dur}"
    info = {"joined": joined, "frames": nf, "duration_s": round(dur, 3),
            "segments": len(plan),
            "per_frame_ratio_min": rmin, "per_frame_ratio_max": rmax}
    with open(os.path.join(FIX, "joined_fix1.json.tmp"), "w") as f:
        json.dump(info, f, indent=1)
    json.load(open(os.path.join(FIX, "joined_fix1.json.tmp")))
    os.rename(os.path.join(FIX, "joined_fix1.json.tmp"),
              os.path.join(FIX, "joined_fix1.json"))
    print("JOINED_OK", info)


if __name__ == "__main__":
    main()
