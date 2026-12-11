#!/usr/bin/env python3
"""MV-32 FIX2 warp QC — the pre-encode STRUCTURAL GATE (msg 979:
no disclose-and-ship on warp ratios) + per-word residual table +
context-rhythm (beat grid) table.

Measures, per warp span, on the FINAL capped maps:
  A) map derivative M' on a 20001-point sample (build gate —
     repeated here from map_summary for the record);
  B) viewer-facing per-output-frame speed: the continuous inverse
     map at output-frame boundaries (same math as fix1's
     warp_qc.py, so fix1/fix2 numbers are comparable): frame
     speed = dTake * 24 at each output frame; cap [0.50, 2.00]
     applies to it identically (inversion-symmetric);
  C) realized per-frame local_ratio from the render logs.
GATE: every value of A, B and C inside [0.50, 2.00] — asserted.
Any breach stops the encode.

Residuals: per sung word, placed onset = M(take onset) from the
final map; residual = placed - song onset (ms). Every |residual|
> 120ms is named. Unreachable words (take onset outside the used
window — carried by a neighbour's performance) are named too.

Context rhythm: beat grid from analysis/tempo_energy_raw.json
(77.0 BPM, period 0.7792s, phase 0.65s). For each word: its song
onset's beat-cell index and offset-in-cell vs the placed onset's —
a word whose placed onset falls in a DIFFERENT beat cell than its
song onset is flagged as a rhythm-cell miss."""
import json, os
import numpy as np

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
FIX2 = os.path.join(P, "work/fix2")
MAPS = os.path.join(FIX2, "maps")
SEG2 = os.path.join(FIX2, "segments")
CAP_LO, CAP_HI = 0.50, 2.00
tempo = json.load(open(os.path.join(P, "analysis", "tempo_energy_raw.json")))
PERIOD = float(tempo["period"])
PHASE = float(tempo["phase"])

summary = json.load(open(os.path.join(FIX2, "map_summary.json")))
plan = json.load(open(os.path.join(FIX, "plan_fix1.json")))["segments"]
qc1 = json.load(open(os.path.join(FIX, "warp_qc.json")))
fix1_rows = {r["segment"]: r for r in qc1["segments"]}

spans = []
for sp in summary["spans"]:
    if "run" in sp:
        map_path = os.path.join(MAPS, f"run{sp['run']:03d}_capped.json")
        key = f"{sp['members'][0]:03d}"
        members = sp["members"]
    else:
        m = sp["members"][0]
        map_path = os.path.join(MAPS, f"seg{m:03d}_capped.json")
        key = f"{m:03d}"
        members = [m]
    md = json.load(open(map_path))
    tg = np.array(md["t_grid"])
    yg = np.array(md["y_grid"])
    s0, s1 = md["song_span"]
    # A) derivative fine sample
    ft = np.linspace(tg[0], tg[-1], 20001)
    fd = np.diff(np.interp(ft, tg, yg)) / np.diff(ft)
    # B) per-output-frame speed via continuous inverse
    n_out = int(round((s1 - s0) * 24))
    bounds = s0 + np.arange(n_out + 1) / 24.0
    bounds[-1] = s1
    take_at = np.interp(bounds, yg, tg)
    # average inverse speed over each frame's ACTUAL song interval
    # (the final interval is partial when the span is not frame-
    # aligned; multiplying by 24 flat, as fix1's QC did on its
    # frame-aligned spans, would fabricate a breach there)
    frame_speed = np.diff(take_at) / np.diff(bounds)
    # C) render-log realized ratios
    log = json.load(open(os.path.join(SEG2, f"warp_{key}", "warp_render_log.json")))
    realized = [f["local_ratio"] for f in log["frames"]]
    spans.append({
        "label": sp["label"], "shot": sp.get("shot"), "members": members,
        "method": sp["method"],
        "deriv_min": round(float(fd.min()), 4), "deriv_max": round(float(fd.max()), 4),
        "frame_speed_min": round(float(frame_speed.min()), 4),
        "frame_speed_max": round(float(frame_speed.max()), 4),
        "realized_min": round(min(realized), 4), "realized_max": round(max(realized), 4),
        "words": sp["word_residuals"],
    })

