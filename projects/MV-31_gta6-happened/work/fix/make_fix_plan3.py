#!/usr/bin/env python3
"""MV-31 FIX volley-3 plan surgery: swap in the landed full-
description takes (msg 949 route): S07 L9 warp from mv31_s07_fix2,
S13 full scene from mv31_s13_fix2, S24 full scene from
mv31_s24_fix2. Scene frame totals preserved; scene 24 grows
2 -> 3 segments (only scene 25 shifts index, +1). Every new warp's
anchor monotonicity is verified with the renderer's exact
build_map logic BEFORE the plan is written."""
import json, os, sys

P = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
SW = os.path.join(P, "work/swing")
plan = json.load(open(os.path.join(SW, "plan.json")))
SONG = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
FIX = json.load(open(os.path.join(P, "work/qc/fix1/asr_takes.json")))
STRESS = {"until", "morning", "orbit", "pull", "heart", "never",
          "always"}

def song_words(s0, s1):
    return [{"word": w["word"], "start": w["start"], "end": w["end"]}
            for w in SONG if w["start"] >= s0 - 0.05
            and w["start"] < s1 - 0.05]

def take_words(key, t0, t1):
    return [{"word": w["w"], "start": w["start"], "end": w["end"]}
            for w in FIX[key]["words"]
            if w["start"] >= t0 - 0.01 and w["start"] < t1]

def anchors_ok(tspan, sspan, tw, sw):
    t0, t1 = tspan; s0, s1 = sspan
    k = (s1 - s0) / (t1 - t0)
    anch = [(t0, s0)]
    for a, b in zip(sw, tw):
        pred = s0 + k * (b["start"] - t0)
        dev = abs(a["start"] - pred) * 24
        if a["word"].strip().lower() in STRESS or dev > 1.0:
            anch.append((b["start"], a["start"]))
    anch.append((t1, s1)); anch.sort()
    ded = []
    for a in anch:  # renderer dedupes coincident take times
        if ded and abs(a[0] - ded[-1][0]) < 1e-9:
            continue
        ded.append(a)
    return all(ded[j + 1][0] > ded[j][0]
               and ded[j + 1][1] > ded[j][1]
               for j in range(len(ded) - 1)), ded

def W(scene, take, key, tspan, sspan, frames, note):
    tw = take_words(key, tspan[0], tspan[1])
    sw = song_words(sspan[0], sspan[1])
    ok, anch = anchors_ok(tspan, sspan, tw, sw)
    if not ok:
        print(f"ANCHOR FAIL S{scene} {tspan}->{sspan}: {anch}")
        sys.exit(1)
    nw = int(round((sspan[1] - sspan[0]) * 24))
    n = frames[1] - frames[0]
    assert abs(nw - n) <= 1, f"S{scene}: warp {nw} vs frames {n}"
    return {"scene": scene, "take": take, "kind": "W",
            "take_start": tspan[0],
            "k": round((sspan[1] - sspan[0]) / (tspan[1] - tspan[0]), 4),
            "out": list(sspan), "take_span": list(tspan),
            "song_span": list(sspan), "take_words": tw,
            "song_words": sw, "note": note, "frames": list(frames)}

def C(scene, take, ts, k, out, frames, note):
    return {"scene": scene, "take": take, "kind": "C",
            "take_start": ts, "k": k, "out": list(out),
            "note": note, "frames": list(frames)}

def scene_frames(pl, sc):
    return sum(s["frames"][1] - s["frames"][0] for s in pl
               if s["scene"] == sc)

# ---- Scene 7: idx 13 (L9 cover) -> warp from s07_fix2 ----
assert scene_frames(plan, 7) == 272
plan[13] = W(7, "mv31_s07_fix2.mp4", "mv31_s07_fix2", (4.14, 6.7),
             (36.9, 39.9), (886, 958),
             "FIX3 (msg 949 full-description): L9 repeat SUNG in "
             "fix2 take (G1 partial — L8/L9/L10 now sung; L11 "
             "still rides covers 15-17)")
assert scene_frames(plan, 7) == 272

# ---- Scene 13: idx 36-40 -> fix2 take (5 segs, 269f) ----
assert scene_frames(plan, 13) == 269
plan[36] = W(13, "mv31_s13_fix2.mp4", "mv31_s13_fix2", (0.0, 1.75),
             (78.8, 81.6), (1891, 1958),
             "FIX3: L26 SUNG in fix2 take (G5)")
plan[37] = W(13, "mv31_s13_fix2.mp4", "mv31_s13_fix2", (2.0, 4.45),
             (81.6, 84.9), (1958, 2037),
             "FIX3: L27 SUNG in fix2 take (G5)")
plan[38] = W(13, "mv31_s13_fix2.mp4", "mv31_s13_fix2", (4.74, 6.3),
             (84.9, 86.2), (2037, 2068),
             "FIX3: L28 SUNG in fix2 take (G5)")
plan[39] = C(13, "mv31_s13_fix2.mp4", 6.3, 1.0, (86.2, 88.0),
             (2068, 2111),
             "FIX3: L29 repeat rides the fix2 take's continuing "
             "shoulder-slap span (line not sung in any take)")
plan[40] = C(13, "mv31_s13_fix2.mp4", 8.1, 1.05, (88.0, 90.0),
             (2111, 2160),
             "FIX3: scene tail from the fix2 take's slap-out")
assert scene_frames(plan, 13) == 269

# ---- Scene 24: idx 71-72 (stills) -> fix2 take, +1 segment ----
assert scene_frames(plan, 24) == 202
s24 = [
    W(24, "mv31_s24_fix2.mp4", "mv31_s24_fix2", (0.0, 2.6),
      (170.3, 172.2), (4087, 4133),
      "FIX3: L63 Blow your shit shmoove off SUNG in fix2 take "
      "at the shake-off peak (G7 LANDED)"),
    W(24, "mv31_s24_fix2.mp4", "mv31_s24_fix2", (4.4, 7.6),
      (172.2, 177.2), (4133, 4253),
      "FIX3: L64 She left me over GTA 6 SUNG in fix2 take (G7); "
      "GREY slow warp — the take delivers the quiet line in "
      "~3.2s against the song's 5.0s span (avg speed 0.64)"),
    W(24, "mv31_s24_fix2.mp4", "mv31_s24_fix2", (7.7, 9.5),
      (177.2, 178.7), (4253, 4289),
      "FIX3: L65 Nigga it's over SUNG in fix2 take (G7; ASR "
      "hears 'Nibble' — the line is performed)"),
]
plan = plan[:71] + s24 + plan[73:]
assert scene_frames(plan, 24) == 202
assert len(plan) == 77, len(plan)
total = sum(s["frames"][1] - s["frames"][0] for s in plan)
assert total == 4579, total
pp = os.path.join(SW, "plan.json")
tmp = pp + ".tmp"
json.dump(plan, open(tmp, "w"), indent=1)
json.load(open(tmp))
os.rename(tmp, pp)
print("plan v3 written: 77 segments, 4579 frames; scenes 7/13/24 swapped")
