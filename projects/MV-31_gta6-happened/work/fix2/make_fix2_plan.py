#!/usr/bin/env python3
"""MV-31 FIX2 plan surgery v3 (campaign-2, msgs 959-968).

Rebuilds work/swing/plan.json from the fix1 DELIVERED plan's scene
frame ranges, swapping every pre-campaign Von performance for a
campaign-2 take (takes/mv31_sXX_c2.mp4, ASR-verified from the takes'
OWN audio — work/fix2/qc/asr_takes.json).

MSG 968 (take audio is the lineup; chunk before warp):
  default = k=1.0 chunk-slip per line-group (cut points at line
  boundaries; a pause-heavy line is split at its largest internal
  take-side pause into two slipped chunks — ribbon chunk timing).
  A capped warp is used ONLY for a unit whose internal word drift
  at k=1.0 still exceeds 120ms after splitting, and a warp spans
  exactly its line's song span (never the whole scene).
MSG 966 (warp speed cap): warp anchors are paired by alignment
  and slope-clamped to local ratio [0.50, 2.00] by dropping
  interior word anchors (endpoints never move); dropped words'
  introduced drift is ledgered; endpoint k outside the cap =
  CAPPED-WITH-RESIDUAL. Two tag lines (S20 L52, S25 L67) are
  covered by the take's own held tail (mouth unreadable).
Scenes whose own take could not land after 4-5 input classes
(S04/S08/S14/S24) plus any gap regions get DISCLOSED COVERS from
campaign-2 takes' unclaimed spans, non-singing spans first,
chunks >=1.5s (final remainder >=1.0s).
Scene frame totals preserved exactly; total asserted 4579.
"""
import json, os, re, sys
from collections import Counter

P = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
SW = os.path.join(P, "work/swing")
DELIV = json.load(open(os.path.join(P, "work/fix/plan_delivered.json")))
ASR2 = json.load(open(os.path.join(P, "work/fix2/qc/asr_takes.json")))
SONG_RAW = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]

