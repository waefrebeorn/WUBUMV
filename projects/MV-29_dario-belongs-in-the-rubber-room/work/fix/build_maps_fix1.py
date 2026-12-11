#!/usr/bin/env python3
"""MV-29 FIX1 — capped map builder (msg 966 cap + msg 968 ribbon
ladder + msg 979 one-renderer law). Solver machinery copied from
MV-32 fix2's build_maps_fix2.py (MV-30 fix2 lineage): chunk map
through the takes' OWN ASR anchors first; take-side cut moves;
feasibility trims (performed head/tail material only, never a word
onset); capped QP (96 steps/s, derivative in [0.50, 2.00] BY
CONSTRUCTION, box tightened 5e-4 inside the true cap) as last
resort. Final derivative verified on a 20001-point sample per span
(asserted); whole-master warp-slope histogram written as the
pre-encode STRUCTURAL GATE — any out-of-cap slope BLOCKS.

MV-29 adaptation: the shipped cut structure is line-based, so each
sung line of a refired scene is ONE warp span (take span = the fix
take's performed span from the campaign ledger / ASR JSONs; song
span = the shipped plan's frame-exact out window for that line).
Cover pieces and the five carried scenes (S05/S15/S19/S20/S25) are
linear maps at shipped-plan-class rates, derivative-checked too.

Outputs: work/fix/maps/segNNN_capped.json + segNNN_rec.json,
work/fix/map_summary.json, work/fix/histogram.json,
work/fix/segment_plan_fix1.json (the renderer's segment list).
"""
import importlib.util, json, math, os, re
import numpy as np

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
MAPS = os.path.join(FIX, "maps")
FPS = 24.0
CAP_LO, CAP_HI = 0.50, 2.00
GRID = 96.0
QP_LO, QP_HI = 0.5005, 1.9995
BEAT_PERIOD = 60.0 / 122.5   # AUDIO_ANALYSIS: 122.5 BPM working grid
BEAT_PHASE = 0.310
os.makedirs(MAPS, exist_ok=True)

spec = importlib.util.spec_from_file_location(
    "render_warp", os.path.expanduser(
        "~/workspace/research_notes/lipsync-fix-20261122/prototype_warp/render_warp.py"))
rw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rw)

# ---------------- solver machinery (MV-32 fix2 lineage) ----------------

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
    sw = [p[1] for p in pairs]
    tw = [p[0] for p in pairs]
    # dedupe coincident take onsets for map construction (merged ASR
    # tokens, e.g. "therubber" carrying both "the" and "rubber");
    # residuals below still score every word
    seen = set()
    pairs_u = []
    for p in pairs:
        k0 = round(p[0]["start"], 6)
        if k0 in seen:
            continue
        seen.add(k0)
        pairs_u.append(p)
    pairs = pairs_u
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
    sw_u = [p[1] for p in pairs]
    tw_u = [p[0] for p in pairs]
    anchors = rw.build_map(sw_u, tw_u, (nt0, nt1), (s0, s1))
    inner = [(a["take_time"], a["song_time"]) for a in anchors
             if nt0 + 1e-9 < a["take_time"] < nt1 - 1e-9]
    pts = [(nt0, s0)] + inner + [(nt1, s1)]
    ks = chunk_ratios(pts)
    all_in = all(CAP_LO - 1e-9 <= k <= CAP_HI + 1e-9 for k in ks)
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
        for sww, tww in zip(sw_u, tw_u):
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
        base_w = 300.0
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
            if worst <= 250.0 or rnd == 3:
                break
        for _ in range(60):
            err = float(np.sum(c * dt) - (s1 - s0))
            if abs(err) < 1e-12:
                break
            c = np.clip(c - err / (len(c) * dt), QP_LO, QP_HI)
        tg = nt0 + np.arange(N + 1) * dt
        yg = np.concatenate([[s0], s0 + np.cumsum(c * dt)])
        yg[-1] = s1
        method = "both" if (moves or trims) else "capped warp"
    dtg = np.diff(tg)
    for _ in range(20):
        sl = np.diff(yg) / dtg
        if float(sl.min()) >= QP_LO and float(sl.max()) <= QP_HI:
            break
        # polish into the TIGHTENED box so serialization rounding of
        # the grids can never push a rendered interval over the cap
        sl = np.clip(sl, QP_LO, QP_HI)
        yg = np.concatenate([[s0], s0 + np.cumsum(sl * dtg)])
        err = float(yg[-1] - s1)
        if abs(err) < 1e-12:
            break
        sl = np.clip(sl - err / float(np.sum(dtg)) / dtg * dtg, QP_LO, QP_HI)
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
        res_ms = (round((img - sww["start"]) * 1000.0, 1) if reach else None)
        realized = (sww["start"] + res_ms / 1000.0) if reach else None
        def beat_off(t):
            if t is None:
                return None
            x = (t - BEAT_PHASE) / BEAT_PERIOD
            return round((x - round(x)) * BEAT_PERIOD * 1000.0, 1)
        word_res.append({"word": sww["word"].strip(),
                         "song_start": round(sww["start"], 3),
                         "take_start": round(tww["start"], 3),
                         "reachable": bool(reach),
                         "residual_ms": res_ms,
                         "beat_offset_song_ms": beat_off(sww["start"]),
                         "beat_offset_realized_ms": beat_off(realized)})
    return {"label": label, "take": take,
            "take_span_plan": [round(w0, 3), round(w1, 3)],
            "take_span_used": [round(nt0, 3), round(nt1, 3)],
            "song_span": [s0, s1], "method": method,
            "cut_moves": moves, "trims": trims,
            "chunk_ratios": [round(k, 3) for k in ks],
            "capped": {"ratio_min": round(cmin, 4), "ratio_max": round(cmax, 4)},
            "qp_rounds": rounds, "penalty_extra_words": len(extra),
            "anchors": anchors, "word_residuals": word_res,
            "t_grid": tg, "y_grid": yg, "fine_d": fine_d}


