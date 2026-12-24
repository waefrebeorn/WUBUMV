#!/usr/bin/env python3
"""Singing-section gate: refuse to retime/deliver non-singing takes.

Born from user verdict 2026-12-24: retimed MV-32/MV-14 clips were
intros, nobody singing, random talking, not lip-synced. Root causes:
s01 takes measured vs master 0, envelope correlation cannot tell
singing from intro/talking, no frame QC before delivery.

Gate rules (all must pass before a retimed clip is delivered):
1. Scene kind is lips/SINGING in the project SCENE_PLAN/CUTLIST,
   with a known song span. Scene 1 gates when marked singing
   (hook scene); intro/cover/motion/insert kinds = refuse.
   Never guess placement with --find-start for delivery; envelope
   find-start aliases by beats and lands on intros.
2. Take audio vocal presence: >=70% of 50ms frames above -26dB rel
   p95, measured over the best window of the SLOT SPAN length
   (--span, from the plan), not the whole take. Whole-take scoring
   measured take length, not singing: shipped lips takes sing the
   ~5s line then go dead/action for the rest of a 10s take, and
   scored 0.43-0.68 (MV-17 S08, MV-19 S10, MV-20 S10, MV-18 S15,
   2026-12-24 batch). Without --span the whole take is scored.
3. Mouth motion: mean lower-center frame diff at 8fps >= 3.0
   (measured singing takes 5.5-15.8; still/talking heads lower).
   Motion alone is not openness; contact sheet eyeball still req.
4. Anchors strictly increasing both sides, trimmed to slot span;
   anchors.csv is take_s,song_s (syl_warp) — take_sync
   --anchors-out is take_s,song_rel_s, offset by slot start.
   Swapping columns silently freezes frames (mapped unique=1):
   render QC must assert unique mapped frames > 50% of output.
5. Contact sheet of the FINAL render viewed before delivery:
   character facing camera, mouth open/varying, singing section.

Usage: singing_gate.py PLAN.md  -> lists lips/SINGING slots
       singing_gate.py --take take.mp4 [--span 5.64] -> vocal/mouth
"""
import re, subprocess, sys, os, tempfile, wave
import numpy as np

def slots(plan_path):
    out = []
    for line in open(plan_path):
        if not re.search(r"\b(lips|SINGING|SINGER)\b", line):  # MV-30/31 kind=SINGER
            continue
        m = re.search(r"(\d+\.\d+)\s*[–-]\s*(\d+\.\d+)", line)
        sc = re.search(r"\bS(\d+)\b", line)
        if m and sc and int(sc.group(1)) >= 1:  # S01 gates if singing-kind
            a, b = float(m.group(1)), float(m.group(2))
            if b > a:  # reversed/empty span is a plan typo, not a slot
                out.append((f"S{int(sc.group(1)):02d}", a, b))
    return sorted(set(out))

def vocal_fracs(e, span_s=None):
    """(whole-take, best span-length window) vocal fractions from a
    50ms RMS envelope. Window = slot span: a 10s take singing a 5s
    line is a singing take; its dead tail is not evidence against."""
    if len(e) == 0:
        return 0.0, 0.0
    loud = (e > 0.05 * (np.percentile(e, 95) + 1e-9)).astype(float)
    whole = float(loud.mean())
    if not span_s or span_s <= 0:
        return whole, whole
    w = min(len(loud), max(1, round(span_s / 0.05)))
    if w >= len(loud):
        return whole, whole
    c = np.concatenate([[0.0], np.cumsum(loud)])
    return whole, float(((c[w:] - c[:-w]) / w).max())

def scores(take, span_s=None):
    if not os.path.isfile(take):
        print(f"{take}: REFUSE (no such file)")
        return False
    # scratch in a temp dir: frames/wav beside the take went stale
    # (a shorter retake inherited the previous take's frames)
    with tempfile.TemporaryDirectory(prefix="singing-gate-") as td:
        wav = os.path.join(td, "gate.wav")
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", take, "-vn",
                            "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", wav],
                           capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if r.returncode != 0 or not os.path.exists(wav):
            print(f"{take}: REFUSE (no readable audio)")
            return False
        with wave.open(wav) as f:
            sr = f.getframerate()
            x = np.frombuffer(f.readframes(f.getnframes()),
                              dtype=np.int16).astype(float) / 32768
        hop = max(1, int(sr * 0.05)); m = len(x) // hop
        if m == 0:
            print(f"{take}: vocal_frac=0.00 mouth_motion=0.00 REFUSE (empty audio)")
            return False
        e = np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1))
        vocal_whole, vocal = vocal_fracs(e, span_s)
        d = os.path.join(td, "frames"); os.makedirs(d)
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", take, "-vf",
                            "fps=8,scale=320:180,format=gray", d + "/%04d.png"],
                           capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if r.returncode != 0:
            print(f"{take}: REFUSE (no readable video)")
            return False
        from PIL import Image
        imgs = []
        for fn in sorted(os.listdir(d)):
            with Image.open(os.path.join(d, fn)) as im:
                a = np.asarray(im, dtype=float)
            h, w = a.shape
            imgs.append(a[int(h * .45):int(h * .95), int(w * .25):int(w * .75)])
        diffs = []
        for i in range(len(imgs) - 1):
            hh = min(imgs[i].shape[0], imgs[i+1].shape[0])
            ww = min(imgs[i].shape[1], imgs[i+1].shape[1])
            diffs.append(np.abs(imgs[i+1][:hh, :ww] - imgs[i][:hh, :ww]).mean())
        mouth = float(np.mean(diffs)) if len(imgs) > 3 else 0.0
    ok = vocal >= 0.70 and mouth >= 3.0
    print(f"{take}: vocal_frac={vocal:.2f} (whole {vocal_whole:.2f}"
          f"{f', span {span_s:.2f}s window' if span_s else ''}) "
          f"mouth_motion={mouth:.2f} {'PASS' if ok else 'REFUSE'}")
    return ok

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--take":
        span = None
        if len(sys.argv) == 5 and sys.argv[3] == "--span":
            try:
                span = float(sys.argv[4])
            except ValueError:
                span = None
            if not span or span <= 0:
                print("bad --span (want positive seconds)", file=sys.stderr)
                sys.exit(2)
        elif len(sys.argv) != 3:
            print("usage: singing_gate.py --take take.mp4 [--span SECONDS]",
                  file=sys.stderr)
            sys.exit(2)
        sys.exit(0 if scores(sys.argv[2], span) else 4)
    if len(sys.argv) != 2 or sys.argv[1].startswith("--"):
        print("usage: singing_gate.py PLAN.md | --take take.mp4 [--span S]",
              file=sys.stderr)
        sys.exit(2)
    if not os.path.isfile(sys.argv[1]):
        print(f"no such plan: {sys.argv[1]}", file=sys.stderr)
        sys.exit(2)
    for s in slots(sys.argv[1]):
        print(s)