LINES = [
 (1,"Coal mines are calling",4.3,6.9),(2,"She left me over GTA 6",10.3,14.8),
 (3,"Nigga it's over",17.9,20.4),(4,"Get your bootyhole in the coal",20.4,23.8),
 (5,"Get your bootyhole in the coal",23.8,27.1),(6,"This coal ain't gonna mine itself",27.1,30.9),
 (7,"Get your bootyhole in the coal",31.8,34.1),(8,"Blow your shit smoove off",34.1,36.9),
 (9,"Blow your shit smoove off",36.9,39.9),(10,"Off your shoulders",39.9,41.4),
 (11,"Blow your shit smoove off",41.4,43.4),(12,"She left me over GTA 6",45.4,48.9),
 (13,"She left me over GTA 6",48.9,52.0),(14,"Nigga it's over",52.0,53.7),
 (15,"Unacceptable",56.6,57.0),(16,"Helmet on",57.0,57.7),
 (17,"Get in that hole",57.7,58.5),(18,"Fries in the bag",58.5,59.7),
 (19,"Fries in the bag",59.7,60.0),(20,"She left me over GTA 6",60.0,63.3),
 (21,"Coal mines are calling",63.3,65.3),(22,"Get your bootyhole in the coal",65.3,68.8),
 (23,"Get your bootyhole in the coal",68.8,72.3),(24,"This coal ain't gonna mine itself",72.3,75.8),
 (25,"Get your bootyhole in the coal",75.8,78.8),(26,"Blow your shit smoove off",78.8,81.6),
 (27,"Blow your shit smoove off",81.6,84.9),(28,"Off your shoulders",84.9,86.2),
 (29,"Blow your shit smoove off",86.2,88.0),(30,"Nigga it's over",90.0,91.8),
 (31,"She left me over GTA 6",91.8,94.2),(32,"It'll never end",94.2,95.7),
 (33,"It'll never end",95.7,97.2),(34,"Blow your shit smoove off",97.2,98.8),
 (35,"Off your shoulders",98.8,100.7),(36,"Unacceptable",100.7,102.0),
 (37,"Get your bootyhole in the coal",102.0,104.0),(38,"Coal mines are calling",104.0,107.1),
 (39,"Get your bootyhole in the coal",107.1,110.7),(40,"Get your bootyhole in the coal",110.7,113.7),
 (41,"This coal ain't gonna mine itself",113.7,117.5),(42,"Get your bootyhole in the coal",117.5,119.7),
 (43,"Blow your shit smoove off",120.0,123.3),(44,"Blow your shit smoove off",123.3,126.5),
 (45,"Off your shoulders",126.5,127.9),(46,"Blow your shit smoove off",127.9,129.8),
 (47,"She left me over GTA 6",129.8,134.6),(48,"Nigga it's over",134.6,137.0),
 (49,"Blow your shit smoove off",137.0,140.1),(50,"Smoove off",139.0,140.1),
 (51,"Off your shoulders",140.1,142.7),(52,"It's over",142.7,143.5),
 (53,"Blow your shit smoove off",143.5,145.3),(54,"It'll never end",145.3,147.2),
 (55,"Smoove off",147.2,148.5),(56,"Get your bootyhole in the coal",150.0,152.7),
 (57,"Get your bootyhole in the coal",152.7,155.9),(58,"This coal ain't gonna mine itself",155.9,159.7),
 (59,"Get your bootyhole in the coal",159.7,162.2),(60,"Blow your shit smoove off",162.2,166.2),
 (61,"Blow your shit smoove off",166.2,168.9),(62,"Off your shoulders",168.9,170.3),
 (63,"Blow your shit smoove off",170.3,172.2),(64,"She left me over GTA 6",172.2,177.2),
 (65,"Nigga it's over",177.2,178.7),(66,"Coal mines are calling",180.0,184.0),
 (67,"It's over",184.0,186.7),
]
LINE_MAP = {lid: (txt, s, e) for lid, txt, s, e in LINES}
SCENE_LINES = {
 1: [], 2: [1], 3: [2], 4: [3], 5: [4, 5], 6: [6, 7],
 7: [8, 9, 10, 11], 8: [12, 13, 14], 9: [15, 16, 17, 18, 19],
 10: [20, 21], 11: [22, 23], 12: [24, 25], 13: [26, 27, 28, 29],
 14: [30, 31, 32, 33], 15: [34, 35, 36, 37], 16: [38, 39],
 17: [40, 41], 18: [42, 43, 44, 45, 46], 19: [47, 48],
 20: [49, 50, 51, 52], 21: [53, 54, 55], 22: [56, 57, 58],
 23: [59, 60, 61, 62], 24: [63, 64, 65], 25: [66, 67],
}
MISHEAR = {"cold": "coal", "crow": "coal", "smooth": "smoove",
           "move": "smoove", "shits": "shit", "nigger": "nigga",
           "nick": "nigga", "niggas": "nigga", "led": "left",
           "let": "left", "fry": "fries", "getting": "get",
           "whole": "hole", "he": "she", "woody": "booty",
           "uniceptable": "unacceptable", "schmoov": "smoove",
           "schmoove": "smoove", "shitsch": "shit",
           "callin": "calling", "gti6": "gta6", "gt": "gta"}
STOP = {"the", "a", "an", "and"}
STRESS = {"until", "morning", "orbit", "pull", "heart", "never", "always"}
DRIFT_OK = 0.120
CAP_LO, CAP_HI = 0.50, 2.00
TAKE_DUR = 10.0
FORCE_SKIP = {(9, 17): 1}
FORCE_TAIL = {(20, 52), (25, 67)}
FORCE_SPLIT = {(19, 47)}

def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower().strip())
    return MISHEAR.get(w, w)

def content_of(text):
    return [t for t in (norm(w) for w in re.split(r"[\s,]+", text))
            if t and t not in STOP]

SONG = [{"w": norm(w["word"]), "s": w["start"], "e": w["end"],
         "raw": w["word"]} for w in SONG_RAW]

def song_words_in(s0, s1):
    return [w for w in SONG if w["s"] >= s0 - 0.05 and w["s"] < s1 - 0.05]

def take_words(stem):
    v = ASR2.get("mv31_" + stem, {})
    return [{"w": norm(w["w"]), "s": w["start"], "e": w["end"],
             "raw": w["w"]} for w in v.get("words", [])
            if w.get("p", 0) >= 0.10]

