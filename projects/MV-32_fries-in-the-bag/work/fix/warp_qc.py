#!/usr/bin/env python3
"""MV-32 FIX1 warp QC (msg 966 cap + msg 968 ledger discipline).
For every WARP segment: rebuild the PCHIP from the anchors stored
in warp_map.json (take_time -> song_time), then measure
  - per-word residuals: M(take_word.start) - song_word.start, ms
    (words used as anchors sit at ~0 by construction; non-anchor
    words show the map's true residual)
  - local speed ratio PER OUTPUT FRAME: the inverse map at output
    frame boundaries (song s0 + k/24) gives the source time each
    rendered frame consumes; frame speed = dTake * 24. This is
    what the viewer sees (frame skip/dup rate) and avoids the
    measure-zero pointwise-derivative spikes PCHIP produces at
    span endpoints. Cap [0.50, 2.00] (msg 966).
Verdict per segment: "within-cap" or "capped-with-residual" with
the true worst frame ratio. Words with |residual| > 120ms are
named (msg 966). Output: work/fix/warp_qc.json."""
import json, os
import numpy as np
from scipy.interpolate import PchipInterpolator

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
SEG = os.path.join(FIX, "segments")
plan = json.load(open(os.path.join(FIX, "plan_fix1.json")))["segments"]

rows = []
for i, seg in enumerate(plan):
    if seg["kind"] != "W":
        continue
    wdir = os.path.join(SEG, f"warp_{i:03d}")
    wm = json.load(open(os.path.join(wdir, "warp_map.json")))
    ax = np.array([a["take_time"] for a in wm["anchors"]], float)
    ay = np.array([a["song_time"] for a in wm["anchors"]], float)
    M = PchipInterpolator(ax, ay)
    t0, t1 = wm["take_span"]; s0, s1 = wm["song_span"]
    # inverse map via dense sampling of the monotone curve
    dense_t = np.linspace(t0, t1, 4001)
    dense_s = M(dense_t)
    n_out = int(round((s1 - s0) * 24))
    bounds = s0 + np.arange(n_out + 1) / 24.0
    bounds[-1] = s1
    take_at = np.interp(bounds, dense_s, dense_t)
    frame_speed = np.diff(take_at) * 24.0
    sp_min, sp_max = float(frame_speed.min()), float(frame_speed.max())
    worst = max(sp_max, 1.0 / sp_min) if sp_min > 0 else float("inf")
    within = sp_min >= 0.50 and sp_max <= 2.00
    words = []
    for tw, sw in zip(seg["take_words"], seg["song_words"]):
        resid = (float(M(np.float64(tw["start"]))) - sw["start"]) * 1000
        words.append({"word": sw["word"], "residual_ms": round(resid)})
    over = [w for w in words if abs(w["residual_ms"]) > 120]
    rows.append({
        "segment": i, "scene": seg["scene"], "take": seg["take"],
        "song_span": seg["song_span"], "take_span": seg["take_span"],
        "frame_speed_min": round(sp_min, 3),
        "frame_speed_max": round(sp_max, 3),
        "worst_ratio": round(worst, 3),
        "verdict": "within-cap" if within else "capped-with-residual",
        "words": words,
        "words_over_120ms": over,
        "max_abs_residual_ms": max((abs(w["residual_ms"]) for w in words),
                                   default=0),
    })

summary = {
    "warp_segments": len(rows),
    "within_cap": sum(1 for r in rows if r["verdict"] == "within-cap"),
    "capped_with_residual": [r["segment"] for r in rows
                             if r["verdict"] == "capped-with-residual"],
    "worst_ratios": {str(r["segment"]): r["worst_ratio"] for r in rows
                     if r["verdict"] == "capped-with-residual"},
    "words_over_120ms_total": sum(len(r["words_over_120ms"]) for r in rows),
}
out = {"summary": summary, "segments": rows}
tmp = os.path.join(FIX, "warp_qc.json.tmp")
with open(tmp, "w") as f:
    json.dump(out, f, indent=1)
json.load(open(tmp))
os.rename(tmp, os.path.join(FIX, "warp_qc.json"))
print(json.dumps(summary, indent=1))
for r in rows:
    if r["verdict"] != "within-cap" or r["words_over_120ms"]:
        print(f"seg {r['segment']} S{r['scene']:02d} frame-speed "
              f"[{r['frame_speed_min']}, {r['frame_speed_max']}] worst "
              f"{r['worst_ratio']} {r['verdict']} over120: "
              f"{r['words_over_120ms']}")
