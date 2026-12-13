#!/usr/bin/env python3
"""MV-31 FIX2 warp-cap fixer (msg 966, render-stage).

Replicates render_warp.py's build_map + PCHIP derivative EXACTLY
(imports build_map from the renderer) and, for every W segment in
work/swing/plan.json whose simulated per-frame speeds fall outside
[0.50, 2.00], greedily drops anchor pairs (from the word lists the
builder passes to the renderer) until the map complies or only the
phrase edges remain (a 2-anchor PCHIP is linear at the endpoint k,
which is inside the cap for every segment except the already
disclosed S09 L17 residual). Dropped words' realized onset drift
under the final map is computed for the ledger. plan.json is
rewritten atomically; changed segments are reported so their
segment caches + warp dirs can be invalidated before rebuilding.
"""
import importlib.util, json, os, sys
import numpy as np
from scipy.interpolate import PchipInterpolator

P = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
RW = ("/home/hatch/workspace/research_notes/lipsync-fix-20261122"
      "/prototype_warp/render_warp.py")
spec = importlib.util.spec_from_file_location("render_warp", RW)
rw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)

CAP_LO, CAP_HI = 0.50, 2.00
EPS = 0.002

def simulate(song_words, take_words, tspan, sspan):
    anchors = rw.build_map(song_words, take_words, tuple(tspan),
                           tuple(sspan))
    ax = np.array([a["take_time"] for a in anchors])
    ay = np.array([a["song_time"] for a in anchors])
    M = PchipInterpolator(ax, ay)
    dM = M.derivative()
    dense_t = np.linspace(tspan[0], tspan[1], 2001)
    ds = dM(dense_t)
    return float(ds.min()), float(ds.max()), anchors, M

def violation(mn, mx):
    return max(0.0, CAP_LO - mn) + max(0.0, mx - CAP_HI)

plan_path = os.path.join(P, "work/swing/plan.json")
plan = json.load(open(plan_path))
changed = []
for idx, seg in enumerate(plan):
    if seg["kind"] != "W":
        continue
    sw = [dict(w) for w in seg["song_words"]]
    tw = [dict(w) for w in seg["take_words"]]
    orig_pairs = list(zip(seg["song_words"], seg["take_words"]))
    tspan, sspan = seg["take_span"], seg["song_span"]
    mn, mx, anchors, M = simulate(sw, tw, tspan, sspan)
    if violation(mn, mx) <= EPS:
        print(f"[{idx}] {seg['take']} span {sspan}: speeds "
              f"{mn:.3f}-{mx:.3f} OK")
        continue
    dropped = []
    guard = 0
    while violation(mn, mx) > EPS and guard < 40:
        guard += 1
        # anchor-selected pair indices (renderer zips by index)
        anch_words = {a["word"] for a in anchors if a.get("word")}
        cands = [i for i, (s, t) in enumerate(zip(sw, tw))
                 if s["word"].strip().lower() in anch_words]
        if not cands:
            break
        best = None
        for i in cands:
            sw2 = sw[:i] + sw[i + 1:]
            tw2 = tw[:i] + tw[i + 1:]
            mn2, mx2, _, M2 = simulate(sw2, tw2, tspan, sspan)
            v2 = violation(mn2, mx2)
            # secondary objective: worst single-word drift, then
            # total drift (a word 1s off is worse than three at 300ms)
            drifts = [abs(float(M2(t["start"])) - s["start"])
                      for s, t in orig_pairs]
            key = (round(v2, 6), round(max(drifts), 4),
                   round(sum(drifts), 4))
            if best is None or key < best[0]:
                best = (key, i, mn2, mx2)
        if best is None:
            break
        _, i, mn, mx = best
        dropped.append(sw[i]["word"])
        sw = sw[:i] + sw[i + 1:]
        tw = tw[:i] + tw[i + 1:]
        _, _, anchors, M = simulate(sw, tw, tspan, sspan)
    # realized drift for every original pair under the final map
    errs = []
    for s, t in orig_pairs:
        e = (float(M(t["start"])) - s["start"]) * 1000
        errs.append((s["word"], round(e)))
    worst = sorted(errs, key=lambda x: -abs(x[1]))[:3]
    seg["song_words"] = sw
    seg["take_words"] = tw
    seg["note"] += (f" [render-stage cap fix: dropped anchor pairs "
                    f"{dropped}; rendered speeds {mn:.3f}-{mx:.3f}; "
                    f"worst realized word drift (ms): {worst}]")
    changed.append(idx)
    print(f"[{idx}] {seg['take']} span {sspan}: FIXED dropped={dropped} "
          f"speeds now {mn:.3f}-{mx:.3f} worst_drift={worst}")

tmp = plan_path + ".tmp"
json.dump(plan, open(tmp, "w"), indent=1)
json.load(open(tmp))
os.rename(tmp, plan_path)
print("CHANGED SEGMENTS:", changed)