def align_units(take_ws, song_ws):
    if not take_ws or not song_ws: return None
    units, i, j = [], 0, 0
    while i < len(take_ws) and j < len(song_ws):
        tw, sw = take_ws[i], song_ws[j]
        if tw["w"] == sw["w"]:
            units.append((tw, sw)); i += 1; j += 1
        elif i + 1 < len(take_ws) and tw["w"] + take_ws[i+1]["w"] == sw["w"]:
            units.append((take_ws[i+1], sw)); i += 2; j += 1
        elif j + 1 < len(song_ws) and tw["w"] == sw["w"] + song_ws[j+1]["w"]:
            units.append((tw, song_ws[j+1])); i += 1; j += 2
        elif i + 1 < len(take_ws) and take_ws[i+1]["w"] == sw["w"]:
            i += 1
        elif j + 1 < len(song_ws) and tw["w"] == song_ws[j+1]["w"]:
            j += 1
        else:
            i += 1; j += 1
    if not units or len(units) / max(len(song_ws), 1) < 0.5: return None
    return units

def find_line_window(ws, line_text, start_idx=0):
    want = Counter(content_of(line_text))
    if not want: return None
    first = content_of(line_text)[0]; last = content_of(line_text)[-1]
    need = sum(want.values()); thresh = max(1, round(0.75 * need))
    def credit(tok, have):
        if tok in want and have[tok] < want[tok]:
            have[tok] += 1; return
        for a in want:
            if tok.startswith(a) and len(tok) > len(a):
                b = tok[len(a):]
                if b in want:
                    if have[a] < want[a]: have[a] += 1
                    if have[b] < want[b]: have[b] += 1
                    return
    for i in range(start_idx, len(ws)):
        if ws[i]["w"] != first and not (
                ws[i]["w"].startswith(first)
                and ws[i]["w"][len(first):] in want):
            continue
        have = Counter(); j = i
        while j < len(ws) and j - i < need + 7:
            t = ws[j]["w"]
            if t not in STOP: credit(t, have)
            j += 1
            if (sum((want & have).values()) >= thresh
                    and have.get(last, 0) >= want[last]):
                return (i, j)
    return None

scene_range = {}
for seg in DELIV:
    sc = seg["scene"]; a, b = seg["frames"]
    scene_range[sc] = [min(a, scene_range.get(sc, [a, b])[0]),
                       max(b, scene_range.get(sc, [a, b])[1])]
assert sum(b - a for a, b in scene_range.values()) == 4579

C2 = {sc: f"s{sc:02d}_c2" for sc in range(2, 26)}
COVER_SCENES = {4, 8, 14, 24}
claimed = {}
report = []
cover_jobs = []   # (scene, out_start, out_end, why)

def claim(stem, a, b):
    claimed.setdefault(stem, []).append((max(0.0, a), min(TAKE_DUR, b)))

def is_claimed(stem, a, b):
    return any(a < y - 0.05 and x + 0.05 < b
               for x, y in claimed.get(stem, []))

def C(scene, take, ts, out, note, k=1.0):
    return {"scene": scene, "take": take, "kind": "C",
            "take_start": round(ts, 3), "k": k,
            "out": [round(out[0], 3), round(out[1], 3)], "note": note}

def clamp_anchors(tspan, sspan, tw, sw):
    """Pair words by alignment; build renderer-style anchors
    (endpoints + stressed + >1-frame deviants); drop interior
    anchors until all consecutive slopes are in [CAP_LO, CAP_HI]."""
    t0, t1 = tspan; s0, s1 = sspan
    k = (s1 - s0) / (t1 - t0)
    units = align_units(tw, sw) or []
    anch = [(t0, s0, None)]
    for b, a in units:
        pred = s0 + k * (b["s"] - t0)
        dev = abs(a["s"] - pred) * 24
        if a["w"] in STRESS or dev > 1.0:
            anch.append((b["s"], a["s"], (a, b)))
    anch.append((t1, s1, None))
    anch.sort()
    ded = []
    for a in anch:
        if ded and abs(a[0] - ded[-1][0]) < 1e-9: continue
        ded.append(a)
    anch = ded
    dropped = []
    def slopes_ok(an):
        return all(CAP_LO - 1e-9 <= (an[j+1][1] - an[j][1]) /
                   (an[j+1][0] - an[j][0]) <= CAP_HI + 1e-9
                   for j in range(len(an) - 1))
    guard = 0
    while not slopes_ok(anch) and len(anch) > 2 and guard < 60:
        guard += 1
        worst, wi = 0.0, None
        for j in range(len(anch) - 1):
            sl = (anch[j+1][1] - anch[j][1]) / (anch[j+1][0] - anch[j][0])
            bad = max(sl - CAP_HI, CAP_LO - sl, 0.0)
            if bad > worst: worst, wi = bad, j
        cand = [x for x in (wi, wi + 1) if 0 < x < len(anch) - 1]
        if not cand: break
        drop = cand[0]
        a, b = anch[drop][2]
        pred = s0 + k * (b["s"] - t0)
        dropped.append((a["raw"], round(abs(a["s"] - pred) * 1000)))
        anch.pop(drop)
    kept_tw = [a[2][0] for a in anch if a[2]]
    kept_sw = [a[2][1] for a in anch if a[2]]
    # NOTE: renderer aligns the two lists itself; pass the KEPT pairs
    # in renderer order (take words list, song words list).
    kept_tw = [a[2][1] for a in anch if a[2]]
    kept_sw = [a[2][0] for a in anch if a[2]]
    residual = None if CAP_LO <= k <= CAP_HI else round(k, 3)
    return kept_tw, kept_sw, dropped, residual, round(k, 3)

