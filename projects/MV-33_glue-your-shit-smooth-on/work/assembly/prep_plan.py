#!/usr/bin/env python3
"""MV-33 assembly prep v2: word pairings (forced-alignment inputs) +
the 46-unit segment plan.

v2 changes (from the v1 map run's drift table — see ASSEMBLY_LOG):
- WARP take spans are COMPUTED from the performed word data: start =
  first onset - 0.04 (plus song head room), end = last onset +
  tail_song / mean-ratio, clamped to the take. v1's full-take spans
  forced large edge drifts (infeasible head/tail chunks).
- S13 paired from distil-large-v3 wholesale (adjudicated: large-v3's
  L24->L25 chunks are infeasible (0.39 / 2.88); distil's are uniformly
  feasible and the texts agree verbatim).
- S26 split into two WARP units at the take's silent gap (re-chunk).
- Drop list: words carried by the map, excluded from anchors AND QP
  penalties — only where a >=1.0 s sustained take token merges the
  next word's space (S16 is/not, S19b is, S21 is/not, S25 L62 is/not,
  S17 to). Dropped words are still rendered + realized-error measured.
- S20 WARP span extended to 8.44 (covers the performed repeat window);
  its cover unit starts at 8.44 (no frame overlap).
"""
import json, os

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = os.path.join(P, "work", "assembly")
FPS = 24.0

LINES = [
 (1,12.64,16.28,"The coal mines are calling, good sir"),
 (2,17.68,20.58,"It is not over"),
 (3,21.70,27.20,"Pray, glue your shit smooth on"),
 (4,30.08,32.50,"They declared the matter finished"),
 (5,32.50,34.24,"They bid me pack and depart"),
 (6,34.24,36.58,"I pressed the tube to the forehead"),
 (7,36.58,39.08,"And glued that shit smooth on"),
 (8,39.08,40.92,"Nigga, it is not over"),
 (9,40.92,42.76,"Nigga, it is not over"),
 (10,42.76,45.30,"Kindly place your bootyhole in the coal"),
 (11,45.30,47.92,"This coal shall not mine itself"),
 (12,47.92,50.20,"The coal mines are calling"),
 (13,50.20,52.66,"It is not over"),
 (14,55.50,57.80,"Glue your shit smooth on"),
 (15,57.80,59.70,"Glue your shit smooth on"),
 (16,59.70,61.70,"Apply it directly to the forehead"),
 (17,61.70,63.78,"Smooth on, smooth on"),
 (18,63.78,65.82,"Blow your shit shmoove off"),
 (19,65.82,67.90,"Then glue that shit back on"),
 (20,67.90,70.08,"Nigga, it is not over"),
 (21,70.08,72.04,"Nigga, it is not over"),
 (22,72.04,74.18,"Get your bootyhole in the coal"),
 (23,74.18,76.38,"It is not over"),
 (24,79.86,82.38,"Fries in the bag, as before"),
 (25,83.30,86.62,"The same as every shift"),
 (26,86.62,91.48,"They advised me to go home"),
 (27,91.48,95.24,"I glued that shit smooth on"),
 (28,95.24,96.64,"Nigga, it is not over"),
 (29,96.64,98.16,"Nigga, it is not over"),
 (30,98.16,100.00,"Spread them cheeks wide"),
 (31,100.00,100.64,"Coal inside"),
 (32,100.64,102.46,"It is not over"),
 (33,102.46,104.76,"The coal mines are calling"),
 (34,104.76,107.06,"It is not over"),
 (35,109.82,111.88,"Glue your shit smooth on"),
 (36,111.88,114.00,"Glue your shit smooth on"),
 (37,114.00,116.08,"Apply it directly to the forehead"),
 (38,116.08,118.50,"Smooth on, smooth on"),
 (39,118.56,120.40,"Blow your shit shmoove off"),
 (40,120.46,122.40,"Then glue that shit back on"),
 (41,122.46,124.60,"Nigga, it is not over"),
 (42,124.60,126.60,"Nigga, it is not over"),
 (43,126.62,129.00,"Get your bootyhole in the coal"),
 (44,129.02,130.70,"It is not over"),
 (45,130.70,131.80,"Smooth on"),
 (46,131.80,132.96,"Smooth on"),
 (47,132.96,134.32,"Glue your shit smooth on"),
 (48,137.12,138.58,"It is not over"),
 (49,138.58,140.12,"Nigga, it is not over"),
 (50,140.12,141.60,"Shmoove off"),
 (51,141.60,143.30,"Then smooth on"),
 (52,143.30,146.68,"It is not over"),
 (53,155.18,157.14,"Glue your shit smooth on"),
 (54,157.14,159.28,"Glue your shit smooth on"),
 (55,159.28,161.52,"Apply it directly to the forehead"),
 (56,161.52,163.64,"Smooth on, smooth on"),
 (57,163.64,165.60,"Blow your shit shmoove off"),
 (58,165.60,167.64,"Then glue that shit back on"),
 (59,167.64,169.84,"Nigga, it is not over"),
 (60,169.84,171.94,"Nigga, it is not over"),
 (61,171.94,174.04,"Get your bootyhole in the coal"),
 (62,174.04,176.30,"It is not over"),
 (63,176.30,179.18,"The coal mines are calling"),
 (64,179.18,181.62,"It is not over"),
 (65,181.62,187.58,"Glue your shit smooth on"),
]
LINE = {n: (a, b, t) for n, a, b, t in LINES}
REPEAT = (135.14, 136.96, "Glue your shit smooth on")