# ---------------- MV-29 data ----------------

def norm(w):
    return re.sub(r"[^a-z]", "", w.lower().strip())

SONG_RAW = [{"word": w["word"], "start": w["start"], "end": w["end"]}
            for w in json.load(open(os.path.join(P, "SONG_WORDS.json")))]
SONG = [w for w in SONG_RAW if w["end"] - w["start"] >= 0.05]
SCENES = {s["n"]: s for s in json.load(open(os.path.join(P, "work/scenes.json")))}
SHIP_PLAN = json.load(open(os.path.join(P, "work/swing/plan.json")))

# line table (plan_build LINES): id, sheet text, song slot
LINES = {
 "L01": ("Rubber room", 0.00, 2.32), "L02": ("Yeah", 2.32, 2.92),
 "L03": ("Dario belongs in the rubber room", 3.52, 6.30),
 "L04": ("Dario belongs in the rubber room", 7.38, 10.08),
 "L05": ("Talks the doom then he takes the cash", 10.08, 13.28),
 "L06": ("Dario belongs in the rubber room", 13.28, 16.98),
 "L07": ("Huang is gone and the IPO flash", 16.98, 20.88),
 "L08": ("Dario belongs in the rubber room", 21.62, 24.78),
 "L09": ("Left the old team for the safety line", 32.80, 36.60),
 "L10": ("Half the jobs gone in a short short time", 36.60, 40.48),
 "L11": ("Law and finance, the white-collar fall", 40.48, 44.42),
 "L12": ("Huang said only they should do it all", 44.42, 47.82),
 "L13": ("Outrageous lie but the race stays hot", 47.82, 51.32),
 "L14": ("China chips and the nuclear talk", 52.24, 57.36),
 "L15": ("Dario belongs in the rubber room", 58.76, 62.12),
 "L16": ("Dario belongs in the rubber room", 62.12, 66.00),
 "L17": ("Talks the doom then he takes the cash", 66.00, 70.34),
 "L18": ("Dario belongs in the rubber room", 70.34, 73.86),
 "L19": ("Huang is gone and the IPO flash", 73.86, 77.90),
 "L20": ("Dario belongs in the rubber room", 77.90, 81.82),
 "L21": ("Pentagon call and the deal went cold", 82.42, 84.28),
 "L22": ("No mass watch and the weapons hold", 84.28, 86.12),
 "L23": ("Then the board met and the Huang went down", 86.12, 88.16),
 "L24": ("Spy reports and the staff went round", 88.16, 90.02),
 "L25": ("Outrageous lie but the race stays hot", 90.02, 94.10),
 "L26": ("China chips and the nuclear talk", 94.10, 96.66),
 "L27": ("Dario belongs in the rubber room", 102.08, 105.22),
 "L28": ("Dario belongs in the rubber room", 105.22, 109.18),
 "L29": ("Talks the doom then he takes the cash", 109.18, 113.30),
 "L30": ("Dario belongs in the rubber room", 114.10, 116.98),
 "L31": ("Huang is gone and the IPO flash", 116.98, 121.16),
 "L32": ("Dario belongs in the rubber room", 123.40, 127.36),
 "L39": ("Dario belongs in the rubber room", 142.86, 147.00),
 "L40": ("Dario belongs in the rubber room", 147.00, 150.60),
 "L41": ("Talks the doom then he takes the cash", 150.60, 154.58),
 "L42": ("Dario belongs in the rubber room", 154.58, 158.22),
 "L43": ("Huang is gone and the IPO flash", 158.22, 162.18),
 "L44": ("Dario belongs in the rubber room", 164.72, 168.56),
 "L45": ("Yeah", 168.56, 169.38),
 "L46": ("Rubber room", 169.38, 172.78),
}
SCENE_LINES = {
 1: ["L01", "L02"], 2: ["L03", "L04"], 3: ["L05", "L06"],
 4: ["L07", "L08"],
 6: ["L09", "L10"], 7: ["L11", "L12"], 8: ["L13", "L14"],
 9: ["L15", "L16"], 10: ["L17", "L18"], 11: ["L19", "L20"],
 12: ["L21", "L22"], 13: ["L23", "L24"], 14: ["L25", "L26"],
 16: ["L27", "L28"], 17: ["L29", "L30"], 18: ["L31", "L32"],
 21: ["L39", "L40"], 22: ["L41", "L42"], 23: ["L43", "L44"],
 24: ["L45", "L46"],
}
# fix take per scene + performed span per line (campaign ledger / ASR JSONs)
FIX_TAKE = {1: "s01_fix2", 2: "s02_fix1", 3: "s03_fix1", 4: "s04_fix1",
            6: "s06_fix1", 7: "s07_fix2", 8: "s08_fix1", 9: "s09_fix1",
            10: "s10_fix2", 11: "s11_fix1", 12: "s12_fix1", 13: "s13_fix4",
            14: "s14_fix1", 17: "s17_fix1", 18: "s18_fix1", 21: "s21_fix1",
            22: "s22_fix1", 23: "s23_fix1", 24: "s24_fix1"}
