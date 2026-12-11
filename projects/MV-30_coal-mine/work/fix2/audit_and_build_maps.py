#!/usr/bin/env python3
"""MV-30 FIX2 — step 1-3: ratio audit of fix1 warp maps, capped-map
rebuild (QP: derivative fidelity + anchor penalties, box [0.5,2.0],
exact span integral), per-word sync drift old vs new.

Reads anchors via the standing renderer's own build_map (imported
from the prototype file) and cross-checks them against the stored
warp_map.json of the fix1 build. Writes per-warp capped map tables
to work/fix2/maps/segNNN_capped.json and a summary JSON.
"""
import importlib.util, json, math, os, sys
import numpy as np
from scipy.interpolate import PchipInterpolator

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
SWING = os.path.join(P, "work/swing")
FIX2 = os.path.join(P, "work/fix2")
MAPS = os.path.join(FIX2, "maps")
FPS = 24.0
CAP_LO, CAP_HI = 0.50, 2.00
GRID = 96.0  # steps per second

spec = importlib.util.spec_from_file_location(
    "render_warp", os.path.expanduser(
        "~/workspace/research_notes/lipsync-fix-20261122/prototype_warp/render_warp.py"))
rw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)

plan = json.load(open(os.path.join(SWING, "plan_v3_fix1.json")))["plan"]
HERO_WORDS = ("booty", "wooty", "woody", "bootyhole")


def exit_ranges(t, mask):
    """contiguous [a,b] ranges (in t units) where mask is True."""
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = t[i]
        if not m and start is not None:
            out.append([round(float(start), 2), round(float(t[i - 1]), 2)])
            start = None
    if start is not None:
        out.append([round(float(start), 2), round(float(t[-1]), 2)])
    return out


def project_box_sum(v, dt, total):
    """project v onto {CAP_LO<=c<=CAP_HI, sum(c)*dt = total} (bisection on mu)."""
    target = total / dt
    lo, hi = -100.0, 100.0
    for _ in range(200):
        mu = 0.5 * (lo + hi)
        s = float(np.clip(v - mu, CAP_LO, CAP_HI).sum())
        if s > target:
            lo = mu
        else:
            hi = mu
        if hi - lo < 1e-12:
            break
    return np.clip(v - 0.5 * (lo + hi), CAP_LO, CAP_HI)


def solve_capped(d, dt, total, G, targets, w, iters=4000):
    """min ||c-d||^2 + sum_a w_a (G_a.c - targets_a)^2  s.t. box + sum.
    FISTA with projection every iterate (stable projected variant)."""
    N = len(d)
    if G is not None and len(targets):
        L = 2.0 + 2.0 * float(np.sum(w * np.sum(G * G, axis=1)))
    else:
        L = 2.0
    c = project_box_sum(d.copy(), dt, total)
    y = c.copy()
    tf = 1.0
    for it in range(iters):
        g = 2.0 * (y - d)
        if G is not None and len(targets):
            r = G @ y - targets
            g = g + 2.0 * (G.T @ (w * r))
        c_new = project_box_sum(y - g / L, dt, total)
        t_new = 0.5 * (1.0 + math.sqrt(1.0 + 4.0 * tf * tf))
        y = project_box_sum(c_new + ((tf - 1.0) / t_new) * (c_new - c), dt, total)
        delta = float(np.max(np.abs(c_new - c)))
        c, tf = c_new, t_new
        if delta < 1e-11:
            break
    return c


def build_capped(M, anchors, t0, t1, s0, s1, hero):
    """Returns (t_grid, y_grid, info) for the capped map."""
    N = int(math.ceil((t1 - t0) * GRID))
    dt = (t1 - t0) / N
    mids = t0 + (np.arange(N) + 0.5) * dt
    d = np.asarray(M.derivative()(mids), dtype=float)
    interior = [a for a in anchors
                if t0 + 1e-9 < a["take_time"] < t1 - 1e-9]
    # anchor linear functionals over the interval grid
    if interior:
        G = np.zeros((len(interior), N))
        for ai, a in enumerate(interior):
            ta = a["take_time"] - t0
            full = int(math.floor(ta / dt))
            G[ai, :min(full, N)] = dt
            if full < N:
                G[ai, full] = ta - full * dt
        targets = np.array([a["song_time"] - s0 for a in interior])
    else:
        G, targets = None, np.zeros(0)
    base_w = 1500.0 if hero else 300.0
    rounds = []
    c = None
    for rnd in range(4):
        w = np.full(len(interior), base_w * (4.0 ** rnd)) if interior else np.zeros(0)
        c = solve_capped(d, dt, s1 - s0, G, targets, w)
        # anchor drifts under this solution
        drifts = []
        if interior:
            imgs = G @ c
            drifts = [float((imgs[i] - targets[i]) * 1000.0)
                      for i in range(len(interior))]
        worst = max((abs(x) for x in drifts), default=0.0)
        rounds.append({"round": rnd, "weight": float(base_w * (4.0 ** rnd)),
                       "worst_anchor_drift_ms": round(worst, 1)})
        thresh = 120.0 if hero else 250.0
        if worst <= thresh or rnd == 3:
            break
    t_grid = t0 + np.arange(N + 1) * dt
    y_grid = np.concatenate([[s0], s0 + np.cumsum(c * dt)])
    y_grid[-1] = s1  # exact by constraint; pin against fp dust
    info = {"N": N, "dt": dt, "rounds": rounds,
            "sum_err_s": float(abs(np.sum(c * dt) - (s1 - s0)))}
    return t_grid, y_grid, c, info