all_a = [(s["deriv_min"], s["deriv_max"]) for s in spans]
all_b = [(s["frame_speed_min"], s["frame_speed_max"]) for s in spans]
all_c = [(s["realized_min"], s["realized_max"]) for s in spans]
gate = {
    "cap": [CAP_LO, CAP_HI],
    "deriv_global": [min(a for a, _ in all_a), max(b for _, b in all_a)],
    "frame_speed_global": [min(a for a, _ in all_b), max(b for _, b in all_b)],
    "realized_global": [min(a for a, _ in all_c), max(b for _, b in all_c)],
}
for name, (lo, hi) in [("deriv", gate["deriv_global"]),
                       ("frame_speed", gate["frame_speed_global"]),
                       ("realized", gate["realized_global"])]:
    assert lo >= CAP_LO - 1e-9 and hi <= CAP_HI + 1e-9, \
        f"GATE FAIL: {name} [{lo}, {hi}] outside cap"
gate["verdict"] = "PASS — every local ratio inside [0.50, 2.00] on all three measures"

# histogram over the viewer-facing frame-speed measure (B), all spans
hist_src = []
for sp in summary["spans"]:
    if "run" in sp:
        md = json.load(open(os.path.join(MAPS, f"run{sp['run']:03d}_capped.json")))
    else:
        m = sp["members"][0]
        md = json.load(open(os.path.join(MAPS, f"seg{m:03d}_capped.json")))
    tg = np.array(md["t_grid"])
    yg = np.array(md["y_grid"])
    s0, s1 = md["song_span"]
    n_out = int(round((s1 - s0) * 24))
    bounds = s0 + np.arange(n_out + 1) / 24.0
    bounds[-1] = s1
    take_at = np.interp(bounds, yg, tg)
    hist_src.append(np.diff(take_at) / np.diff(bounds))
hist_vals = np.concatenate(hist_src)
bins = np.arange(CAP_LO, CAP_HI + 0.0501, 0.05)
counts, _ = np.histogram(hist_vals, bins=bins)
histogram = {"measure": "per-output-frame speed (continuous inverse map), all warp spans",
             "frames": int(len(hist_vals)),
             "min": round(float(hist_vals.min()), 4),
             "max": round(float(hist_vals.max()), 4),
             "out_of_cap": int(np.sum((hist_vals < CAP_LO - 1e-9) |
                                      (hist_vals > CAP_HI + 1e-9))),
             "bins": {f"{bins[k]:.2f}-{bins[k+1]:.2f}": int(counts[k])
                      for k in range(len(counts))}}
assert histogram["out_of_cap"] == 0

# per-word residual + rhythm table
words = []
for sp in spans:
    for w in sp["words"]:
        if not w["reachable"]:
            words.append({**w, "span": sp["label"], "placed_start": None,
                          "beat_cell_song": None, "beat_cell_placed": None,
                          "rhythm_cell_miss": None})
            continue
        placed = w["song_start"] + w["residual_ms"] / 1000.0
        cell_s = int(np.floor((w["song_start"] - PHASE) / PERIOD))
        cell_p = int(np.floor((placed - PHASE) / PERIOD))
        words.append({**w, "span": sp["label"], "placed_start": round(placed, 3),
                      "beat_cell_song": cell_s, "beat_cell_placed": cell_p,
                      "rhythm_cell_miss": bool(cell_s != cell_p)})
over120 = [w for w in words if w["reachable"] and abs(w["residual_ms"]) > 120]
unreach = [w for w in words if not w["reachable"]]
cell_misses = [w for w in words if w.get("rhythm_cell_miss")]

out = {"gate": gate, "histogram_frame_speed": histogram, "spans": spans,
       "words_total": len(words),
       "words_over_120ms": over120, "words_unreachable": unreach,
       "rhythm_cell_misses": cell_misses,
       "fix1_comparison": {
           "warp_segments": qc1["summary"]["warp_segments"],
           "within_cap": qc1["summary"]["within_cap"],
           "worst_ratio": max(qc1["summary"]["worst_ratios"].values())}}
tmp = os.path.join(FIX2, "warp_qc_fix2.json.tmp")
with open(tmp, "w") as f:
    json.dump(out, f, indent=1)
json.load(open(tmp))
os.rename(tmp, os.path.join(FIX2, "warp_qc_fix2.json"))
print("GATE:", gate["verdict"])
print("frame-speed histogram:", histogram["min"], "->", histogram["max"],
      "frames:", histogram["frames"])
print(f"words: {len(words)} total, {len(over120)} over 120ms, "
      f"{len(unreach)} unreachable, {len(cell_misses)} rhythm-cell misses")
for w in over120:
    print(f"  >120ms: {w['span']} '{w['word']}' {w['residual_ms']:+.0f}ms "
          f"(song {w['song_start']:.2f} -> placed {w['placed_start']:.2f})")
for w in unreach:
    print(f"  unreachable: {w['span']} '{w['word']}' (song {w['song_start']:.2f}) — carried")