FIX_TAKE_OVERRIDE = {("L28"): "s16_fix2"}
PERFORMED = {
 "L01": (0.00, 2.50), "L02": (5.52, 6.92), "L03": (0.00, 3.94),
 "L04": (4.16, 7.90), "L05": (0.00, 3.70), "L06": (5.38, 9.12),
 "L07": (0.00, 4.18), "L08": (4.86, 8.98), "L09": (0.00, 3.48),
 "L10": (4.41, 8.50), "L11": (0.00, 3.78), "L12": (4.90, 8.60),
 "L13": (0.00, 4.12), "L14": (4.12, 7.08), "L15": (0.00, 4.76),
 "L16": (5.04, 9.26), "L17": (0.00, 3.60), "L18": (4.80, 8.06),
 "L19": (0.00, 3.84), "L20": (4.50, 8.40), "L21": (0.00, 3.54),
 "L22": (4.20, 7.68), "L23": (0.00, 3.64), "L24": (4.34, 7.66),
 "L25": (0.00, 4.02), "L26": (5.24, 8.16), "L27": (0.00, 6.00),
 "L28": (0.00, 5.50), "L29": (0.00, 3.92), "L30": (5.78, 8.74),
 "L31": (0.00, 4.48), "L32": (5.58, 8.46), "L39": (0.00, 3.86),
 "L40": (3.86, 8.30), "L41": (0.00, 3.48), "L42": (5.50, 8.84),
 "L43": (0.00, 4.00), "L44": (4.46, 8.34), "L45": (0.00, 0.82),
 "L46": (3.38, 5.60),
}
# hand pairings where ASR token counts differ from the sheet
# (scene-take onset lists, one per song word, from the QC read):
ONSET_OVERRIDE = {
 "L13": [0.00, 1.38, 1.80, 2.58, 2.78, 3.20, 3.52],   # "out Rayclegius" = Outrageous
 "L31": [0.00, 0.92, 1.20, 2.02, 2.38, 3.34, 4.10],   # garbled IPO line
 "L25": [0.00, 1.38, 1.80, 2.58, 2.78, 3.20, 3.52],   # placeholder — replaced below if s14 differs
}
# L25/L26 are S14's lines on s14_fix1 (same text as L13/L14); the
# override keys are per-line-id, so scope them by scene below.
ONSET_OVERRIDE_SCENE = {
 (8, "L13"): [0.00, 1.38, 1.80, 2.58, 2.78, 3.20, 3.52],
 (18, "L31"): [0.00, 0.92, 1.20, 2.02, 2.38, 3.34, 4.10],
 (7, "L11"): [0.00, 0.66, 0.96, 2.12, 2.44, 2.82, 3.14],  # "F"+"-Winance" = finance
 (10, "L17"): [0.00, 0.70, 1.08, 1.64, 1.90, 2.24, 2.84, 3.10],  # "T"+"-aches" = Talks
 (21, "L39"): [0.00, 1.20, 2.46, 2.72, 2.72, 3.40],  # "D"+"'ashrio" = Dario; "therubber" = the+rubber
}
del ONSET_OVERRIDE