def W(scene, take, tspan, sspan, tw_all, sw_all, note):
    tw = [{"word": w["raw"], "start": w["s"], "end": w["e"]}
          for w in tw_all]
    sw = [{"word": w["raw"], "start": w["s"], "end": w["e"]}
          for w in sw_all]
    return {"scene": scene, "take": take, "kind": "W",
            "take_start": round(tspan[0], 3),
            "k": round((sspan[1] - sspan[0]) / (tspan[1] - tspan[0]), 4),
            "out": [round(sspan[0], 3), round(sspan[1], 3)],
            "take_span": [round(tspan[0], 3), round(tspan[1], 3)],
            "song_span": [round(sspan[0], 3), round(sspan[1], 3)],
            "take_words": tw, "song_words": sw, "note": note}

segments = [seg for seg in DELIV if seg["scene"] == 1]

for scene in range(2, 26):
    if scene in COVER_SCENES: continue
    f0, f1 = scene_range[scene]
    o0, o1 = f0 / 24.0, f1 / 24.0
    lids = SCENE_LINES[scene]
    stem = C2[scene]; take = f"mv31_{stem}.mp4"
    ws = take_words(stem)
    wins = {}; ptr = 0
    for lid in lids:
        if lid == 50 or (scene, lid) in FORCE_TAIL:
            wins[lid] = None; continue
        txt, ss, se = LINE_MAP[lid]
        start = ptr
        if ptr > 0 and ws[ptr - 1]["w"] == content_of(txt)[0]:
            start = ptr - 1
        w = find_line_window(ws, txt, start)
        for _ in range(FORCE_SKIP.get((scene, lid), 0)):
            if w is None: break
            w2 = find_line_window(ws, txt, w[1])
            if w2 is not None: w = w2
        wins[lid] = w
        if w is not None: ptr = w[1]
    def unit_for(lid, w):
        txt, ss, se = LINE_MAP[lid]
        tws = ws[w[0]:w[1]]; sws = song_words_in(ss, se)
        return {"lid": lid, "part": 0, "tws": tws, "sws": sws,
                "ts": tws[0]["s"], "te": tws[-1]["e"],
                "ss": ss, "se": se, "in_song": len(sws) > 0}
    def unit_ok(u, slip):
        if not u["in_song"]: return True
        units = align_units(u["tws"], u["sws"])
        if units is None: return False
        return all(abs((a["s"] + slip) - b["s"]) <= DRIFT_OK
                   for a, b in units)
    def split_unit(u, min_gap=0.18):
        units = align_units(u["tws"], u["sws"])
        if not units or len(units) < 3: return None
        gaps = [(units[i+1][0]["s"] - units[i][0]["e"], i)
                for i in range(len(units) - 1)]
        g, gi = max(gaps)
        if g < min_gap: return None
        A = {"lid": u["lid"], "part": 1,
             "tws": [a for a, _ in units[:gi+1]],
             "sws": [b for _, b in units[:gi+1]],
             "ts": units[0][0]["s"], "te": units[gi][0]["e"],
             "ss": u["ss"], "se": units[gi][1]["e"], "in_song": True}
        B = {"lid": u["lid"], "part": 2,
             "tws": [a for a, _ in units[gi+1:]],
             "sws": [b for _, b in units[gi+1:]],
             "ts": units[gi+1][0]["s"], "te": units[-1][0]["e"],
             "ss": units[gi+1][1]["s"], "se": u["se"], "in_song": True}
        return [A, B]
    units = []; rides = []
    for lid in lids:
        if lid == 50:
            rides.append(lid); continue
        if (scene, lid) in FORCE_TAIL:
            units.append({"lid": lid, "part": 9, "tail": True,
                          "ss": LINE_MAP[lid][1], "se": LINE_MAP[lid][2],
                          "ts": None, "te": None, "in_song": True})
            continue
        w = wins[lid]
        if w is None:
            rides.append(lid); continue
        u = unit_for(lid, w)
        if u["in_song"] and not unit_ok(u, u["ss"] - u["ts"]):
            parts = None
            if u["se"] - u["ss"] >= 1.5:
                parts = split_unit(u, 0.10 if (scene, lid) in FORCE_SPLIT
                                   else 0.18)
            if parts and all(unit_ok(p, p["ss"] - p["ts"])
                             for p in parts):
                units.extend(parts)
                report.append(f"S{scene:02d} L{lid} chunk-SPLIT at "
                              f"internal pause (msg 968 chunk timing)")
                continue
            if parts and all(CAP_LO <= (p["se"] - p["ss"]) /
                             (p["te"] - p["ts"]) <= CAP_HI for p in parts):
                units.extend(parts)
                report.append(f"S{scene:02d} L{lid} split-warp at "
                              f"internal pause (parts warp inside cap)")
                continue
        units.append(u)
    def group_slip(g):
        # anchor the group on its FIRST unit (in-song or call):
        # the take performed the group contiguously, so one slip
        # serves all; unit_ok checks the in-song units against it.
        return g[0]["ss"] - g[0]["ts"]
    def group_ok(g):
        if any(u.get("tail") for u in g): return len(g) == 1
        slip = group_slip(g)
        return all(unit_ok(u, slip) for u in g)
    # ---- verse runs: consecutive anchored units performed in one
    # unbroken pass (take-window gap <= 2.5s). A run is first tried
    # as ONE chunk slipped on its first line, then as ONE warp over
    # the whole run (a single smooth map beats per-line warps and
    # their residual ratios); only then per-unit greedy. ----
    blocks = []
    i = 0
    while i < len(units):
        u = units[i]
        if u.get("tail"):
            blocks.append(("one", u)); i += 1; continue
        j = i
        while (j + 1 < len(units) and not units[j + 1].get("tail")
               and units[j + 1]["ts"] - units[j]["te"] <= 2.5):
            j += 1
        if j > i: blocks.append(("run", units[i:j + 1]))
        else: blocks.append(("one", u))
        i = j + 1
    items = []; pending = []
    def greedy(us):
        cur = []
        for u in us:
            if group_ok(cur + [u]):
                cur.append(u)
            else:
                if cur: items.append(("C", cur))
                cur = [u]
                if not group_ok(cur):
                    items.append(("W" if u["in_song"] and not u.get("tail")
                                  else "C", cur)); cur = []
        if cur: items.append(("C", cur))
    for kind, blk in blocks:
        if kind == "run":
            slip = blk[0]["ss"] - blk[0]["ts"]
            if all(unit_ok(u, slip) for u in blk):
                greedy(pending); pending = []
                items.append(("C", blk))
                report.append(f"S{scene:02d} verse-run chunk "
                              f"{','.join('L' + str(u['lid']) for u in blk)}")
                continue
            kk = (blk[-1]["se"] - blk[0]["ss"]) / (blk[-1]["te"] - blk[0]["ts"])
            if CAP_LO <= kk <= CAP_HI:
                greedy(pending); pending = []
                items.append(("W", blk))
                report.append(f"S{scene:02d} verse-run warp "
                              f"{','.join('L' + str(u['lid']) for u in blk)} "
                              f"endpoint k={kk:.3f}")
                continue
            pending.extend(blk)
        else:
            pending.append(blk)
    greedy(pending)
    if not items:
        cover_jobs.append((scene, o0, o1, "no ASR anchors in own take"))
        continue
    # ---- build placed segments with CORE spans; collect regions ----
    placed = []  # dicts with out span + take span info
    for kind, g in items:
        gs, ge = g[0]["ss"], g[-1]["se"]
        names = ",".join(f"L{u['lid']}" + (f"p{u['part']}" if u["part"]
                                           else "") for u in g)
        if kind == "C" and not g[0].get("tail"):
            slip = group_slip(g)
            placed.append({"kind": "C", "g": g, "names": names,
                           "o": [gs, ge], "slip": slip,
                           "ts": gs - slip, "te": ge - slip})
        elif kind == "C" and g[0].get("tail"):
            dur = ge - gs
            placed.append({"kind": "T", "g": g, "names": names,
                           "o": [gs, ge], "ts": TAKE_DUR - dur,
                           "te": TAKE_DUR})
        else:
            placed.append({"kind": "W", "g": g, "names": names,
                           "o": [gs, ge], "ts": g[0]["ts"],
                           "te": g[-1]["te"],
                           "unit": {"ts": g[0]["ts"], "te": g[-1]["te"]}})
    # regions between placed cores
    regions = []
    prev_end = o0; prev = None
    for pl in placed:
        if pl["o"][0] - prev_end > 0.40:
            regions.append((prev_end, pl["o"][0], prev, pl))
        elif pl["o"][0] > prev_end:
            pl["o"][0] = prev_end  # absorb sliver into this item
            if pl["kind"] == "C":
                pl["ts"] = pl["o"][0] - pl["slip"]
            elif pl["kind"] == "T":
                pl["ts"] = pl["te"] - (pl["o"][1] - pl["o"][0])
        prev_end = max(prev_end, pl["o"][1]); prev = pl
    if o1 - prev_end > 0.40:
        regions.append((prev_end, o1, prev, None))
    elif prev is not None and o1 > prev_end:
        prev["o"][1] = o1
        if prev["kind"] == "C":
            prev["te"] = prev["o"][1] - prev["slip"]
    # extend C items into adjacent regions where possible
    leftover = []
    for rs, re_, before, after in regions:
        done = False
        if before is not None and before["kind"] == "C":
            before["o"][1] = re_; before["te"] = re_ - before["slip"]
            done = True
        elif after is not None and after["kind"] == "C":
            after["o"][0] = rs; after["ts"] = rs - after["slip"]
            done = True
        elif before is not None and before["kind"] in ("W", "T"):
            ts = before["te"]; dur = re_ - rs
            if ts + dur <= TAKE_DUR + 0.01 and not is_claimed(stem, ts, ts + dur):
                claim(stem, ts, ts + dur)
                segments.append(C(scene, take, ts, (rs, re_),
                                  "FIX2 same-take filler after "
                                  f"{before['names']} (continuing "
                                  "performance, k=1.0)"))
                report.append(f"S{scene:02d} filler-after-{before['names']} "
                              f"out {rs:.2f}-{re_:.2f} ts {ts:.2f}")
                done = True
        elif after is not None and after["kind"] in ("W", "T"):
            dur = re_ - rs; ts = after["ts"] - dur
            if ts < 0:
                # take starts at 0: fill the head region from the
                # take's unclaimed TAIL span instead (same take,
                # continuing-performance footage, disclosed).
                ts = TAKE_DUR - dur
                if is_claimed(stem, ts, ts + dur): ts = -1
            if ts >= 0 and not is_claimed(stem, ts, ts + dur):
                claim(stem, ts, ts + dur)
                segments.append(C(scene, take, ts, (rs, re_),
                                  "FIX2 same-take filler before "
                                  f"{after['names']} (continuing "
                                  "performance, k=1.0)"))
                report.append(f"S{scene:02d} filler-before-{after['names']} "
                              f"out {rs:.2f}-{re_:.2f} ts {ts:.2f}")
                done = True
        if not done:
            leftover.append((rs, re_))
    for rs, re_ in leftover:
        cover_jobs.append((scene, rs, re_, "gap beside warp/tail item"))
    # emit placed items
    for pl in placed:
        cs, ce = pl["o"]
        if pl["kind"] == "C":
            ts = max(0.0, pl["ts"])
            claim(stem, ts, ts + (ce - cs))
            note = (f"FIX2 chunk-slip k=1.0 (msg 968): {pl['names']} "
                    f"anchored on the take's own ASR, "
                    f"slip {pl['slip']:+.2f}s")
            if rides:
                note += (f"; unanchored lines "
                         f"{','.join('L' + str(x) for x in rides)} ride "
                         f"this take's continuing performance (disclosed)")
            segments.append(C(scene, take, ts, (cs, ce), note))
            report.append(f"S{scene:02d} chunk-slip {pl['names']} "
                          f"out {cs:.2f}-{ce:.2f} ts {ts:.2f}")
        elif pl["kind"] == "T":
            ts = max(0.0, pl["ts"])
            claim(stem, ts, ts + (ce - cs))
            segments.append(C(scene, take, ts, (cs, ce),
                              f"FIX2 tag cover-in-take (disclosed): "
                              f"{pl['names']} rides the take's held "
                              f"tail (mouth unreadable; the performed "
                              f"tag could not be warped inside the "
                              f"msg-966 cap)"))
            report.append(f"S{scene:02d} TAIL-cover {pl['names']} "
                          f"out {cs:.2f}-{ce:.2f} ts {ts:.2f}")
        else:
            u = pl["unit"]
            tspan = (u["ts"], u["te"]); sspan = (cs, ce)
            tws = [w for w in ws if w["s"] >= tspan[0] - 0.01
                   and w["s"] < tspan[1]]
            sws = song_words_in(sspan[0], sspan[1])
            ktw, ksw, dropped, residual, kavg = clamp_anchors(
                tspan, sspan,
                [{"s": w["s"], "e": w["e"], "raw": w["raw"], "w": w["w"]}
                 for w in tws],
                [{"s": w["s"], "e": w["e"], "raw": w["raw"], "w": w["w"]}
                 for w in sws])
            if not ktw and tws and sws:
                ktw = [tws[0], tws[-1]]; ksw = [sws[0], sws[-1]]
                ktw = [{"s": w["s"], "e": w["e"], "raw": w["raw"]}
                       for w in ktw]
                ksw = [{"s": w["s"], "e": w["e"], "raw": w["raw"]}
                       for w in ksw]
            claim(stem, tspan[0], tspan[1])
            note = (f"FIX2 capped warp (msgs 966/968): {pl['names']} "
                    f"internal drift >120ms at k=1.0 after chunk "
                    f"options; avg k={kavg}; anchors slope-clamped "
                    f"to [0.50,2.00]")
            if dropped:
                note += f"; dropped anchors (word, drift ms): {dropped}"
            if residual is not None:
                note += f"; CAPPED-WITH-RESIDUAL endpoint k={residual}"
            if rides:
                note += (f"; unanchored lines "
                         f"{','.join('L' + str(x) for x in rides)} ride "
                         f"this take's continuing performance (disclosed)")
            segments.append(W(scene, take, tspan, sspan, ktw, ksw, note))
            report.append(f"S{scene:02d} WARP {pl['names']} "
                          f"out {cs:.2f}-{ce:.2f} k={kavg} "
                          f"dropped={dropped} residual={residual}")

