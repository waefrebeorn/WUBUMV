#!/usr/bin/env python3
"""MV-32 FIX2 — capped map builder (msg 966 cap + msg 968 ribbon
ladder + msg 979 rejection repair). Copy of the MV-30 fix2 method
(build_maps2.py lineage), adapted to MV-32's over-chunked plan:

- Fix1's plan split sung performances into per-word render segments;
  20/39 W segments are span-infeasible standalone (avg M' < 0.50 —
  the takes drawl single words far beyond the song's slot), and its
  endpoint-exact PCHIP maps breached the [0.50, 2.00] cap on 32/39
  warp segments (worst 20.32x) — user rejected fix1 for it.
- FIX2 re-chunks INSIDE each shot only (song-side shot boundaries
  and take assignments are fix1's, untouched). Two candidate
  chunkings are solved per shot-run and scored on the takes' OWN
  ASR word residuals; the better one ships, the choice is ledgered:
    M) MERGED — consecutive same-shot/same-take W/C segments merged
       back into one warp span (helps where infeasibility comes
       from inter-word gaps inside one continuous performance).
    S) SPLIT — fix1's own W segments, each solved standalone with
       take-side cut moves + onset-anchored feasibility trims
       (helps where one drawled word would poison a shared span,
       or a fill's take interval sits out of take order).
- Per span: anchors from render_warp.build_map over the word pairs
  (the takes' OWN ASR timings — subset-checked against fix1's
  stored warp_map.json anchors; in split mode the full anchor set
  is asserted EQUAL to fix1's stored anchors, MV-30 style); chunk
  map through the anchors; take-side cut-point moves on head/tail
  chunks (MV-30 formulas, clamped at contiguous same-take
  neighbours); a feasibility trim when the span average is still
  outside cap (drops performed tail/head material only, never
  cuts a word onset); if interior chunks remain out of cap, the
  capped QP (96 steps/s, derivative in [0.50, 2.00] BY
  CONSTRUCTION, box+sum projection, anchor penalties base 300 /
  hero 1500 with x4 re-solve rounds, all other word onsets at
  soft weight 25). Last resort for a span infeasible even trimmed:
  onset-anchored window (first onset + song_len/CAP_LO); words
  past the window are marked unreachable/carried, never hidden.
- Final derivative verified inside [0.500, 2.000] on a 20001-point
  sample per span (asserted). A whole-master warp-slope histogram
  is written as the pre-encode STRUCTURAL GATE (msg 979 lesson:
  no disclose-and-ship on warp ratios).

Outputs: work/fix2/maps/runNNN_capped.json (merged) or
segNNN_capped.json (split members), rec JSONs, work/fix2/
map_summary.json, work/fix2/histogram.json.
"""
import importlib.util, json, math, os, subprocess
import numpy as np

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
FIX2 = os.path.join(P, "work/fix2")
MAPS = os.path.join(FIX2, "maps")
SEG1 = os.path.join(FIX, "segments")
FPS = 24.0
CAP_LO, CAP_HI = 0.50, 2.00
GRID = 96.0
HERO_WORDS = ("booty", "smoove", "spread")
UNREACHABLE_PENALTY_MS = 1000.0
os.makedirs(MAPS, exist_ok=True)

spec = importlib.util.spec_from_file_location(
    "render_warp", os.path.expanduser(
        "~/workspace/research_notes/lipsync-fix-20261122/prototype_warp/render_warp.py"))
rw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)

plan = json.load(open(os.path.join(FIX, "plan_fix1.json")))["segments"]
qc1 = json.load(open(os.path.join(FIX, "warp_qc.json")))
fix1_worst = {r["segment"]: r["worst_ratio"] for r in qc1["segments"]}


def take_seconds(fname):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0",
                        os.path.join(P, "takes", fname)],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


def member_interval(seg):
    if seg["kind"] == "W":
        return tuple(float(x) for x in seg["take_span"])
    return (float(seg["take_start"]),
            float(seg["take_start"]) + (seg["out"][1] - seg["out"][0]) / seg["k"])


# The QP box is tightened 5e-4 INSIDE the true cap: FISTA +
# projection leaves ~1e-4 solver tolerance, and the shipped maps
# must satisfy the [0.50, 2.00] gate EXACTLY (msg 979 hard gate —
# no tolerance games). Feasibility/chunk logic keeps the true cap.
QP_LO, QP_HI = 0.5005, 1.9995