def take_asr_words(stem):
    d = json.load(open(os.path.join(FIX, "qc", f"mv29_{stem}_asr.json")))
    ws = []
    for seg in d["segments"]:
        for w in seg["words"]:
            ws.append({"word": w["word"], "start": w["start"], "end": w["end"]})
    return ws

SONG_OVERRIDE = {
 # song ASR misheard L26's "China" as "But" (93.34-94.06) amid a
 # zero-duration repetition artifact at the L25/L26 boundary
 "L26": [(" China", 93.34, 94.06), (" chips", 94.10, 94.64),
         (" and", 94.64, 94.96), (" the", 94.96, 95.16),
         (" nuclear", 95.16, 95.78), (" talk", 95.78, 96.66)],
 # song ASR blobbed L40's whole hook into L39's "Room" (145.64-150.60);
 # anchors ESTIMATED from L39's identical preceding hook, scaled by
 # slot length (3.60/4.14) — ledgered as estimated in the report
 "L40": [(" Dario", 147.00, 148.08), (" belongs", 148.08, 148.74),
         (" in", 148.74, 148.88), (" the", 148.88, 148.97),
         (" Rubber", 148.97, 149.42), (" Room", 149.42, 150.60)],
}

def song_words_for(lid):
    if lid in SONG_OVERRIDE:
        return [{"word": w, "start": a, "end": b}
                for w, a, b in SONG_OVERRIDE[lid]]
    txt, s0, s1 = LINES[lid]
    want = len([t for t in re.split(r"[\s,\-]+", txt) if t])
    ws = [w for w in SONG if w["start"] >= s0 - 0.05 and w["start"] < s1
          and w["end"] <= s1 + 0.45]
    if len(ws) < want:
        # some real words are stamped zero-duration (hook-final "Room");
        # re-admit them from the raw stream
        extra = [w for w in SONG_RAW if w["end"] - w["start"] < 0.05
                 and w["start"] >= s0 - 0.05 and w["start"] < s1 + 0.45]
        ws = sorted(ws + extra, key=lambda w: w["start"])
    if len(ws) < want:
        # ASR blob: a word starting inside the slot but ending far past
        # it (L39's "Room" absorbed the next line) — admit, end clipped
        extra = [dict(w, end=s1) for w in SONG
                 if w["start"] >= s0 - 0.05 and w["start"] < s1
                 and w["end"] > s1 + 0.45 and w not in ws]
        ws = sorted(ws + extra, key=lambda w: w["start"])
    if len(ws) > want:
        # song-ASR repetition artifact trailing the real line (L25/L26)
        print(f"NOTE {lid}: {len(ws)} song words in window, taking first {want}")
        ws = ws[:want]
    assert len(ws) == want, f"{lid}: song words {len(ws)} != sheet {want}: {ws}"
    return ws

def pair_words(scene, lid, stem, performed=None, song_drop_last=False):
    txt, s0, s1 = LINES[lid]
    sw = song_words_for(lid)
    if song_drop_last:
        sw = sw[:-1]
    tw_all = take_asr_words(stem)
    p0, p1 = performed if performed is not None else PERFORMED[lid]
    if (scene, lid) in ONSET_OVERRIDE_SCENE:
        onsets = ONSET_OVERRIDE_SCENE[(scene, lid)]
        assert len(onsets) == len(sw), f"{lid}: override count mismatch"
        tw = []
        for o in onsets:
            cand = min(tw_all, key=lambda w: abs(w["start"] - o))
            assert abs(cand["start"] - o) < 0.05, f"{lid}: no ASR word at {o}"
            tw.append(cand)
        return list(zip(tw, sw)), "hand-paired (ASR garble)"
    cand = [w for w in tw_all if w["start"] >= p0 - 0.06 and w["start"] < p1]
    assert len(cand) == len(sw), \
        f"S{scene} {lid} ({stem}): {len(cand)} ASR words in span != {len(sw)} song words: " \
        f"{[(w['word'], w['start']) for w in cand]} vs {[w['word'] for w in sw]}"
    assert abs(cand[0]["start"] - p0) < 0.35 and abs(cand[-1]["end"] - p1) < 0.35, \
        f"S{scene} {lid}: span edges drift: {cand[0]['start']}..{cand[-1]['end']} vs {p0}..{p1}"
    return list(zip(cand, sw)), "positional (count-verified)"