def map_eval(t_grid, y_grid, tq):
    return float(np.interp(tq, t_grid, y_grid))


summary = {"warps": []}
for idx, e in enumerate(plan):
    if e["kind"] != "WARP":
        continue
    sc = e["scene"]
    t0, t1 = [float(x) for x in e["take_span"]]
    s0, s1 = [float(x) for x in e["song_span"]]
    sw, tw = e["song_words"], e["take_words"]
    anchors = rw.build_map(sw, tw, (t0, t1), (s0, s1))
    # cross-check against the stored fix1 warp_map.json
    stored = json.load(open(os.path.join(SWING, "warp", f"seg{idx:03d}", "warp_map.json")))
    sa = [(a["take_time"], a["song_time"]) for a in stored["anchors"]]
    ba = [(a["take_time"], a["song_time"]) for a in anchors]
    assert sa == ba, f"seg{idx:03d}: rebuilt anchors != stored anchors"
    ax = np.array([a["take_time"] for a in anchors])
    ay = np.array([a["song_time"] for a in anchors])
    M = PchipInterpolator(ax, ay)
    dM = M.derivative()
    dense_t = np.linspace(t0, t1, 4001)
    dense_v = np.asarray(dM(dense_t), dtype=float)
    vmin, vmax = float(dense_v.min()), float(dense_v.max())
    below = dense_v < CAP_LO - 1e-9
    above = dense_v > CAP_HI + 1e-9
    hero = any(any(h in (w["word"].strip().lower()) for h in HERO_WORDS)
               for w in sw)
    # capped rebuild
    t_grid, y_grid, c, info = build_capped(M, anchors, t0, t1, s0, s1, hero)
    # verify cap on a 10x finer sample of the piecewise-linear capped map
    fine_t = np.linspace(t0, t1, 20001)
    fine_y = np.interp(fine_t, t_grid, y_grid)
    fine_d = np.diff(fine_y) / np.diff(fine_t)
    cmin, cmax = float(fine_d.min()), float(fine_d.max())
    assert cmin >= CAP_LO - 1e-6 and cmax <= CAP_HI + 1e-6, \
        f"seg{idx:03d}: capped derivative out of box [{cmin},{cmax}]"
    # per-word drift: old PCHIP image vs capped image of each take onset
    word_drifts = []
    for sww, tww in zip(sw, tw):
        old_img = float(M(tww["start"]))
        new_img = map_eval(t_grid, y_grid, tww["start"])
        word_drifts.append({"word": sww["word"].strip(),
                            "drift_ms": round((new_img - old_img) * 1000.0, 1)})
    worst_word = max(word_drifts, key=lambda r: abs(r["drift_ms"])) if word_drifts else None
    rec = {
        "seg": idx, "scene": sc, "take": e["take"],
        "take_span": [t0, t1], "song_span": [s0, s1], "frames": e["frames"],
        "hero_chorus": hero,
        "audit": {
            "ratio_min": round(vmin, 4), "ratio_max": round(vmax, 4),
            "perceived_fast_max": (round(1.0 / vmin, 2) if vmin > 1e-6 else None),
            "perceived_slow_min": round(1.0 / vmax, 3),
            "below_cap_take_ranges": exit_ranges(dense_t, below),
            "above_cap_take_ranges": exit_ranges(dense_t, above),
            "below_cap_song_ranges": exit_ranges(np.asarray(M(dense_t)), below),
            "above_cap_song_ranges": exit_ranges(np.asarray(M(dense_t)), above),
        },
        "capped": {"ratio_min": round(cmin, 4), "ratio_max": round(cmax, 4),
                   **info},
        "worst_word_drift": worst_word,
        "word_drifts": word_drifts,
    }
    summary["warps"].append(rec)
    json.dump({"seg": idx, "scene": sc, "take_span": [t0, t1],
               "song_span": [s0, s1], "anchors": anchors,
               "t_grid": [round(float(x), 6) for x in t_grid],
               "y_grid": [round(float(x), 6) for x in y_grid]},
              open(os.path.join(MAPS, f"seg{idx:03d}_capped.json"), "w"))
    print(f"seg{idx:03d} S{sc:02d} {e['take']}: old M' [{vmin:.3f},{vmax:.3f}] "
          f"-> capped [{cmin:.3f},{cmax:.3f}] worst drift "
          f"{worst_word['drift_ms'] if worst_word else 0} ms "
          f"({worst_word['word'] if worst_word else '-'}) rounds={len(info['rounds'])}")

json.dump(summary, open(os.path.join(FIX2, "map_summary.json"), "w"), indent=1)
print("MAPS_DONE", len(summary["warps"]))