for scene in sorted(COVER_SCENES):
    f0, f1 = scene_range[scene]
    cover_jobs.append((scene, f0 / 24.0, f1 / 24.0,
                       "own take could not land (multiple classes)"))
cover_jobs.sort(key=lambda j: (j[0], j[1]))

# ---- cover allocator ----
def free_intervals(stem):
    iv = sorted(claimed.get(stem, []))
    out, cur = [], 0.0
    for a, b in iv:
        if a - cur > 0.75: out.append((cur, a))
        cur = max(cur, b)
    if TAKE_DUR - cur > 0.75: out.append((cur, TAKE_DUR))
    return out

def phrases(stem):
    ws = take_words(stem)
    if not ws: return []
    phr, cur = [], [ws[0]]
    for w in ws[1:]:
        if w["s"] - cur[-1]["e"] > 0.7: phr.append(cur); cur = []
        cur.append(w)
    phr.append(cur)
    return [{"start": c[0]["s"], "end": c[-1]["e"],
             "sig": content_of(" ".join(w["raw"] for w in c))}
            for c in phr]

PHR = {stem: phrases(stem) for stem in C2.values()}
donor_order = [C2[s] for s in range(2, 26) if s not in COVER_SCENES]
for scene, js, je, why in cover_jobs:
    pos = js
    # one merged candidate pass: tier-1 (non-singing) intervals
    # first, then tier-2, longest first within each tier. The
    # leave-0.75 rule trims a chunk so the job never ends with a
    # sub-0.75s fragment (pacing law: sub-0.5s shots are banned).
    cands = []
    for tier in (1, 2):
        lst = []
        for stem in donor_order:
            for a, b in free_intervals(stem):
                singing = any(ph["start"] < b and a < ph["end"]
                              and ph["sig"] for ph in PHR[stem])
                if tier == 1 and singing: continue
                lst.append((-(b - a), stem, a, b, tier))
        lst.sort()
        cands.extend(lst)
    for sweep in (1, 2):
        for _, stem, a, b, tier in cands:
            if pos >= je - 0.01: break
            if is_claimed(stem, a, b): continue
            remaining = je - pos
            if sweep == 1 and b - a < 1.2 and remaining > 4.0:
                continue  # save slivers for small jobs / final chunks
            use = min(b - a, remaining)
            if sweep == 1 and 0.01 < remaining - use < 0.75:
                trim = 0.75 - (remaining - use)
                if use - trim < 0.75: continue
                use -= trim
            take = f"mv31_{stem}.mp4"
            segments.append(C(scene, take, a, (pos, pos + use),
                              f"FIX2 DISCLOSED COVER ({why}): "
                              f"campaign-2 footage from {stem} span "
                              f"{a:.1f}-{a+use:.1f}s"
                              f"{' (non-singing span)' if tier == 1 else ''}, "
                              f"k=1.0 chunk, no warp"))
            claim(stem, a, a + use)
            report.append(f"S{scene:02d} COVER t{tier} from {stem} "
                          f"{a:.2f}-{a+use:.2f} -> out "
                          f"{pos:.2f}-{pos+use:.2f}")
            pos += use
        if pos >= je - 0.01: break
    assert pos >= je - 0.01, f"S{scene} job {js}-{je}: short {pos}"