def shipped_frames(scene, kind=None, take=None):
    out = []
    for seg in SHIP_PLAN:
        if seg["scene"] != scene:
            continue
        if kind and seg["kind"] != kind:
            continue
        if take and seg["take"] != take:
            continue
        out.append(seg)
    return out

def line_frames(scene, lid):
    """Frame window for a line in the FIX cut: union of the shipped
    plan's W segments for that line; workarounds resolved per brief."""
    lids = SCENE_LINES[scene]
    li = lids.index(lid)
    sc = SCENES[scene]
    if scene == 4:  # shipped S04 was borrowed covers; use sheet slots
        txt, s0, s1 = LINES[lid]
        return round(s0 * FPS), round(s1 * FPS)
    if scene == 8 and lid == "L14":
        return 1254, 1309  # W span ends at the song's "talk" onset (see builder)
    if scene == 14 and lid == "L25":
        return 2160, 2240  # boundary slipped to the song's true line joint (93.34)
    if scene == 14 and lid == "L26":
        return 2240, 2320
    if scene == 21 and lid == "L39":
        return 3429, 3512  # W span reaches into the held "Room"; tail covered
    # shipped W segments grouped to lines by largest out-window
    # overlap with the sheet slot (S01/S16 have boundary-straddling
    # segments that a midpoint test mis-assigns)
    wsegs = shipped_frames(scene, kind="W")
    groups = {}
    for seg in wsegs:
        best, best_ov = None, -1.0
        for cand_lid in lids:
            _, ls, le = LINES[cand_lid]
            ov = min(seg["out"][1], le) - max(seg["out"][0], ls)
            if ov > best_ov:
                best, best_ov = cand_lid, ov
        assert best is not None and best_ov > 0.1, \
            f"S{scene}: W seg {seg['out']} matches no line slot"
        groups.setdefault(best, []).append(seg)
    if lid in groups:
        return (min(s["frames"][0] for s in groups[lid]),
                max(s["frames"][1] for s in groups[lid]))
    raise AssertionError(f"S{scene} {lid}: no shipped W group")

# ---------------- segment list construction ----------------
# Each entry: dict(idx, scene, kind[W/C], label, take(file), take_dir,
# frames[f0,f1], and for W: pairs + performed span; for C: take span)
SEGMENTS = []

NO_INTERIOR = {"L29"}  # song ASR hook-biased at this slot; edges-only span

def add_w(scene, lid, stem, performed=None, song_drop_last=False):
    f0, f1 = line_frames(scene, lid)
    if lid in NO_INTERIOR:
        pairs, how = [], "edges-only (song ASR unreliable at slot)"
    else:
        pairs, how = pair_words(scene, lid, stem, performed, song_drop_last)
        if song_drop_last:
            how += "; final word carried by the following cover piece"
    SEGMENTS.append({"scene": scene, "kind": "W", "label": lid,
                     "take": f"mv29_{stem}.mp4", "take_dir": "fix",
                     "frames": [f0, f1], "pairs": pairs, "pairing": how,
                     "performed": list(performed) if performed is not None
                     else list(PERFORMED[lid])})

def add_c(scene, label, stem, take_dir, c0, c1, f0, f1, note=""):
    SEGMENTS.append({"scene": scene, "kind": "C", "label": label,
                     "take": f"mv29_{stem}.mp4", "take_dir": take_dir,
                     "frames": [f0, f1], "cover_span": [c0, c1],
                     "note": note})

# S01: W L01, W L02 (tail-trimmed by solver), C tail
add_w(1, "L01", FIX_TAKE[1]); add_w(1, "L02", FIX_TAKE[1])
add_c(1, "tail", FIX_TAKE[1], "fix", 7.27, 7.87, 70, 84, "shipped C position analog")
# S02: W L03, C (take tail), W L04
add_w(2, "L03", FIX_TAKE[2])
add_c(2, "gap", FIX_TAKE[2], "fix", 7.90, 7.90 + 26 / 24, 151, 177, "take tail at k=1.0")
add_w(2, "L04", FIX_TAKE[2])
# S03: W L05, W L06
add_w(3, "L05", FIX_TAKE[3]); add_w(3, "L06", FIX_TAKE[3])
# S04: W L07, C (inter-line pause), W L08, C (tail) — the owed scene, real take
add_w(4, "L07", FIX_TAKE[4])
add_c(4, "gap", FIX_TAKE[4], "fix", 4.18, 4.86, 501, 519, "take's own inter-line pause")
add_w(4, "L08", FIX_TAKE[4])
add_c(4, "tail", FIX_TAKE[4], "fix", 8.98, 9.48, 595, 607, "take tail")
# S06, S07: two W each
add_w(6, "L09", FIX_TAKE[6]); add_w(6, "L10", FIX_TAKE[6])
add_w(7, "L11", FIX_TAKE[7]); add_w(7, "L12", FIX_TAKE[7])
# S08: W L13, C (take tail), W L14 (to "talk" onset), C (the performed
# "talk" itself, continuous take), C (post-line tail over the song's
# 2.8s held "talk") — L14 SUNG for the first time; the held final word
# is re-chunked, not warped (5.87 tail ratio in the naive span)
add_w(8, "L13", FIX_TAKE[8])
add_c(8, "gap", FIX_TAKE[8], "fix", 7.08, 7.08 + 20 / 24, 1234, 1254, "take tail at k=1.0")
add_w(8, "L14", FIX_TAKE[8], performed=(4.12, 6.60), song_drop_last=True)
add_c(8, "L14-talk", FIX_TAKE[8], "fix", 6.60, 7.08, 1309, 1321,
      "the take's own performed 'talk', continuous with the W span")