def project_box_sum(v, dt, total):
    target = total / dt
    lo, hi = -100.0, 100.0
    for _ in range(60):
        mu = 0.5 * (lo + hi)
        if float(np.clip(v - mu, QP_LO, QP_HI).sum()) > target:
            lo = mu
        else:
            hi = mu
    return np.clip(v - 0.5 * (lo + hi), QP_LO, QP_HI)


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


def solve_span(label, take, pairs, w0, w1, s0, s1, take_len, neighbours):
    """pairs: list of (take_word, song_word) dicts in song order.
    neighbours: (u0, u1) take_spans of OTHER W segments on the same
    take (cut-move clamps). Returns result dict (with t_grid/y_grid/
    fine_d arrays) or None if infeasible even after trims."""
    sw = [p[1] for p in pairs]
    tw = [p[0] for p in pairs]
    lo_bound, hi_bound = 0.0, take_len
    for (u0, u1) in neighbours:
        if abs(u0 - w1) < 1e-6:
            hi_bound = min(hi_bound, u0)
        if abs(u1 - w0) < 1e-6:
            lo_bound = max(lo_bound, u1)
    onsets = sorted({round(t["start"], 6) for t in tw})
    nt0, nt1 = w0, w1
    moves = []
    if onsets:
        fa_t = onsets[0]
        fa_s = next(p[1]["start"] for p in pairs if abs(p[0]["start"] - fa_t) < 1e-6)
        if fa_t - nt0 > 1e-9:
            head_k = (fa_s - s0) / (fa_t - nt0)
            if head_k < CAP_LO or head_k > CAP_HI:
                want = fa_t - (fa_s - s0) / min(max(head_k, CAP_LO), CAP_HI)
                cand = min(max(want, lo_bound), fa_t - 0.05)
                if abs(cand - nt0) > 1e-3:
                    moves.append({"edge": "t0", "from": round(nt0, 3),
                                  "to": round(cand, 3),
                                  "head_k_before": round(head_k, 3)})
                    nt0 = cand
        la_t = onsets[-1]
        la_s = next(p[1]["start"] for p in pairs if abs(p[0]["start"] - la_t) < 1e-6)
        if nt1 - la_t > 1e-9:
            tail_k = (s1 - la_s) / (nt1 - la_t)
            if tail_k < CAP_LO or tail_k > CAP_HI:
                want = la_t + (s1 - la_s) / min(max(tail_k, CAP_LO), CAP_HI)
                cand = max(min(want, hi_bound), la_t + 0.05)
                if abs(cand - nt1) > 1e-3:
                    moves.append({"edge": "t1", "from": round(nt1, 3),
                                  "to": round(cand, 3),
                                  "tail_k_before": round(tail_k, 3)})
                    nt1 = cand
    trims = []
    avg = (s1 - s0) / (nt1 - nt0)
    # Feasibility is judged against the TIGHTENED box (QP_LO/QP_HI):
    # a span whose average sits in the 5e-4 margin band is feasible
    # under the true cap but not for the margin-boxed QP.
    if avg < QP_LO - 1e-9:
        need = nt0 + (s1 - s0) / QP_LO
        floor = (onsets[-1] + 0.02) if onsets else nt0 + 0.05
        if need < floor:
            return None
        if need < nt1:
            trims.append({"edge": "t1", "from": round(nt1, 3),
                          "to": round(need, 3), "reason": "span-avg feasibility"})
            nt1 = need
    elif avg > QP_HI + 1e-9:
        need = nt1 - (s1 - s0) / QP_HI
        ceil = (onsets[0] - 0.02) if onsets else nt1 - 0.05
        if need > ceil:
            return None
        if need > nt0:
            trims.append({"edge": "t0", "from": round(nt0, 3),
                          "to": round(need, 3), "reason": "span-avg feasibility"})
            nt0 = need
    anchors = rw.build_map(sw, tw, (nt0, nt1), (s0, s1))
    inner = [(a["take_time"], a["song_time"]) for a in anchors
             if nt0 + 1e-9 < a["take_time"] < nt1 - 1e-9]
    pts = [(nt0, s0)] + inner + [(nt1, s1)]
    ks = chunk_ratios(pts)
    all_in = all(CAP_LO - 1e-9 <= k <= CAP_HI + 1e-9 for k in ks)
    hero = any(any(h in w["word"].strip().lower() for h in HERO_WORDS)
               for w in sw)
    rounds = []
    extra = []
    if all_in:
        tg = np.linspace(nt0, nt1, int(math.ceil((nt1 - nt0) * GRID)) + 1)
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        yg = np.interp(tg, xs, ys)
        method = "chunk-slip" if (moves or trims) else "chunk (already in cap)"
    else:
        N = int(math.ceil((nt1 - nt0) * GRID))
        dt = (nt1 - nt0) / N
        mids = nt0 + (np.arange(N) + 0.5) * dt
        xs = np.array([p[0] for p in pts])
        seg_i = np.clip(np.searchsorted(xs, mids) - 1, 0, len(ks) - 1)
        d = np.array([ks[i] for i in seg_i])
        anchor_times = {round(ta, 6) for ta, _ in inner}
        extra = []
        for sww, tww in zip(sw, tw):
            if nt0 + 1e-9 < tww["start"] < nt1 - 1e-9 and \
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
                    np.full(len(extra), 25.0)])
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
        # Exact-total correction: the box-sum projection hits the
        # span total only to ~1e-4; forcing yg[-1] = s1 would bend
        # the LAST cell's slope by that error / dt (observed: a
        # 0.364 cell and 2.0001 readings). Distribute the residual
        # uniformly over all cells (each moves ~1e-6), re-clipped
        # to the tightened box, until the total is exact.
        for _ in range(60):
            err = float(np.sum(c * dt) - (s1 - s0))
            if abs(err) < 1e-12:
                break
            c = np.clip(c - err / (len(c) * dt), QP_LO, QP_HI)
        tg = nt0 + np.arange(N + 1) * dt
        yg = np.concatenate([[s0], s0 + np.cumsum(c * dt)])
        yg[-1] = s1
        method = "both" if (moves or trims) else "capped warp"
    # Final polish: grid resampling can leave a cell a few ULPs
    # outside the true cap (observed: one cell at 2.0 + 1 ULP from
    # a chunk ratio of exactly 2.0). Clip the written grid's cell
    # slopes to the TRUE cap and re-pin the endpoint by uniform
    # distribution (cells move ~1e-12 s). Anything larger than
    # 1e-6 would be a real breach and still trips the assert.
    dtg = np.diff(tg)
    for _ in range(20):
        sl = np.diff(yg) / dtg
        if float(sl.min()) >= CAP_LO and float(sl.max()) <= CAP_HI:
            break
        sl = np.clip(sl, CAP_LO, CAP_HI)
        yg = np.concatenate([[s0], s0 + np.cumsum(sl * dtg)])
        err = float(yg[-1] - s1)
        if abs(err) < 1e-12:
            break
        sl = np.clip(sl - err / float(np.sum(dtg)) / dtg * dtg, CAP_LO, CAP_HI)
        yg = np.concatenate([[s0], s0 + np.cumsum(sl * dtg)])
    yg[-1] = s1
    fine_t = np.linspace(nt0, nt1, 20001)
    fine_d = np.diff(np.interp(fine_t, tg, yg)) / np.diff(fine_t)
    cmin, cmax = float(fine_d.min()), float(fine_d.max())
    assert cmin >= CAP_LO - 1e-9 and cmax <= CAP_HI + 1e-9, \
        f"{label}: final derivative out of box [{cmin},{cmax}]"
    word_res = []
    for sww, tww in zip(sw, tw):
        reach = nt0 - 1e-9 <= tww["start"] <= nt1 + 1e-9
        img = float(np.interp(tww["start"], tg, yg))
        word_res.append({"word": sww["word"].strip(),
                         "song_start": round(sww["start"], 3),
                         "take_start": round(tww["start"], 3),
                         "reachable": bool(reach),
                         "residual_ms": (round((img - sww["start"]) * 1000.0, 1)
                                         if reach else None)})
    return {"label": label, "take": take, "hero": hero,
            "take_span_plan": [round(w0, 3), round(w1, 3)],
            "take_span_used": [round(nt0, 3), round(nt1, 3)],
            "song_span": [s0, s1], "method": method,
            "cut_moves": moves, "trims": trims,
            "chunk_ratios": [round(k, 3) for k in ks],
            "capped": {"ratio_min": round(cmin, 4), "ratio_max": round(cmax, 4)},
            "qp_rounds": rounds, "penalty_extra_words": len(extra),
            "anchors": anchors, "word_residuals": word_res,
            "t_grid": tg, "y_grid": yg, "fine_d": fine_d}