SW = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
song_line_words = {}
for n, a, b, _ in LINES:
    hi = 135.14 if n == 47 else b
    song_line_words[n] = [{"word": w["w"], "start": w["start"], "end": w["end"]}
                          for w in SW if a <= w["start"] < hi]
song_repeat_words = [{"word": w["w"], "start": w["start"], "end": w["end"]}
                     for w in SW if 135.14 <= w["start"] < 137.12]

def g7_words(qcdir, checkpoint="large-v3", base="qc"):
    root = os.path.join(P, "work", base) if base == "qc" else os.path.join(A, "asr")
    g = json.load(open(os.path.join(root, qcdir, "g7.json")))
    return [{"word": w["w"].strip(), "start": w["start"], "end": w["end"]}
            for r in g["checkpoints"][checkpoint] for w in r["words"]]

TAKE = {
 "S02": g7_words("s02_t1", base="asr"), "S03": g7_words("s03_t1"),
 "S04": g7_words("s04_t1"), "S05a": g7_words("s05a_t1"),
 "S06": g7_words("s06_t2"), "S07": g7_words("s07_t1"),
 "S09": g7_words("s09_t1"), "S10": g7_words("s10_t1"),
 "S11": g7_words("s11_t1"), "S12": g7_words("s12_t1_redelivery"),
 "S13": g7_words("s13_t1", "distil-large-v3"),  # adjudicated (see header)
 "S14": g7_words("s14_t2"),
 "S15": g7_words("s15_t2"), "S16": g7_words("s16_t1"),
 "S17": g7_words("s17_t1"), "S18": g7_words("s18_t1"),
 "S19": g7_words("s19_t1"), "S20": g7_words("s20_t1"),
 "S21": g7_words("s21_t1"), "S23": g7_words("s23_t2"),
 "S24": g7_words("s24_t1"), "S25": g7_words("s25_t1"),
 "S27A": g7_words("s27_a_t1"),
}
_s26a = g7_words("s26_t1", "large-v3")
_s26b = g7_words("s26_t1", "distil-large-v3")
TAKE["S26_L63"] = _s26a[:5]
TAKE["S26_L64"] = _s26b[5:9]

def model_pass(line_no, t_lo, t_hi):
    sw = song_line_words[line_no]
    a, b = LINE[line_no][0], LINE[line_no][1]
    return [{"word": w["word"],
             "start": round(t_lo + (w["start"] - a) / (b - a) * (t_hi - t_lo), 3),
             "end": None, "modelled": True} for w in sw]