add_c(8, "L14-hold", FIX_TAKE[8], "fix", 7.92, 10.00, 1321, 1377,
      "post-line tail material over the song's held 'talk'")
# S09: C (tail piece), C (gap piece), W L15, W L16
add_c(9, "head-a", FIX_TAKE[9], "fix", 9.26, 10.00, 1377, 1401, "head cover piece 1 (tail material)")
add_c(9, "head-b", FIX_TAKE[9], "fix", 4.76, 5.04, 1401, 1410, "head cover piece 2 (inter-hook pause)")
add_w(9, "L15", FIX_TAKE[9]); add_w(9, "L16", FIX_TAKE[9])
# S10, S12, S13, S14: two W each
add_w(10, "L17", FIX_TAKE[10]); add_w(10, "L18", FIX_TAKE[10])
add_w(12, "L21", FIX_TAKE[12]); add_w(12, "L22", FIX_TAKE[12])
add_w(13, "L23", FIX_TAKE[13]); add_w(13, "L24", FIX_TAKE[13])
add_w(14, "L25", FIX_TAKE[14]); add_w(14, "L26", FIX_TAKE[14])
# S11: W L19, W L20, C tail
add_w(11, "L19", FIX_TAKE[11]); add_w(11, "L20", FIX_TAKE[11])
add_c(11, "tail", FIX_TAKE[11], "fix", 8.40, 8.40 + 14 / 24, 1964, 1978, "take tail at k=1.0")
# S16: W L27 (fix1), W L28 (fix2)
add_w(16, "L27", "s16_fix1"); add_w(16, "L28", "s16_fix2")
# S17: W L29, C (inter-line pause head), W L30
add_w(17, "L29", FIX_TAKE[17])
add_c(17, "gap", FIX_TAKE[17], "fix", 3.92, 3.92 + 19 / 24, 2719, 2738, "take pause at k=1.0")
add_w(17, "L30", FIX_TAKE[17])
# S18: W L31, C (pause), C (tail), W L32
add_w(18, "L31", FIX_TAKE[18])
add_c(18, "gap-a", FIX_TAKE[18], "fix", 4.48, 5.58, 2908, 2935, "inter-line pause")
add_c(18, "gap-b", FIX_TAKE[18], "fix", 8.46, 9.60, 2935, 2962, "take tail")
add_w(18, "L32", FIX_TAKE[18])
# S21: W L39 (into the held "Room"), C (tail over the hold's end), W L40
add_w(21, "L39", FIX_TAKE[21])
add_c(21, "L39-hold", FIX_TAKE[21], "fix", 8.30, 9.30, 3512, 3528,
      "post-performance tail over the end of the song's held 'Room'")
add_w(21, "L40", FIX_TAKE[21])
# S22: two W
add_w(22, "L41", FIX_TAKE[22]); add_w(22, "L42", FIX_TAKE[22])
# S23: W L43, C (pause), C (tail), W L44
add_w(23, "L43", FIX_TAKE[23])
add_c(23, "gap-a", FIX_TAKE[23], "fix", 4.00, 4.46, 3892, 3905, "inter-line pause")
add_c(23, "gap-b", FIX_TAKE[23], "fix", 8.34, 10.00, 3905, 3953, "take tail")
add_w(23, "L44", FIX_TAKE[23])
# S24: W L45, W L46
add_w(24, "L45", FIX_TAKE[24]); add_w(24, "L46", FIX_TAKE[24])
# Carried scenes: shipped plan segments verbatim (linear maps)
for scene in (5, 15, 19, 20, 25):
    for seg in shipped_frames(scene):
        n_out = (seg["frames"][1] - seg["frames"][0]) / FPS
        c0 = seg["take_start"]
        c1 = c0 + n_out / seg["k"]
        stem = seg["take"][5:-4]
        add_c(scene, f"carried-{stem}", stem, "ship", c0, c1,
              seg["frames"][0], seg["frames"][1],
              f"carried unchanged; shipped k={seg['k']}")

