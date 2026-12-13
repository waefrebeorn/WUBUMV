#!/usr/bin/env python3
"""MV-30 FIX2 — steps B+C (msg 968): chunk timing first, capped warp
for the residual.

Per WARP span:
1. Anchors from the standing renderer's build_map over the plan's
   ASR-verified pairs (step A audit: all CLEAN). Cross-checked
   against the stored fix1 warp_map.json.
2. CHUNK MAP: piecewise-linear map through the anchors. Chunk =
   anchor-to-anchor interval (head/tail = span edge to first/last
   anchor). Per-chunk ratio k = dsong/dtake ledgered.
3. CUT-POINT MOVES: the take-side cut points t0/t1 may move inside
   the take's handles (t0 down to 0 / up toward the first anchor;
   t1 up to the take end / down toward the last anchor; same-take
   contiguous spans clamp at their shared boundary). A move is
   applied only when the head/tail chunk ratio is outside
   [0.50, 2.00] and the move brings it closer to (or into) cap.
4. If every chunk ratio is inside the cap after cut moves, the
   chunk map IS the final map (method: chunk). Otherwise the
   capped-warp QP runs on the fine grid (96/s) with derivative
   fidelity to the chunk map + anchor penalties (base 300, hero
   1500, x4 re-solve rounds while worst anchor drift exceeds
   120ms hero / 250ms other) — method: capped warp, or both.
5. Per-word drift of the final map vs the fix1 PCHIP map ledgered.

Outputs: work/fix2/maps/segNNN_capped.json (dense table + meta),
work/fix2/map_summary.json.
"""
import importlib.util, json, math, os, subprocess
import numpy as np
from scipy.interpolate import PchipInterpolator

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
SWING = os.path.join(P, "work/swing")
FIX2 = os.path.join(P, "work/fix2")
MAPS = os.path.join(FIX2, "maps")
FPS = 24.0
CAP_LO, CAP_HI = 0.50, 2.00
GRID = 96.0
HERO_WORDS = ("booty", "wooty", "woody")
# per-seg override: carried-word penalty weight (default 25). seg022
# (S18) carries its hook word 'Smooth' +435ms in v2 while its anchors
# sit <=90ms — give its carried words real pull and re-solve.
EXTRA_WORD_WEIGHT = {22: 400.0}

spec = importlib.util.spec_from_file_location(
    "render_warp", os.path.expanduser(
        "~/workspace/research_notes/lipsync-fix-20261122/prototype_warp/render_warp.py"))
rw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)

plan = json.load(open(os.path.join(SWING, "plan_v3_fix1.json")))["plan"]


def take_seconds(stem):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0",
                        os.path.join(P, "takes", stem + ".mp4")],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def project_box_sum(v, dt, total):
    target = total / dt
    lo, hi = -100.0, 100.0
    for _ in range(60):
        mu = 0.5 * (lo + hi)
        if float(np.clip(v - mu, CAP_LO, CAP_HI).sum()) > target:
            lo = mu
        else:
            hi = mu
    return np.clip(v - 0.5 * (lo + hi), CAP_LO, CAP_HI)


def solve_capped(d, dt, total, G, targets, w, iters=2500):
    N = len(d)
    L = 2.0 + (2.0 * float(np.sum(w * np.sum(G * G, axis=1)))
               if G is not None and len(targets) else 0.0)
    c = project_box_sum(d.copy(), dt, total)
    y = c.copy()
    tf = 1.0
    for _ in range(iters):
        g = 2.0 * (y - d)
        if G is not None and len(targets):
            g = g + 2.0 * (G.T @ (w * (G @ y - targets)))
        c_new = project_box_sum(y - g / L, dt, total)
        t_new = 0.5 * (1.0 + math.sqrt(1.0 + 4.0 * tf * tf))
        y = c_new + ((tf - 1.0) / t_new) * (c_new - c)
        delta = float(np.max(np.abs(c_new - c)))
        c, tf = c_new, t_new
        if delta < 1e-10:
            break
    return project_box_sum(c, dt, total)


def chunk_ratios(pts):
    return [(pts[i + 1][1] - pts[i][1]) / (pts[i + 1][0] - pts[i][0])
            for i in range(len(pts) - 1)]