TAKE["S08_L14"] = model_pass(14, 0.00, 1.85)
TAKE["S08_L15"] = model_pass(15, 1.95, 3.45)

LINE_TAKE = {
 1: ("S02", (0, 7)), 2: ("S02", (7, 11)), 3: ("S03", None),
 4: ("S04", (0, 5)), 5: ("S04", (5, 11)),
 6: ("S05a", (0, 7)), 7: ("S05a", (7, 13)),
 10: ("S06", (0, 8)), 11: ("S06", (8, 14)),
 12: ("S07", (0, 5)), 13: ("S07", (5, 9)),
 14: ("S08_L14", None), 15: ("S08_L15", None),
 16: ("S09", None),
 17: ("S10", (0, 4)), 18: ("S10", (4, 9)), 19: ("S10", (9, 15)),
 22: ("S11", None), 23: ("S12", (3, 7)),
 24: ("S13", (0, 6)), 25: ("S13", (6, 11)),
 26: ("S14", (0, 6)), 27: ("S14", (6, 12)),
 30: ("S15", (0, 4)), 31: ("S15", (4, 6)), 32: ("S15", (6, 10)),
 33: ("S16", (0, 5)), 34: ("S16", (5, 9)),
 35: ("S17", (0, 5)), 36: ("S17", (5, 10)), 37: ("S17", (10, 16)),
 38: ("S18", (0, 4)), 39: ("S18", (4, 9)), 40: ("S18", (9, 15)),
 43: ("S19", (0, 7)), 44: ("S19", (7, 11)),
 45: ("S20", (0, 2)), 46: ("S20", (2, 4)), 47: ("S20", (4, 9)),
 50: ("S21", (0, 2)), 51: ("S21", (2, 5)), 52: ("S21", (5, 9)),
 53: ("S23", (0, 5)), 54: ("S23", (5, 10)),
 55: ("S24", (0, 6)), 56: ("S24", (6, 10)), 58: ("S24", (14, 20)),
 61: ("S25", (0, 7)), 62: ("S25", (7, 11)),
 63: ("S26_L63", None), 64: ("S26_L64", None),
 65: ("S27A", (1, 6)),
}
_t57 = TAKE["S24"][10:14]
_s57 = song_line_words[57]
PAIR57 = [{"word": _s57[0]["word"], "song_start": _s57[0]["start"],
           "take_start": _t57[0]["start"]},
          {"word": _s57[1]["word"], "song_start": _s57[1]["start"],
           "take_start": _t57[1]["start"]},
          {"word": _s57[2]["word"], "song_start": _s57[2]["start"],
           "take_start": _t57[2]["start"]},
          {"word": _s57[3]["word"], "song_start": _s57[3]["start"],
           "take_start": 6.14},
          {"word": _s57[4]["word"], "song_start": _s57[4]["start"],
           "take_start": _t57[3]["start"]}]

def pairs_for_lines(line_nos):
    sw, tw = [], []
    for n in line_nos:
        if n == 57:
            for p in PAIR57:
                sw.append({"word": p["word"], "start": p["song_start"]})
                tw.append({"word": p["word"], "start": p["take_start"]})
            continue
        key, sl = LINE_TAKE[n]
        tt = TAKE[key] if sl is None else TAKE[key][sl[0]:sl[1]]
        ss = song_line_words[n]
        assert len(tt) == len(ss), \
            f"line {n}: take tokens {len(tt)} != song tokens {len(ss)}"
        for s_w, t_w in zip(ss, tt):
            sw.append({"word": s_w["word"], "start": s_w["start"]})
            tw.append({"word": t_w["word"], "start": t_w["start"]})
    return sw, tw