SEGMENTS.sort(key=lambda s: s["frames"][0])
for i, s in enumerate(SEGMENTS):
    s["idx"] = i
total = sum(s["frames"][1] - s["frames"][0] for s in SEGMENTS)
assert total == 4445, f"segment frames total {total} != 4445"
for a, b in zip(SEGMENTS, SEGMENTS[1:]):
    assert a["frames"][1] == b["frames"][0], f"frame gap/overlap at {a} -> {b}"
assert SEGMENTS[0]["frames"][0] == 0 and SEGMENTS[-1]["frames"][1] == 4445

# claimed take intervals per take (cut-move clamps)
CLAIMS = {}
for s in SEGMENTS:
    key = (s["take_dir"], s["take"])
    if s["kind"] == "W":
        iv = tuple(s["performed"])
    else:
        iv = tuple(s["cover_span"])
    CLAIMS.setdefault(key, []).append(iv)

# ---------------- solve ----------------
summary = {"spans": [], "segments": []}
hist_vals = []
linear_derivs = []
for s in SEGMENTS:
    f0, f1 = s["frames"]
    s0, s1 = f0 / FPS, f1 / FPS
    label = f"seg{s['idx']:03d}_s{s['scene']:02d}_{s['label']}"
    if s["kind"] == "W":
        key = (s["take_dir"], s["take"])
        nb = [iv for iv in CLAIMS[key]
              if not (abs(iv[0] - s["performed"][0]) < 1e-9
                      and abs(iv[1] - s["performed"][1]) < 1e-9)]
        res = solve_span(label, s["take"], s["pairs"],
                         s["performed"][0], s["performed"][1], s0, s1,
                         10.0, nb)
        assert res is not None, f"{label}: infeasible even after trims"
        tg, yg, fine_d = res.pop("t_grid"), res.pop("y_grid"), res.pop("fine_d")
        # the gate judges the SERIALIZED map (what the renderer eats):
        # recompute the derivative from the rounded grids
        tg_r = np.array([round(float(x), 9) for x in tg])
        yg_r = np.array([round(float(x), 9) for x in yg])
        ft = np.linspace(tg_r[0], tg_r[-1], 20001)
        fine_d = np.diff(np.interp(ft, tg_r, yg_r)) / np.diff(ft)
        assert float(fine_d.min()) >= CAP_LO - 1e-9 and \
            float(fine_d.max()) <= CAP_HI + 1e-9, \
            f"{label}: serialized map out of cap " \
            f"[{fine_d.min()}, {fine_d.max()}]"
        res["capped"] = {"ratio_min": round(float(fine_d.min()), 4),
                         "ratio_max": round(float(fine_d.max()), 4)}
        tg, yg = tg_r, yg_r
        hist_vals.append(fine_d)
        res["idx"] = s["idx"]; res["scene"] = s["scene"]; res["line"] = s["label"]
        res["pairing"] = s["pairing"]
        json.dump(res, open(os.path.join(MAPS, f"seg{s['idx']:03d}_rec.json"), "w"),
                  indent=1)
        json.dump({"seg": s["idx"], "scene": s["scene"], "line": s["label"],
                   "take": s["take"], "take_dir": s["take_dir"],
                   "take_span": res["take_span_used"], "song_span": [s0, s1],
                   "anchors": res["anchors"], "method": res["method"],
                   "t_grid": [round(float(x), 9) for x in tg],
                   "y_grid": [round(float(x), 9) for x in yg]},
                  open(os.path.join(MAPS, f"seg{s['idx']:03d}_capped.json"), "w"))
        summary["spans"].append(res)
        s["map"] = f"seg{s['idx']:03d}_capped.json"
        s["method"] = res["method"]
        s["take_span_used"] = res["take_span_used"]
        worst = max((abs(w["residual_ms"]) for w in res["word_residuals"]
                     if w["residual_ms"] is not None), default=0.0)
        print(f"{label}: W {res['method']} ratios "
              f"[{res['capped']['ratio_min']},{res['capped']['ratio_max']}] "
              f"worst_resid {worst}ms chunks={res['chunk_ratios']}")
    else:
        c0, c1 = s["cover_span"]
        k = (s1 - s0) / (c1 - c0)
        assert CAP_LO - 1e-9 <= k <= CAP_HI + 1e-9, f"{label}: cover k {k} out of cap"
        linear_derivs.append({"label": label, "k": round(k, 4)})
        tg = np.array([c0, c1]); yg = np.array([s0, s1])
        anchors = [{"take_time": c0, "song_time": s0, "kind": "phrase_edge", "word": None},
                   {"take_time": c1, "song_time": s1, "kind": "phrase_edge", "word": None}]
        json.dump({"seg": s["idx"], "scene": s["scene"], "line": s["label"],
                   "take": s["take"], "take_dir": s["take_dir"],
                   "take_span": [c0, c1], "song_span": [s0, s1],
                   "anchors": anchors, "method": "linear (cover/carried)",
                   "t_grid": [round(float(x), 6) for x in tg],
                   "y_grid": [round(float(x), 6) for x in yg]},
                  open(os.path.join(MAPS, f"seg{s['idx']:03d}_capped.json"), "w"))
        json.dump({"label": label, "take": s["take"], "method": "linear",
                   "take_span_used": [c0, c1], "song_span": [s0, s1],
                   "cover_k": round(k, 4), "note": s.get("note", ""),
                   "word_residuals": []},
                  open(os.path.join(MAPS, f"seg{s['idx']:03d}_rec.json"), "w"),
                  indent=1)
        s["map"] = f"seg{s['idx']:03d}_capped.json"
        s["method"] = "linear (cover/carried)"
        s["take_span_used"] = [c0, c1]
        print(f"{label}: C linear k={k:.4f} take [{c0:.2f},{c1:.2f}]")
    summary["segments"].append({k2: s[k2] for k2 in
                                ("idx", "scene", "kind", "label", "take",
                                 "take_dir", "frames", "method",
                                 "take_span_used")})