def score(word_res):
    vals = [(abs(w["residual_ms"]) if w["reachable"] else UNREACHABLE_PENALTY_MS)
            for w in word_res]
    return (max(vals) if vals else 0.0, round(sum(vals), 1))


def strip_arrays(res):
    tg, yg, fine_d = res.pop("t_grid"), res.pop("y_grid"), res.pop("fine_d")
    return tg, yg, fine_d


# ---------------- runs (re-chunking candidates) ----------------
runs = []
i = 0
while i < len(plan):
    s = plan[i]
    if s["kind"] in ("W", "C"):
        j = i
        mem = []
        while (j < len(plan) and plan[j]["shot"] == s["shot"]
               and plan[j]["kind"] in ("W", "C")
               and plan[j]["take"] == s["take"]):
            mem.append(j)
            j += 1
        if any(plan[m]["kind"] == "W" for m in mem):
            runs.append(mem)
            i = j
            continue
    i += 1

# pairing consistency vs fix1's stored anchors (subset for all;
# full equality asserted in split mode below where windows match).
for idx, s in enumerate(plan):
    if s["kind"] != "W":
        continue
    ps = {(round(tw["start"], 3), round(sw["start"], 3))
          for tw, sw in zip(s["take_words"], s["song_words"])}
    stored = json.load(open(os.path.join(SEG1, f"warp_{idx:03d}", "warp_map.json")))
    t0, t1 = s["take_span"]
    for a in stored["anchors"]:
        if t0 + 1e-9 < a["take_time"] < t1 - 1e-9:
            key = (round(a["take_time"], 3), round(a["song_time"], 3))
            assert key in ps, (f"seg{idx:03d}: fix1 anchor {key} not in "
                               f"plan word pairings — pairing drift")