TAKE_LEN = {"mv33_s01_a1_t1.mp4": 10.0, "mv33_s01_a2_t1.mp4": 10.0,
            "mv33_s01_b_t1.mp4": 10.0, "mv33_s02_t1.mp4": 10.0,
            "mv33_s03_t1.mp4": 10.0, "mv33_s04_t1.mp4": 5.0,
            "mv33_s05a_t1.mp4": 5.0, "mv33_s06_t2.mp4": 10.0,
            "mv33_s07_t1.mp4": 10.0, "mv33_s08_t1.mp4": 5.0,
            "mv33_s09_t1.mp4": 5.0, "mv33_s10_t1.mp4": 10.0,
            "mv33_s11_t1.mp4": 10.0, "mv33_s12_t1.mp4": 10.0,
            "mv33_s13_t1.mp4": 10.0, "mv33_s14_t2.mp4": 10.0,
            "mv33_s15_t2.mp4": 10.0, "mv33_s16_t1.mp4": 10.0,
            "mv33_s17_t1.mp4": 10.0, "mv33_s18_t1.mp4": 10.0,
            "mv33_s19_t1.mp4": 10.0, "mv33_s20_t1.mp4": 10.0,
            "mv33_s21_t1.mp4": 10.0, "mv33_s22_t1.mp4": 10.0,
            "mv33_s23_t2.mp4": 10.0, "mv33_s24_t1.mp4": 10.0,
            "mv33_s25_t1.mp4": 10.0, "mv33_s26_t1.mp4": 10.0,
            "mv33_s27_a_t1.mp4": 10.0, "mv33_s27_b_t1.mp4": 10.0}

def warp_span(take_file, ssp, lines, override=None):
    """Compute the take span from the performed words (v2 rule)."""
    sw, tw = pairs_for_lines(lines)
    s0, s1 = ssp
    f_on = tw[0]["start"]
    l_on = tw[-1]["start"]
    l_end = max((w["end"] or w["start"]) for w in
                [TAKE[LINE_TAKE[n][0]] if LINE_TAKE[n][1] is None
                 else TAKE[LINE_TAKE[n][0]][LINE_TAKE[n][1][0]:LINE_TAKE[n][1][1]]
                 for n in lines for w in (TAKE[LINE_TAKE[n][0]] if False else [])] ) \
        if False else None
    # last performed end: max end over the paired take tokens' source lists
    ends = []
    for n in lines:
        if n == 57:
            ends.append(_t57[-1]["end"])
            continue
        key, sl = LINE_TAKE[n]
        tt = TAKE[key] if sl is None else TAKE[key][sl[0]:sl[1]]
        ends += [w["end"] for w in tt if w.get("end")]
    l_end = max(ends) if ends else l_on + 0.4
    perf = max(l_end - f_on, 0.1)
    rbar = min(max((s1 - s0) / perf, 0.5), 2.0)
    head_song = sw[0]["start"] - s0
    tail_song = s1 - sw[-1]["start"]
    t_start = max(0.0, f_on - max(head_song / rbar, 0.04))
    t_end = min(TAKE_LEN[take_file], l_on + tail_song / rbar)
    t_end = max(t_end, l_end + 0.05)
    # feasibility floors/ceilings on the mean ratio (box [0.50, 2.00],
    # with margin): a much-shorter performance needs enough tail room,
    # a much-longer one must not overrun the mean floor.
    t_end = max(t_end, t_start + (s1 - s0) / 1.9)
    t_end = min(t_end, t_start + (s1 - s0) / 0.51)
    t_end = min(t_end, TAKE_LEN[take_file])
    if override:
        t_start, t_end = override
    mean = (s1 - s0) / (t_end - t_start)
    assert 0.50 <= mean <= 2.00, \
        f"{take_file} lines {lines}: mean ratio {mean:.3f} infeasible"
    return [round(t_start, 3), round(t_end, 3)]