# ---------------- whole-master warp-slope histogram (GATE) ----------------
all_d = np.concatenate(hist_vals)
bins = np.arange(CAP_LO, CAP_HI + 0.0501, 0.05)
counts, _ = np.histogram(all_d, bins=bins)
hist = {"measure": "final map derivative M' (song s per take s), "
                   "20001-point sample per warp span, all W spans",
        "cap": [CAP_LO, CAP_HI],
        "samples": int(len(all_d)),
        "min": round(float(all_d.min()), 4), "max": round(float(all_d.max()), 4),
        "out_of_cap": int(np.sum((all_d < CAP_LO - 1e-6) | (all_d > CAP_HI + 1e-6))),
        "bins": {f"{bins[k]:.2f}-{bins[k+1]:.2f}": int(counts[k])
                 for k in range(len(counts))},
        "linear_cover_derivatives": linear_derivs,
        "linear_all_in_cap": all(CAP_LO <= d["k"] <= CAP_HI
                                 for d in linear_derivs)}
assert hist["out_of_cap"] == 0, "HISTOGRAM GATE FAIL: out-of-cap derivative"
assert hist["linear_all_in_cap"], "HISTOGRAM GATE FAIL: linear cover out of cap"
hist["gate"] = "PASS"
with open(os.path.join(FIX, "histogram.json.tmp"), "w") as f:
    json.dump(hist, f, indent=1)
json.load(open(os.path.join(FIX, "histogram.json.tmp")))
os.rename(os.path.join(FIX, "histogram.json.tmp"), os.path.join(FIX, "histogram.json"))
summary["histogram_gate"] = hist
with open(os.path.join(FIX, "map_summary.json.tmp"), "w") as f:
    json.dump(summary, f, indent=1)
json.load(open(os.path.join(FIX, "map_summary.json.tmp")))
os.rename(os.path.join(FIX, "map_summary.json.tmp"),
          os.path.join(FIX, "map_summary.json"))
seg_plan = [{k2: s[k2] for k2 in ("idx", "scene", "kind", "label", "take",
                                  "take_dir", "frames", "map", "method",
                                  "take_span_used")}
            for s in SEGMENTS]
with open(os.path.join(FIX, "segment_plan_fix1.json.tmp"), "w") as f:
    json.dump(seg_plan, f, indent=1)
json.load(open(os.path.join(FIX, "segment_plan_fix1.json.tmp")))
os.rename(os.path.join(FIX, "segment_plan_fix1.json.tmp"),
          os.path.join(FIX, "segment_plan_fix1.json"))
print("MAPS_DONE", len(summary["spans"]), "warp spans;",
      len(linear_derivs), "linear maps; histogram gate PASS",
      f"[{hist['min']}, {hist['max']}]")