summary = {"spans": [], "choices": []}
hist_vals = []
for ri, mem in enumerate(runs):
    first, last = plan[mem[0]], plan[mem[-1]]
    shot, take = first["shot"], first["take"]
    take_len = take_seconds(take)
    w_members = [m for m in mem if plan[m]["kind"] == "W"]
    all_nb = [tuple(float(x) for x in o["take_span"]) for o in plan
              if o["kind"] == "W" and o["take"] == take]

    # ---- candidate M: merged run span ----
    s0, s1 = float(first["out"][0]), float(last["out"][1])
    ivs = [member_interval(plan[m]) for m in mem]
    w0 = min(a for a, _ in ivs)
    w1 = max(b for _, b in ivs)
    pairs = []
    for m in mem:
        s = plan[m]
        if s["kind"] == "W":
            pairs.extend(zip(s["take_words"], s["song_words"]))
    pairs.sort(key=lambda p: p[1]["start"])
    nb_m = [sp for sp in all_nb
            if not any(abs(sp[0] - plan[m]["take_span"][0]) < 1e-9
                       and abs(sp[1] - plan[m]["take_span"][1]) < 1e-9
                       for m in w_members)]
    cand_m = solve_span(f"run{ri:03d}_{shot}", take, pairs, w0, w1, s0, s1,
                        take_len, nb_m)
    score_m = score(cand_m["word_residuals"]) if cand_m else None

    # ---- candidate S: split (fix1's W segments standalone) ----
    cand_s = []
    s_ok = True
    for m in w_members:
        s = plan[m]
        mpairs = list(zip(s["take_words"], s["song_words"]))
        mt0, mt1 = [float(x) for x in s["take_span"]]
        ms0, ms1 = [float(x) for x in s["song_span"]]
        nb_s = [sp for o in plan if o["kind"] == "W" and o["take"] == take
                and o is not s
                for sp in [tuple(float(x) for x in o["take_span"])]]
        # MV-30 anchor audit: with the plan's own spans, build_map
        # must reproduce fix1's stored anchors exactly.
        fresh = rw.build_map(s["song_words"], s["take_words"],
                             (mt0, mt1), (ms0, ms1))
        stored = json.load(open(os.path.join(
            SEG1, f"warp_{m:03d}", "warp_map.json")))["anchors"]
        assert [(a["take_time"], a["song_time"]) for a in stored] == \
               [(a["take_time"], a["song_time"]) for a in fresh], \
               f"seg{m:03d}: build_map anchors != fix1 stored anchors"
        r2 = solve_span(f"seg{m:03d}", take, mpairs, mt0, mt1, ms0, ms1,
                        take_len, nb_s)
        if r2 is None:
            fo = mpairs[0][0]["start"]
            wl = (ms1 - ms0) / QP_LO
            r2 = solve_span(f"seg{m:03d}", take, mpairs, fo, fo + wl,
                            ms0, ms1, take_len, nb_s)
            assert r2 is not None, f"seg{m:03d}: split fallback infeasible"
            r2["onset_window_fallback"] = True
        r2["members"] = [m]
        r2["fix1_worst_ratio"] = fix1_worst.get(m)
        cand_s.append(r2)
    score_s = score([w for r in cand_s for w in r["word_residuals"]])

    # ---- choice: lower (worst, sum) wins; tie -> merged ----
    if cand_m is not None and score_m <= score_s:
        choice = "merged"
        tg, yg, fine_d = strip_arrays(cand_m)
        hist_vals.append(fine_d)
        cand_m["run"] = ri
        cand_m["shot"] = shot
        cand_m["scene"] = first["scene"]
        cand_m["members"] = mem
        cand_m["member_kinds"] = [plan[m]["kind"] for m in mem]
        cand_m["fix1_worst_ratios"] = {str(m): fix1_worst.get(m)
                                       for m in w_members}
        json.dump(cand_m, open(os.path.join(MAPS, f"run{ri:03d}_rec.json"), "w"),
                  indent=1)
        json.dump({"run": ri, "shot": shot, "take": take,
                   "take_span": cand_m["take_span_used"],
                   "song_span": [s0, s1], "anchors": cand_m["anchors"],
                   "method": cand_m["method"],
                   "t_grid": [round(float(x), 6) for x in tg],
                   "y_grid": [round(float(x), 6) for x in yg]},
                  open(os.path.join(MAPS, f"run{ri:03d}_capped.json"), "w"))
        summary["spans"].append(cand_m)
    else:
        choice = "split"
        for r2 in cand_s:
            tg, yg, fine_d = strip_arrays(r2)
            hist_vals.append(fine_d)
            m = r2["members"][0]
            json.dump(r2, open(os.path.join(MAPS, f"seg{m:03d}_rec.json"), "w"),
                      indent=1)
            json.dump({"seg": m, "shot": shot, "take": take,
                       "take_span": r2["take_span_used"],
                       "song_span": r2["song_span"], "anchors": r2["anchors"],
                       "method": r2["method"],
                       "t_grid": [round(float(x), 6) for x in tg],
                       "y_grid": [round(float(x), 6) for x in yg]},
                      open(os.path.join(MAPS, f"seg{m:03d}_capped.json"), "w"))
            summary["spans"].append(r2)
    summary["choices"].append(
        {"run": ri, "shot": shot, "members": mem, "choice": choice,
         "score_merged": score_m, "score_split": score_s})
    print(f"run{ri:03d} {shot}: choice={choice} "
          f"merged_score={score_m} split_score={score_s}")