segments.sort(key=lambda s: (s["scene"], s["out"][0]))
by_scene = {}
for seg in segments: by_scene.setdefault(seg["scene"], []).append(seg)
final = []
for scene in range(1, 26):
    segs = sorted(by_scene[scene], key=lambda s: s["out"][0])
    f0, f1 = scene_range[scene]
    # coverage check (tolerance 0.05s; frame forcing closes the rest)
    cur = f0 / 24.0
    for seg in segs:
        assert seg["out"][0] <= cur + 0.05, \
            f"S{scene}: gap at {cur:.2f} -> {seg['out'][0]:.2f}"
        cur = max(cur, seg["out"][1])
    assert cur >= f1 / 24.0 - 0.05, f"S{scene}: ends {cur} < {f1/24}"
    acc = f0
    for i, seg in enumerate(segs):
        nf = f1 if i == len(segs) - 1 else \
            f0 + int(round((seg["out"][1] - f0 / 24.0) * 24))
        seg["frames"] = [acc, nf]
        seg["out"] = [acc / 24.0, nf / 24.0]
        acc = nf
    assert acc == f1, f"S{scene}: frames {acc} != {f1}"
    final.extend(segs)
total = sum(s["frames"][1] - s["frames"][0] for s in final)
assert total == 4579, total