# (scene, kind, take, song_span, lines, take_override, drop_idx)
SEG = [
 ("S01-A1","PLAIN","mv33_s01_a1_t1.mp4",(0.00,4.21),[],(0.00,4.21),[]),
 ("S01-A2","PLAIN","mv33_s01_a2_t1.mp4",(4.21,8.42),[],(0.00,4.21),[]),
 ("S01-B","PLAIN","mv33_s01_b_t1.mp4",(8.42,12.64),[],(0.00,4.22),[]),
 ("S02","WARP","mv33_s02_t1.mp4",(12.64,21.70),[1,2],None,[]),
 ("S03","WARP","mv33_s03_t1.mp4",(21.70,30.08),[3],None,[]),
 ("S04","WARP","mv33_s04_t1.mp4",(30.08,34.24),[4,5],None,[]),
 ("S05a","WARP","mv33_s05a_t1.mp4",(34.24,39.08),[6,7],None,[]),
 ("S05b-c1","COVER","mv33_s05a_t1.mp4",(39.08,39.96),[],(4.45,5.00),[]),
 ("S05b-c2","COVER","mv33_s02_t1.mp4",(39.96,42.76),[],(8.10,10.00),[]),
 ("S06","WARP","mv33_s06_t2.mp4",(42.76,47.92),[10,11],None,[]),
 ("S07","WARP","mv33_s07_t1.mp4",(47.92,55.50),[12,13],None,[]),
 ("S08","WARP","mv33_s08_t1.mp4",(55.50,59.70),[14,15],(0.00,3.55),[]),
 ("S09","WARP","mv33_s09_t1.mp4",(59.70,61.70),[16],None,[]),
 ("S10","WARP","mv33_s10_t1.mp4",(61.70,67.90),[17,18,19],None,[]),
 ("S11-cov","COVER","mv33_s11_t1.mp4",(67.90,71.97),[],(6.85,10.00),[]),
 ("S11","WARP","mv33_s11_t1.mp4",(71.97,74.18),[22],(1.81,6.22),[]),
 ("S12","WARP","mv33_s12_t1.mp4",(74.18,76.38),[23],(2.96,6.10),[]),
 ("S12-tail","PLAIN","mv33_s12_t1.mp4",(76.38,79.86),[],(6.10,9.78),[]),
 ("S13","WARP","mv33_s13_t1.mp4",(79.86,86.62),[24,25],None,[]),
 ("S14","WARP","mv33_s14_t2.mp4",(86.62,95.24),[26,27],None,[]),
 ("S15-cov","COVER","mv33_s15_t2.mp4",(95.24,98.16),[],(1.85,5.00),[]),
 ("S15a","WARP","mv33_s15_t2.mp4",(98.16,100.00),[30],None,[]),
 ("S15b","WARP","mv33_s15_t2.mp4",(100.00,102.46),[31,32],None,[]),
 ("S16","WARP","mv33_s16_t1.mp4",(102.46,109.82),[33,34],None,[6,7]),
 ("S17","WARP","mv33_s17_t1.mp4",(109.82,116.08),[35,36,37],None,[13]),
 ("S18","WARP","mv33_s18_t1.mp4",(116.08,122.40),[38,39,40],None,[]),
 ("S19-c1","COVER","mv33_s19_t1.mp4",(122.40,124.67),[],(4.42,6.22),[]),
 ("S19-c2","COVER","mv33_s19_t1.mp4",(124.67,126.60),[],(8.46,10.00),[]),
 ("S19a","WARP","mv33_s19_t1.mp4",(126.60,129.02),[43],(0.00,4.60),[]),
 ("S19b","WARP","mv33_s19_t1.mp4",(129.02,130.70),[44],None,[1]),
 ("S20","WARP","mv33_s20_t1.mp4",(130.70,137.12),[45,46,47],(0.00,8.44),[]),
 ("S20-cov","COVER","mv33_s20_t1.mp4",(137.12,138.58),[],(8.44,9.86),[]),
 ("S21-cov","COVER","mv33_s21_t1.mp4",(138.58,140.12),[],(0.00,1.06),[]),
 ("S21","WARP","mv33_s21_t1.mp4",(140.12,146.68),[50,51,52],None,[6,7]),
 ("S22","PLAIN","mv33_s22_t1.mp4",(146.68,155.18),[],(0.75,9.25),[]),
 ("S23a","WARP","mv33_s23_t2.mp4",(155.18,157.14),[53],None,[]),
 ("S23b","WARP","mv33_s23_t2.mp4",(157.14,159.28),[54],None,[]),
 ("S24","WARP","mv33_s24_t1.mp4",(159.28,167.64),[55,56,57,58],None,[]),
 ("S25-c1","COVER","mv33_s25_t1.mp4",(167.64,169.04),[],(0.00,0.78),[]),
 ("S25-c2","COVER","mv33_s25_t1.mp4",(169.04,169.79),[],(4.48,4.90),[]),
 ("S25-c3","COVER","mv33_s25_t1.mp4",(169.79,171.94),[],(8.85,10.00),[]),
 ("S25","WARP","mv33_s25_t1.mp4",(171.94,176.30),[61,62],(0.74,8.80),[8,9]),
 ("S26a","WARP","mv33_s26_t1.mp4",(176.30,179.18),[63],None,[]),
 ("S26b","WARP","mv33_s26_t1.mp4",(179.18,181.62),[64],(6.56,8.85),[]),
 ("S27-A","WARP","mv33_s27_a_t1.mp4",(181.62,187.58),[65],None,[]),
 ("S27-B","PLAIN","mv33_s27_b_t1.mp4",(187.58,197.61),[],(0.00,10.00),[]),
]