# ---------------- whole-master warp-slope histogram (GATE) ----------------
all_d = np.concatenate(hist_vals)
bins = np.arange(CAP_LO, CAP_HI + 0.0501, 0.05)
counts, _ = np.histogram(all_d, bins=bins)
hist = {"measure": "final map derivative M' (song s per take s), "
                   "20001-point sample per span, all warp spans",
        "cap": [CAP_LO, CAP_HI],
        "samples": int(len(all_d)),
        "min": round(float(all_d.min()), 4), "max": round(float(all_d.max()), 4),
        "out_of_cap": int(np.sum((all_d < CAP_LO - 1e-6) | (all_d > CAP_HI + 1e-6))),
        "bins": {f"{bins[k]:.2f}-{bins[k+1]:.2f}": int(counts[k])
                 for k in range(len(counts))}}
assert hist["out_of_cap"] == 0, "HISTOGRAM GATE FAIL: out-of-cap derivative"
hist["gate"] = "PASS"
with open(os.path.join(FIX2, "histogram.json.tmp"), "w") as f:
    json.dump(hist, f, indent=1)
json.load(open(os.path.join(FIX2, "histogram.json.tmp")))
os.rename(os.path.join(FIX2, "histogram.json.tmp"),
          os.path.join(FIX2, "histogram.json"))
summary["histogram_gate"] = hist
with open(os.path.join(FIX2, "map_summary.json.tmp"), "w") as f:
    json.dump(summary, f, indent=1)
json.load(open(os.path.join(FIX2, "map_summary.json.tmp")))
os.rename(os.path.join(FIX2, "map_summary.json.tmp"),
          os.path.join(FIX2, "map_summary.json"))
print("MAPS_DONE", len(summary["spans"]), "spans; histogram gate PASS",
      f"[{hist['min']}, {hist['max']}]")
