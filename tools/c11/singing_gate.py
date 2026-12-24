#!/usr/bin/env python3
"""Singing-section gate: refuse to retime/deliver non-singing takes.

Born from user verdict 2026-12-24: retimed MV-32/MV-14 clips were
intros, nobody singing, random talking, not lip-synced. Root causes:
s01 takes measured vs master 0, envelope correlation cannot tell
singing from intro/talking, no frame QC before delivery.

Gate rules (all must pass before a retimed clip is delivered):
1. Scene kind is lips/SINGING in the project SCENE_PLAN/CUTLIST,
   with a known song span. s01/intro/cover/motion/insert = refuse.
   Never guess placement with --find-start for delivery; envelope
   find-start aliases by beats and lands on intros.
2. Take audio vocal presence: >=70% of 50ms frames above -26dB rel
   p95 (singing take), and master segment likewise.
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
       singing_gate.py --take take.mp4 -> vocal/mouth scores
"""
import re, subprocess, sys, os, wave
import numpy as np

def slots(plan_path):
    out = []
    for line in open(plan_path):
        if not re.search(r"\b(lips|SINGING)\b", line):
            continue
        m = re.search(r"(\d+\.\d+)\s*[–-]\s*(\d+\.\d+)", line)
        sc = re.search(r"\bS(\d+)\b", line)
        if m and sc and int(sc.group(1)) > 1:
            out.append((f"S{int(sc.group(1)):02d}", float(m.group(1)), float(m.group(2))))
    return out

def scores(take):
    wav = take + ".gate.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", take, "-vn", "-ac", "1",
                    "-ar", "16000", "-c:a", "pcm_s16le", wav], check=True)
    f = wave.open(wav); sr = f.getframerate()
    x = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(float) / 32768
    hop = int(sr * 0.05); m = len(x) // hop
    e = np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1))
    vocal = float((e > 0.05 * (np.percentile(e, 95) + 1e-9)).mean())
    d = take + ".gate-frames"; os.makedirs(d, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", take, "-vf",
                    "fps=8,scale=320:180,format=gray", d + "/%04d.png"], check=True)
    from PIL import Image
    imgs = []
    for fn in sorted(os.listdir(d)):
        a = np.asarray(Image.open(os.path.join(d, fn)), dtype=float)
        h, w = a.shape
        imgs.append(a[int(h * .45):int(h * .95), int(w * .25):int(w * .75)])
    mouth = float(np.mean([np.abs(imgs[i + 1] - imgs[i]).mean()
                           for i in range(len(imgs) - 1)])) if len(imgs) > 3 else 0.0
    ok = vocal >= 0.70 and mouth >= 3.0
    print(f"{take}: vocal_frac={vocal:.2f} mouth_motion={mouth:.2f} "
          f"{'PASS' if ok else 'REFUSE'}")
    return ok

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--take":
        sys.exit(0 if scores(sys.argv[2]) else 4)
    for s in slots(sys.argv[1]):
        print(s)