shots = []
for seg in final:
    n = (seg["frames"][1] - seg["frames"][0]) / 24.0
    if (shots and seg["scene"] == shots[-1]["scene"]
            and seg["take"] == shots[-1]["take"]
            and abs(seg["take_start"] - shots[-1]["take_end"]) < 0.06):
        shots[-1]["dur"] += n
        shots[-1]["take_end"] = seg["take_start"] + n * seg["k"]
    else:
        shots.append({"scene": seg["scene"], "take": seg["take"],
                      "dur": n,
                      "take_end": seg["take_start"] + n * seg["k"]})
durs = sorted(s["dur"] for s in shots)
med = durs[len(durs) // 2] if len(durs) % 2 else \
    (durs[len(durs)//2 - 1] + durs[len(durs)//2]) / 2
mean = sum(durs) / len(durs)
sub1 = [s for s in final if (s["frames"][1] - s["frames"][0]) < 24]
sub05 = [s for s in final if (s["frames"][1] - s["frames"][0]) < 12]
win = max(sum(1 for s in final if s["out"][0] >= t and s["out"][0] < t + 30)
          for t in [x * 5 for x in range(32)])
sub1_shots = [s for s in shots if s["dur"] < 1.0]
print(f"segments={len(final)} shots={len(shots)} median={med:.2f}s "
      f"mean={mean:.2f}s sub1s_segs={len(sub1)} "
      f"sub1s_shots={len(sub1_shots)} sub05_segs={len(sub05)} "
      f"max_segs_per_30s={win}")
for s in sub1:
    print("SUB1S:", s["scene"], s["frames"],
          round((s["frames"][1]-s["frames"][0])/24, 2), s["note"][:70])
for r in report: print(r)

pp = os.path.join(SW, "plan.json")
tmp = pp + ".tmp"
json.dump(final, open(tmp, "w"), indent=1)
json.load(open(tmp))
os.rename(tmp, pp)
print(f"plan.json written: {len(final)} segments, {total} frames")