summary = {"warps": []}
for idx, e in enumerate(plan):
    if e["kind"] != "WARP":
        continue
    rec_path = os.path.join(MAPS, f"seg{idx:03d}_rec.json")
    map_path = os.path.join(MAPS, f"seg{idx:03d}_capped.json")
    if os.path.exists(rec_path) and os.path.exists(map_path):
        try:
            if "method" in json.load(open(map_path)):
                summary["warps"].append(json.load(open(rec_path)))
                print(f"seg{idx:03d} already built (resume skip)")
                continue
        except Exception:
            pass
    sc, stem = e["scene"], e["take"]
    t0, t1 = [float(x) for x in e["take_span"]]
    s0, s1 = [float(x) for x in e["song_span"]]
    sw, tw = e["song_words"], e["take_words"]
    anchors = rw.build_map(sw, tw, (t0, t1), (s0, s1))
    stored = json.load(open(os.path.join(SWING, "warp", f"seg{idx:03d}", "warp_map.json")))
    assert [(a["take_time"], a["song_time"]) for a in stored["anchors"]] == \
           [(a["take_time"], a["song_time"]) for a in anchors], f"seg{idx:03d} anchor mismatch"
    ax = np.array([a["take_time"] for a in anchors])
    ay = np.array([a["song_time"] for a in anchors])
    M_old = PchipInterpolator(ax, ay)
    dense_t = np.linspace(t0, t1, 4001)
    dense_v = np.asarray(M_old.derivative()(dense_t), dtype=float)
    audit = {"ratio_min": round(float(dense_v.min()), 4),
             "ratio_max": round(float(dense_v.max()), 4),
             "perceived_fast_max": (round(1.0 / float(dense_v.min()), 2)
                                    if dense_v.min() > 1e-6 else None),
             "perceived_slow_min": round(1.0 / float(dense_v.max()), 3)}
    hero = any(any(h in w["word"].strip().lower() for h in HERO_WORDS) for w in sw)

    # ---- chunk map + cut-point moves ----
    take_len = take_seconds(stem)
    lo_bound, hi_bound = 0.0, take_len
    # same-take contiguous neighbour spans clamp the shared boundary
    for j, e2 in enumerate(plan):
        if e2["kind"] != "WARP" or e2["take"] != stem or j == idx:
            continue
        u0, u1 = [float(x) for x in e2["take_span"]]
        if abs(u0 - t1) < 1e-6:
            hi_bound = min(hi_bound, u0)
        if abs(u1 - t0) < 1e-6:
            lo_bound = max(lo_bound, u1)
    inner = [(a["take_time"], a["song_time"]) for a in anchors
             if t0 + 1e-9 < a["take_time"] < t1 - 1e-9]
    nt0, nt1 = t0, t1
    moves = []
    if inner:
        fa_t, fa_s = inner[0]
        head_k = (fa_s - s0) / (fa_t - t0)
        if head_k < CAP_LO or head_k > CAP_HI:
            want = fa_t - (fa_s - s0) / min(max(head_k, CAP_LO), CAP_HI)
            cand = min(max(want, lo_bound), fa_t - 0.05)
            if abs(cand - t0) > 1e-3:
                moves.append({"edge": "t0", "from": t0, "to": round(cand, 3),
                              "head_k_before": round(head_k, 3)})
                nt0 = cand
        la_t, la_s = inner[-1]
        tail_k = (s1 - la_s) / (t1 - la_t)
        if tail_k < CAP_LO or tail_k > CAP_HI:
            want = la_t + (s1 - la_s) / min(max(tail_k, CAP_LO), CAP_HI)
            cand = max(min(want, hi_bound), la_t + 0.05)
            if abs(cand - t1) > 1e-3:
                moves.append({"edge": "t1", "from": t1, "to": round(cand, 3),
                              "tail_k_before": round(tail_k, 3)})
                nt1 = cand
    pts = [(nt0, s0)] + inner + [(nt1, s1)]
    ks = chunk_ratios(pts)
    all_in = all(CAP_LO - 1e-9 <= k <= CAP_HI + 1e-9 for k in ks)

    def chunk_eval(tq):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        return float(np.interp(tq, xs, ys))

    rounds = []
    extra = []
    if all_in:
        # pure chunk timing: dense table of the chunk map itself
        tg = np.linspace(nt0, nt1, int(math.ceil((nt1 - nt0) * GRID)) + 1)
        yg = np.array([chunk_eval(x) for x in tg])
        method = "chunk-slip" if moves else "chunk (already in cap)"
        final = (tg, yg)
    else:
        N = int(math.ceil((nt1 - nt0) * GRID))
        dt = (nt1 - nt0) / N
        mids = nt0 + (np.arange(N) + 0.5) * dt
        xs = np.array([p[0] for p in pts])
        ys = np.array([p[1] for p in pts])
        seg_i = np.clip(np.searchsorted(xs, mids) - 1, 0, len(ks) - 1)
        d = np.array([ks[i] for i in seg_i])
        # penalty points: build_map anchors (escalating weight) PLUS
        # every other paired word at a small fixed weight, so the
        # residual drift is shared across all words instead of being
        # dumped on carried (non-anchor) words.
        anchor_times = {round(ta, 6) for ta, _ in inner}
        extra = []
        for sww, tww in zip(sw, tw):
            if t0 + 1e-9 < tww["start"] < t1 - 1e-9 and \
                    round(tww["start"], 6) not in anchor_times:
                extra.append((tww["start"], sww["start"]))
        pen = inner + extra
        if pen:
            G = np.zeros((len(pen), N))
            for ai, (ta, sa_) in enumerate(pen):
                rel = ta - nt0
                full = int(math.floor(rel / dt))
                G[ai, :min(full, N)] = dt
                if full < N:
                    G[ai, full] = rel - full * dt
            targets = np.array([sa_ - s0 for _, sa_ in pen])
        else:
            G, targets = None, np.zeros(0)
        n_anchor = len(inner)
        base_w = 1500.0 if hero else 300.0
        c = None
        for rnd in range(4):
            if pen:
                w = np.concatenate([
                    np.full(n_anchor, base_w * (4.0 ** rnd)),
                    np.full(len(extra),
                            EXTRA_WORD_WEIGHT.get(idx, 25.0))])
            else:
                w = np.zeros(0)
            c = solve_capped(d, dt, s1 - s0, G, targets, w)
            drifts = ([float(x) for x in (G @ c - targets) * 1000.0]
                      if pen else [])
            worst = max((abs(x) for x in drifts[:n_anchor]), default=0.0)
            rounds.append({"round": rnd, "weight": float(base_w * (4.0 ** rnd)),
                           "worst_anchor_drift_ms": round(worst, 1)})
            if worst <= (120.0 if hero else 250.0) or rnd == 3:
                break
        tg = nt0 + np.arange(N + 1) * dt
        yg = np.concatenate([[s0], s0 + np.cumsum(c * dt)])
        yg[-1] = s1
        method = "both" if moves else "capped warp"
        final = (tg, yg)
    tg, yg = final
    fine_t = np.linspace(nt0, nt1, 20001)
    fine_d = np.diff(np.interp(fine_t, tg, yg)) / np.diff(fine_t)
    cmin, cmax = float(fine_d.min()), float(fine_d.max())
    assert cmin >= CAP_LO - 1e-6 and cmax <= CAP_HI + 1e-6, \
        f"seg{idx:03d}: final derivative out of box [{cmin},{cmax}]"
    word_drifts = []
    for sww, tww in zip(sw, tw):
        old_img = float(M_old(tww["start"]))
        new_img = float(np.interp(tww["start"], tg, yg))
        word_drifts.append({"word": sww["word"].strip(),
                            "drift_ms": round((new_img - old_img) * 1000.0, 1)})
    worst_word = max(word_drifts, key=lambda r: abs(r["drift_ms"])) if word_drifts else None
    rec = {"seg": idx, "scene": sc, "take": stem, "hero_chorus": hero,
           "take_span_plan": [t0, t1], "take_span_used": [round(nt0, 3), round(nt1, 3)],
           "song_span": [s0, s1], "frames": e["frames"], "method": method,
           "cut_moves": moves,
           "chunk_ratios": [round(k, 3) for k in ks],
           "audit_fix1": audit,
           "capped": {"ratio_min": round(cmin, 4), "ratio_max": round(cmax, 4)},
           "qp_rounds": rounds, "penalty_extra_words": len(extra),
           "worst_word_drift": worst_word, "word_drifts": word_drifts}
    summary["warps"].append(rec)
    json.dump(rec, open(rec_path, "w"), indent=1)
    json.dump({"seg": idx, "scene": sc, "take_span": [float(nt0), float(nt1)],
               "song_span": [s0, s1], "anchors": anchors, "method": method,
               "t_grid": [round(float(x), 6) for x in tg],
               "y_grid": [round(float(x), 6) for x in yg]},
              open(os.path.join(MAPS, f"seg{idx:03d}_capped.json"), "w"))
    print(f"seg{idx:03d} S{sc:02d} {stem}: method={method} chunks="
          f"{[round(k,2) for k in ks]} old M' [{audit['ratio_min']:.3f},"
          f"{audit['ratio_max']:.3f}] -> new [{cmin:.3f},{cmax:.3f}] "
          f"worst drift {worst_word['drift_ms'] if worst_word else 0} ms")

json.dump(summary, open(os.path.join(FIX2, "map_summary.json"), "w"), indent=1)
print("MAPS_DONE", len(summary["warps"]))