plan = []
bounds = [SEG[0][3][0]] + [s[3][1] for s in SEG]
fb = [int(round(t * FPS)) for t in bounds]
assert fb[-1] == 4743, fb[-1]
for i, (scene, kind, take, ssp, lines, tov, drops) in enumerate(SEG):
    f0, f1 = fb[i], fb[i + 1]
    qsp = [f0 / FPS, f1 / FPS]
    if kind == "WARP":
        tsp = warp_span(take, qsp, lines, tov)
    else:
        tsp = list(tov)
    rec = {"idx": i + 1, "scene": scene, "kind": kind, "take": take,
           "take_span": tsp, "song_span": qsp,
           "song_span_plan": list(ssp), "frames": [f0, f1], "lines": lines,
           "drop_idx": drops}
    if kind == "WARP":
        sw, tw = pairs_for_lines(lines)
        rec["song_words"] = sw
        rec["take_words"] = tw
        keep = [j for j in range(len(sw)) if j not in set(drops)]
        rec["align_song_words"] = [sw[j] for j in keep]
        rec["align_take_words"] = [tw[j] for j in keep]
    plan.append(rec)

json.dump(plan, open(os.path.join(A, "segment_plan.json"), "w"), indent=1)
json.dump({"lines": {str(n): {"span": [LINE[n][0], LINE[n][1]],
                              "text": LINE[n][2],
                              "song_words": song_line_words[n]} for n, *_ in LINES},
           "repeat_47": {"span": [REPEAT[0], REPEAT[1]], "text": REPEAT[2],
                         "song_words": song_repeat_words}},
          open(os.path.join(A, "pairings.json"), "w"), indent=1)

tot = 0
durs = []
for r in plan:
    d = r["frames"][1] - r["frames"][0]
    tot += d
    durs.append(d / FPS)
    mean = (r["song_span"][1] - r["song_span"][0]) / (r["take_span"][1] - r["take_span"][0])
    print(f"seg{r['idx']:02d} {r['scene']:9s} {r['kind']:5s} frames={d:4d} "
          f"({d/FPS:5.2f}s) take={r['take_span']} mean_ratio={mean:.3f} "
          f"lines={r['lines']} drops={r['drop_idx']}")
import statistics
print("TOTAL frames:", tot, "| median shot:", round(statistics.median(durs), 2),
      "| mean shot:", round(statistics.mean(durs), 2),
      "| sub-1s:", sum(1 for d in durs if d < 1.0),
      "| sub-0.5s:", sum(1 for d in durs if d < 0.5))
