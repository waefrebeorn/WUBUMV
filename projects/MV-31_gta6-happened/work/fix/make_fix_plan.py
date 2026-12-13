#!/usr/bin/env python3
"""MV-31 FIX: surgical plan.json edit — swap the S09/S15/S18 segment
groups to the landed fix takes (mv31_s09_fix1, mv31_s15_fix1,
mv31_s18_fix1). Segment COUNT and every scene's frame total are
preserved, so all untouched segments keep their indices and their
segments.json cache keys. Delivered plan backed up first."""
import json, os, shutil, sys

P = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
SW = os.path.join(P, "work/swing")
plan_p = os.path.join(SW, "plan.json")
shutil.copy(plan_p, os.path.join(P, "work/fix/plan_delivered.json"))
plan = json.load(open(plan_p))
assert len(plan) == 76, len(plan)

SONG = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
FIX = json.load(open(os.path.join(P, "work/qc/fix1/asr_takes.json")))

def song_words(s0, s1):
    return [{"word": w["word"], "start": w["start"], "end": w["end"]}
            for w in SONG if w["start"] >= s0 - 0.05 and w["start"] < s1 - 0.05]

def take_words(take_key, t0, t1):
    return [{"word": w["w"], "start": w["start"], "end": w["end"]}
            for w in FIX[take_key]["words"]
            if w["start"] >= t0 - 0.01 and w["start"] < t1]

def W(scene, take, take_key, tspan, sspan, frames, note):
    return {"scene": scene, "take": take, "kind": "W",
            "take_start": tspan[0],
            "k": round((sspan[1] - sspan[0]) / (tspan[1] - tspan[0]), 4),
            "out": list(sspan), "take_span": list(tspan),
            "song_span": list(sspan),
            "take_words": take_words(take_key, tspan[0], tspan[1]),
            "song_words": song_words(sspan[0], sspan[1]),
            "note": note, "frames": list(frames)}

def C(scene, take, take_start, k, out, frames, note):
    return {"scene": scene, "take": take, "kind": "C",
            "take_start": take_start, "k": k, "out": list(out),
            "note": note, "frames": list(frames)}

def scene_frames(i0, i1):
    return sum(plan[i]["frames"][1] - plan[i]["frames"][0]
               for i in range(i0, i1 + 1))

# ---- Scene 9 (idx 22-25, frames 1289-1440): keep idx22 lead-in ----
assert scene_frames(22, 25) == 151
plan[23] = W(9, "mv31_s09_fix1.mp4", "mv31_s09_fix1", (0.0, 1.30),
             (56.6, 57.0), (1358, 1368),
             "FIX1: fix take shouts L15 Unacceptable (G2)")
plan[24] = W(9, "mv31_s09_fix1.mp4", "mv31_s09_fix1", (2.8, 5.25),
             (57.0, 58.5), (1368, 1404),
             "FIX1: L16 Helmet on + L17 Get in that hole SUNG (G2)")
plan[25] = W(9, "mv31_s09_fix1.mp4", "mv31_s09_fix1", (6.0, 9.45),
             (58.5, 60.0), (1404, 1440),
             "FIX1: L18 + L19 Fries in the bag BOTH sung (G2)")
assert scene_frames(22, 25) == 151

# ---- Scene 15 (idx 43-46, frames 2333-2496): keep idx45 Boss warp ----
assert scene_frames(43, 46) == 163
plan[43] = W(15, "mv31_s15_fix1.mp4", "mv31_s15_fix1", (0.0, 2.15),
             (97.2, 98.8), (2333, 2371),
             "FIX1: L34 from fix take (ASR-verified performance)")
plan[43]["song_words"] = json.loads(json.dumps(
    [w for w in plan[43]["song_words"]]))  # windowed from SONG_WORDS
plan[44] = W(15, "mv31_s15_fix1.mp4", "mv31_s15_fix1", (2.3, 3.45),
             (98.8, 100.7), (2371, 2417),
             "FIX1: L35 from fix take")
plan[46] = W(15, "mv31_s15_fix1.mp4", "mv31_s15_fix1", (7.9, 9.65),
             (102.0, 104.0), (2448, 2496),
             "FIX1: L37 Get your bootyhole in the coal SUNG + ASR-"
             "verified in fix take (G4); take span opens on the "
             "held breath before 'bootyhole'")
assert scene_frames(43, 46) == 163

# ---- Scene 18 (idx 50-53, frames 2820-3115): was all cover/still ----
assert scene_frames(50, 53) == 295
plan[50] = W(18, "mv31_s18_fix1.mp4", "mv31_s18_fix1", (5.2, 8.6),
             (117.5, 120.0), (2820, 2880),
             "FIX1: L42 Get your bootyhole in the coal SUNG in fix "
             "take (G6); span tail rides the 119.7-120.0 breath gap")
plan[51] = W(18, "mv31_s18_fix1.mp4", "mv31_s18_fix1", (0.0, 3.25),
             (120.0, 123.3), (2880, 2959),
             "FIX1: L43 Blow your shit shmoove off SUNG in fix take (G6)")
plan[52] = C(18, "mv31_s18_fix1.mp4", 3.2, 1.6, (123.3, 126.5),
             (2959, 3036),
             "FIX1: L44 repeat rides the fix take's spin transition "
             "(GREY stretch k=1.6, within hard cap 1.70)")
plan[53] = C(18, "mv31_s18_fix1.mp4", 8.3, 1.94, (126.5, 129.8),
             (3036, 3115),
             "FIX1: L45+L46 ride the fix take's spin-out as slow "
             "motion (GREY stretch k=1.94, disclosed)")
assert scene_frames(50, 53) == 295

total = sum(s["frames"][1] - s["frames"][0] for s in plan)
assert total == 4579, total
tmp = plan_p + ".tmp"
json.dump(plan, open(tmp, "w"), indent=1)
json.load(open(tmp))
os.rename(tmp, plan_p)
print("plan.json updated: 76 segments, 4579 frames, scenes 9/15/18 swapped")
for i in (23, 24, 25, 43, 44, 46, 50, 51, 52, 53):
    s = plan[i]
    print(i, s["kind"], s["take"], s["frames"],
          f"take_words={len(s.get('take_words', []))}",
          f"song_words={len(s.get('song_words', []))}")
