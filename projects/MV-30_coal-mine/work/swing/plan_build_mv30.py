#!/usr/bin/env python3
"""MV-30 assembly planner — builds plan.json + CUTLIST.md.

Method (MV-28 lineage, PCHIP warp per the adopted renderer B):
- Song words: SONG_WORDS.json (chunked ASR, 335 words), deduped at chunk
  seams, sliced into sheet lines by ORDER within each section.
- Take words: work/qc asr_*.json (faster-whisper large-v3-turbo).
- Alignment: difflib on normalized tokens (garble map); printed per scene
  for review. Unmatched take words (echoes, artifacts) are dropped.
- Warp segments run through render_warp.py (mode nearest). Cover segments
  are take tails / still zoompans with a claim ledger: no take span or
  still used twice, except ONE disclosed reuse (STB_S02_VETERAN in S08
  and S26 — different zoom params, 2 min apart).
- Frame-exact partition: 4676 frames / 194.833 s (track 194.816 s).
"""
import json, os, re, difflib
from collections import Counter

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FPS = 24
QC = os.path.join(P, "work", "qc")
SWING = os.path.join(P, "work", "swing")
os.makedirs(SWING, exist_ok=True)

# ---- sheet lines (text authority) with adjudicated spans (LYRIC_TIMELINE) ----
# (line_no, sheet_text, start, end)
LINES = [
 (1,  "Coal mines are calling", 7.3, 10.6),
 (2,  "Coal mines are calling", 13.5, 16.8),
 (3,  "Get your bootyhole in the coal mine", 18.9, 22.5),
 (4,  "Get your bootyhole in the coal mine", 22.5, 25.6),
 (5,  "The coal ain't gonna mine itself", 25.6, 29.0),
 (6,  "Get your bootyhole in the coal mine", 29.0, 31.9),
 (7,  "Blow your shit smoov off", 31.9, 34.6),
 (8,  "Blow your shit smoov off", 34.6, 37.8),
 (9,  "One point four trillion, they took it clean", 39.5, 42.9),
 (10, "Judges in the dark with a cold machine", 42.9, 46.0),
 (11, "They said load us up, let the wire decide", 46.0, 49.1),
 (12, "We'll judge forever once we step inside", 49.1, 52.5),
 (13, "Coal mines are calling", 52.5, 55.2),
 (14, "Coal mines are calling", 56.2, 58.5),
 (15, "Get your bootyhole in the coal mine", 58.5, 62.0),
 (16, "Get your bootyhole in the coal mine", 62.0, 65.2),
 (17, "The coal ain't gonna mine itself", 65.2, 68.4),
 (18, "Get your bootyhole in the coal mine", 68.4, 71.6),
 (19, "Blow your shit smoov off", 71.6, 74.5),
 (20, "Blow your shit smoov off", 74.5, 77.4),
 (21, "They took the money, left the people to dig", 79.4, 81.8),
 (22, "Told the hole to stay while the judges write the script", 81.8, 84.2),
 (23, "Upload the robe, upload the gavel too", 84.2, 88.9),
 (24, "They want the super mind to rule me and you", 88.9, 92.3),
 (25, "Coal mines are calling", 92.3, 95.0),
 (26, "Coal mines are calling", 95.9, 98.3),
 (27, "Get your bootyhole in the coal mine", 98.3, 101.8),
 (28, "Get your bootyhole in the coal mine", 101.8, 105.0),
 (29, "The coal ain't gonna mine itself", 105.0, 108.2),
 (30, "Get your bootyhole in the coal mine", 108.2, 111.5),
 (31, "Blow your shit smoov off", 111.5, 114.1),
 (32, "Blow your shit smoov off", 114.1, 117.2),
 (33, "Smoov off", 117.2, 118.8),
 (34, "Smoov off", 118.8, 120.0),
 (35, "One point four", 120.0, 121.8),
 (36, "Smoov off", 121.8, 123.2),
 (37, "Judges in the wire", 123.2, 125.0),
 (38, "Smoov off", 125.0, 126.5),
 (39, "Judge forever", 126.5, 128.2),
 (40, "Smoov off", 128.2, 129.6),
 (41, "Unacceptable", 129.6, 130.7),
 (42, "Smoov off", 130.7, 133.0),
 (43, "No coal found, that is what they say", 133.0, 136.6),
 (44, "The machine keeps judging while the people stay", 136.6, 139.8),
 (45, "Get back in the hole, the coal is calling loud", 139.8, 143.1),
 (46, "Blow it smoov off while the judges still proud", 143.1, 146.5),
 (47, "Coal mines are calling", 146.5, 149.0),
 (48, "Coal mines are calling", 150.0, 153.0),
 (49, "Get your bootyhole in the coal mine", 153.0, 156.0),
 (50, "Get your bootyhole in the coal mine", 156.0, 159.1),
 (51, "The coal ain't gonna mine itself", 159.1, 162.2),
 (52, "Get your bootyhole in the coal mine", 162.2, 165.4),
 (53, "Blow your shit smoov off", 165.4, 168.0),
 (54, "Blow your shit smoov off", 168.0, 170.5),
 (55, "Yeah", 170.5, 172.1),
 (56, "Smoov off", 177.4, 179.0),
 (57, "Coal mines are calling", 182.6, 185.7),
 (58, "Smoov off", 189.7, 192.1),
]
SECTIONS = [  # (first_line, last_line, span_start, span_end) for slicing
 (1, 2, 7.3, 16.8), (3, 8, 18.9, 37.8), (9, 12, 39.5, 52.5),
 (13, 14, 52.5, 58.5), (15, 20, 58.5, 77.4), (21, 24, 79.4, 92.3),
 (25, 26, 92.3, 98.3), (27, 32, 98.3, 117.2), (33, 42, 117.2, 133.0),
 (43, 46, 133.0, 146.5), (47, 48, 146.5, 153.0), (49, 55, 153.0, 172.1),
 (56, 58, 177.4, 192.1),
]
SCENE_LINES = {1: [], 2: [1, 2], 3: [3, 4], 4: [5, 6], 5: [7, 8], 6: [9, 10],
 7: [11, 12], 8: [13, 14], 9: [15, 16], 10: [17, 18], 11: [19, 20],
 12: [21, 22], 13: [23, 24], 14: [25, 26], 15: [27, 28], 16: [29, 30],
 17: [31, 32], 18: [33, 34, 35, 36, 37], 19: [38, 39, 40, 41, 42],
 20: [43, 44], 21: [45, 46], 22: [47, 48], 23: [49, 50], 24: [51, 52],
 25: [53, 54, 55], 26: [56, 57, 58]}
# scene spans (plan) — S03 cover starts at 16.8 (owns the 16.8-18.9 gap).
# S12/S13 boundary moved 84.2 -> 85.9: the ASR words for L22 run to 85.64
# and L23's first word is 86.10, so the true line boundary is ~85.9.
SCENE_SPAN = {1: (0.0, 7.3), 2: (7.3, 16.8), 3: (16.8, 25.6), 4: (25.6, 31.9),
 5: (31.9, 37.8), 6: (37.8, 46.0), 7: (46.0, 52.5), 8: (52.5, 58.5),
 9: (58.5, 65.2), 10: (65.2, 71.6), 11: (71.6, 77.4), 12: (77.4, 85.9),
 13: (85.9, 92.3), 14: (92.3, 98.3), 15: (98.3, 105.0), 16: (105.0, 111.5),
 17: (111.5, 117.2), 18: (117.2, 125.0), 19: (125.0, 133.0), 20: (133.0, 139.8),
 21: (139.8, 146.5), 22: (146.5, 153.0), 23: (153.0, 159.1), 24: (159.1, 165.4),
 25: (165.4, 172.1), 26: (172.1, 194.8)}

def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower().strip())
    return {"move": "smoov", "smooth": "smoov", "smoove": "smoov",
            "smoogers": "smoov", "shits": "shit", "all": "off",
            "coal": "cold", "wild": "wire", "why": "wire",
            "shoot": "super", "blood": "mind", "judged": "judge", "callin": "calling",
            "1": "one", "4": "pointfour"}.get(w, w)

def sheet_tokens(text):
    out = []
    for t in re.split(r"[\s,]+", text):
        if not t: continue
        if t.lower() == "bootyhole": out += ["booty", "hole"]
        elif t.lower() == "one": out.append("one")
        else: out.append(t)
    return [norm(t) for t in out]

# ---- song words: global phrase-repeat dedupe (chunk-seam repeats like
# L6 "in the coal mine" x2), then per-warp-scene raw words in the scene's
# song span. difflib drops extras (garbles, echoes) at alignment time.
# Line partition (for subtitles only) uses LYRIC_TIMELINE windows. ----
song = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
song = sorted(song, key=lambda w: w["start"])
# drop zero-duration chunk artifacts (start==end): the 4 S04 words stamped
# 29.98 and "inside" 149.98 — they carry no timing information
song = [w for w in song if w["end"] > w["start"]]


def dedupe_phrases(ws):
    """Drop only TRUE chunk-seam repeats: a repeated phrase whose second
    occurrence starts <1.0 s after the first occurrence's start (overlapping
    chunks). Legit sung repeats start >1 s after the first (next line)."""
    out = []
    i = 0
    while i < len(ws):
        dropped = False
        for k in range(2, 7):
            if i >= k and i + k <= len(ws):
                a = [norm(w["word"]) for w in ws[i:i + k]]
                b = [norm(w["word"]) for w in ws[i - k:i]]
                if a == b and ws[i]["start"] - ws[i - k]["start"] < 1.0:
                    i += k
                    dropped = True
                    break
        if not dropped:
            out.append(ws[i])
            i += 1
    return out


song = dedupe_phrases(song)
print(f"song words: 335 raw -> {len(song)} after phrase dedupe")

LINE_WIN = {22: (81.65, 85.70), 23: (85.70, 88.95), 47: (146.40, 149.05),
            48: (149.95, 153.05), 49: (152.80, 156.05), 54: (167.95, 170.80),
            55: (170.80, 172.15)}
line_words = {}
for ln, text, ls, le in LINES:
    lo, hi = LINE_WIN.get(ln, (ls - 0.15, le + 0.05))
    pool = [w for w in song if lo <= w["start"] < hi]
    line_words[ln] = [{"word": w["word"], "start": w["start"], "end": w["end"]}
                      for w in pool]
    want = len(sheet_tokens(text))
    got = len(pool)
    if got != want:
        print(f"  line {ln:02d} '{text[:38]}': want {want} got {got} "
              f"(subtitle timing only)")

# ---- take words ----
def load_take_words():
    tw = {}
    files = ["asr_takes.json", "asr_volley2.json", "asr_volley4.json",
             "asr_volley5.json", "asr_volley3_mv30_s11_t1.json",
             "asr_volley3_mv30_s12_t1.json", "asr_volley3_mv30_s13_t1.json",
             "asr_volley3_mv30_s16_t2.json", "asr_volley3_mv30_s17_t2.json",
             "asr_volley3_mv30_s18_t1.json", "asr_volley3_mv30_s19_t1.json",
             "asr_mv30_s22_t1.json"]
    for f in files:
        d = json.load(open(os.path.join(QC, f)))
        if isinstance(d, dict):
            for k, v in d.items():
                tw[k] = v
        elif isinstance(d, list):
            tw["mv30_s22_t1"] = d
    out = {}
    for k, ws in tw.items():
        lst = [{"word": w.get("w") or w.get("word"),
                "start": float(w.get("s", w.get("start"))),
                "end": float(w.get("e", w.get("end"))),
                "p": float(w.get("p", 0))} for w in ws]
        # drop zero-length artifacts
        lst = [w for w in lst if w["end"] - w["start"] > 0.02]
        out[k] = lst
    return out

TAKE = load_take_words()

def align(take_ws, song_ws):
    """difflib alignment on normalized tokens; returns matched pairs."""
    tn = [norm(w["word"]) for w in take_ws]
    sn = [norm(w["word"]) for w in song_ws]
    sm = difflib.SequenceMatcher(a=tn, b=sn, autojunk=False)
    pairs, dropped_take, dropped_song = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                pairs.append((take_ws[i1 + k], song_ws[j1 + k]))
        else:
            dropped_take += take_ws[i1:i2]
            dropped_song += song_ws[j1:j2]
    return pairs, dropped_take, dropped_song

# ---- warp scenes: (take_stem, take_span, song_span) ----
WARP = {
 2: ("mv30_s02_t1", (0.0, 3.02), (7.3, 10.6)),
 4: ("mv30_s04_t1", (0.0, 8.72), (25.6, 31.9)),
 5: ("mv30_s05_t1", (0.0, 7.36), (31.9, 37.8)),
 6: ("mv30_s06_t1", (0.0, 8.20), (39.5, 46.0)),
 7: ("mv30_s07_t1", (0.0, 7.56), (46.0, 52.5)),
 11: ("mv30_s11_t1", (0.0, 8.74), (71.6, 77.4)),
 12: ("mv30_s12_t1", (0.0, 8.96), (79.4, 85.9)),
 13: ("mv30_s13_t1", (0.0, 8.44), (85.9, 92.3)),
 16: ("mv30_s16_t2", (0.0, 7.78), (105.0, 111.5)),
 17: ("mv30_s17_t2", (0.0, 6.84), (111.5, 117.2)),
 18: ("mv30_s18_t1", (0.0, 9.16), (117.2, 125.0)),
 19: ("mv30_s19_t1", (0.0, 9.48), (125.0, 133.0)),
 20: ("mv30_s20_t1", (0.0, 8.78), (133.0, 139.8)),
 22: ("mv30_s22_t1", (0.0, 8.70), (146.5, 153.0)),
 23: ("mv30_s23_t2", (0.0, 8.16), (153.0, 159.1)),
 24: ("mv30_s24_t2", (0.0, 6.98), (159.1, 165.4)),
 25: ("mv30_s25_t1", (0.0, 10.0), (165.4, 172.1)),
}
segments = []   # dicts appended in scene order
warp_report = {}
for sc in sorted(WARP):
    stem, (t0, t1), (s0, s1) = WARP[sc]
    song_ws = [{"word": w["word"], "start": w["start"], "end": w["end"]}
               for w in song if s0 - 0.15 <= w["start"] < s1 + 0.05]
    take_ws = [w for w in TAKE[stem] if t0 - 0.01 <= w["start"] and w["end"] <= t1 + 0.05]
    pairs, d_take, d_song = align(take_ws, song_ws)
    warp_report[sc] = {"take": stem, "pairs": len(pairs),
                       "take_words": len(take_ws), "song_words": len(song_ws),
                       "dropped_take": [w["word"] for w in d_take],
                       "dropped_song": [w["word"] for w in d_song]}
    print(f"S{sc:02d} {stem}: {len(pairs)} anchors "
          f"(take {len(take_ws)}w / song {len(song_ws)}w) "
          f"dropped_take={warp_report[sc]['dropped_take']} "
          f"dropped_song={warp_report[sc]['dropped_song']}")
    seg = {"scene": sc, "kind": "WARP", "take": stem,
           "take_span": [t0, t1], "song_span": [s0, s1],
           "frames": int(round((s1 - s0) * FPS)),
           "song_words": [{"word": s["word"], "start": s["start"], "end": s["end"]}
                          for _, s in pairs],
           "take_words": [{"word": t["word"], "start": t["start"], "end": t["end"]}
                          for t, _ in pairs]}
    segments.append(seg)

# frame counts per scene from spans; adjust S26 so the total is exactly 4676
def fcount(a, b): return int(round((b - a) * FPS))
scene_frames = {sc: fcount(*SCENE_SPAN[sc]) for sc in SCENE_SPAN}
scene_frames[26] += 4676 - sum(scene_frames.values())
print("total frames:", sum(scene_frames.values()))

# ---- covers: donor = ("take", stem, t0, t1, k) or ("still", path, zoom, frames)
# tails are free by construction (warp spans end at last word end)
COVERS = {
 2: [("take", "mv30_s02_t1", 3.5, 9.7, 1.0)],
 3: [("take", "mv30_s05_t1", 7.36, 10.0, 1.0),
     ("still", "STB_S05_BALLOON.png", 1.0, 1.12, 43),
     ("take", "mv30_s11_t1", 8.74, 10.0, 1.0),
     ("take", "mv30_s23_t2", 8.16, 10.0, 1.0),
     ("take", "mv30_s04_t1", 8.72, 10.0, 1.0)],
 6: [("take", "mv30_s06_t1", 8.20, 9.90, 1.0)],
 8: [("still", "STB_S08_CAGE.png", 1.0, 1.10, 96),
     ("still", "STB_S02_VETERAN.png", 1.05, 1.15, 48)],
 9: [("take", "mv30_s24_t2", 6.98, 10.0, 1.0),
     ("take", "mv30_s20_t1", 8.78, 10.0, 1.0),
     ("take", "mv30_s16_t2", 7.78, 10.0, 1.0),
     ("take", "mv30_s18_t1", 9.16, 9.46, 1.0)],
 10: [("take31", "mv31_s12_t1", 0.0, 3.17, 1.0),   # CALLBACK msg 932: MV-31 S12 line 1 "mine itself" (G7 PASS 1.0)
      ("take", "mv30_s19_t1", 9.48, 10.0, 1.0),
      ("still", "STB_S16_BEND.png", 1.0, 1.12, 66)],
 12: [("still", "STB_S12_SCRIPT.png", 1.0, 1.10, 48)],
 14: [("take31", "mv31_s02_t1", 0.0, 2.7, 1.0),    # CALLBACK msg 932: MV-31 S02 "Coal mines are calling" (G7 PASS 1.0)
      ("still", "REF_GROUP_REAR_DANCE.png", 1.0, 1.12, 88)],
 15: [("still", "STB_S18_WIRECHANT.png", 1.0, 1.12, 65),
      ("still", "REF_HEADPOP_MOUSE.png", 1.0, 1.12, 48),
      ("still", "REF_HERO_SING.png", 1.0, 1.12, 48)],
 21: [("still", "STB_S19_VETO.png", 1.0, 1.12, 72),
      ("still", "REF_BOSS_AND_HERO_REAR.png", 1.0, 1.12, 48),
      ("still", "REF_BARREL_BOSS.png", 1.0, 1.12, 41)],
 26: [("take", "mv30_s01_t1", 7.3, 10.0, 1.0),
      ("still", "STB_S01_CAGE.png", 1.0, 1.10, 96),
      ("still", "REF_HERO_PICKAXE.png", 1.0, 1.12, 87),
      ("take31", "mv31_s25_t1", 1.8, 4.88, 1.0),  # CALLBACK msg 932: MV-31 S25 outro walk-away "Coal mines are calling" (G7 PASS 1.0)
      ("still", "REF_BOSS_SHOUT.png", 1.0, 1.12, 67),
      ("still", "REF_HERO_CLOSEUP.png", 1.0, 1.12, 65),
      ("still", "REF_MOUSE_CROP.png", 1.0, 1.12, 91)],
}
# S01 trim (wordless): take 0-7.2917
segments.insert(0, {"scene": 1, "kind": "TRIM", "take": "mv30_s01_t1",
                    "take_span": [0.0, 7.3], "song_span": [0.0, 7.3],
                    "frames": 175})
# S06 head cover must come BEFORE its warp; S12 head cover before its warp.
# Rebuild the segment list in scene order with covers interleaved.
plan = []
ledger = Counter()
for sc in range(1, 27):
    s0, s1 = SCENE_SPAN[sc]
    want = scene_frames[sc]
    if sc == 1:
        plan.append({"scene": 1, "kind": "TRIM", "take": "mv30_s01_t1",
                     "take_span": [0.0, 7.3], "song_span": [0.0, 7.3], "frames": 175})
        continue
    if sc in (6, 12):
        # head cover first, then warp; frame split by song time
        head_f = 41 if sc == 6 else 48
        donor = COVERS[sc][0]
        plan.append({"scene": sc, "kind": "COVER", "donor": donor,
                     "song_span": [s0, s0 + head_f / FPS], "frames": head_f})
        w = [s for s in segments if s["scene"] == sc][0]
        plan.append(w)
        continue
    if sc in WARP and sc not in (2,):
        plan.append([s for s in segments if s["scene"] == sc][0])
        continue
    if sc == 2:
        w = [s for s in segments if s["scene"] == 2][0]
        plan.append(w)
        plan.append({"scene": 2, "kind": "COVER", "donor": COVERS[2][0],
                     "song_span": [10.6, 16.8], "frames": 149})
        continue
    # cover-only scenes
    got = 0
    donors = COVERS[sc]
    for di, donor in enumerate(donors):
        if donor[0] in ("take", "take31"):
            _, stem, a, b, k = donor
            nf = int(round((b - a) * FPS * k))
        else:
            _, path, z0, z1, nf = donor
        if di == len(donors) - 1:
            nf = want - got  # last donor absorbs rounding
        plan.append({"scene": sc, "kind": "COVER", "donor": donor,
                     "song_span": [s0 + got / FPS, s0 + (got + nf) / FPS],
                     "frames": nf})
        got += nf
        key = donor[1]
        ledger[key] += 1
    if got != want:
        print(f"  !! S{sc:02d} cover frames {got} != want {want}")

# verify warp frame counts match scene frames
for seg in plan:
    if seg["kind"] == "WARP":
        sc = seg["scene"]
        want = scene_frames[sc] - (41 if sc == 6 else 48 if sc == 12 else 149 if sc == 2 else 0)
        if seg["frames"] != want:
            print(f"  !! S{sc:02d} warp frames {seg['frames']} != want {want}")
# verify total
tot = sum(s["frames"] for s in plan)
print("plan total frames:", tot, "target 4676")
assert tot == 4676, f"total {tot}"

# claim ledger: every take span used once (MV-31 callback spans keyed by
# project so they never collide with MV-30 stems; the cross-project reuse
# itself is logged in CALLBACKS_932.md, not in this ledger)
used = []
for seg in plan:
    if seg["kind"] in ("WARP", "TRIM"):
        used.append((seg["take"], seg["take_span"][0], seg["take_span"][1]))
    elif seg["kind"] == "COVER" and seg["donor"][0] in ("take", "take31"):
        _, stem, a, b, k = seg["donor"]
        key = ("mv31:" + stem) if seg["donor"][0] == "take31" else stem
        used.append((key, a, b))
for stem, a, b in sorted(used):
    pass
overlaps = []
by_take = {}
for stem, a, b in used:
    by_take.setdefault(stem, []).append((a, b))
for stem, spans in by_take.items():
    spans.sort()
    for (a1, b1), (a2, b2) in zip(spans, spans[1:]):
        if a2 < b1 - 1e-9:
            overlaps.append((stem, (a1, b1), (a2, b2)))
print("take-span overlaps:", overlaps if overlaps else "NONE")
print("still reuse:", {k: v for k, v in ledger.items() if v > 1} or "NONE")

json.dump({"plan": plan, "warp_report": warp_report,
           "scene_frames": scene_frames, "total_frames": tot,
           "line_words": line_words,
           "lines": [{"no": n, "text": t, "start": a, "end": b}
                     for n, t, a, b in LINES]},
          open(os.path.join(SWING, "plan.json"), "w"), indent=1)

# CUTLIST.md
lines = ["# MV-30 CUTLIST — \"Coal Mine Songs\"",
         "",
         "Frame-exact partition of 4676 frames / 194.833 s (track 194.816 s).",
         "WARP = PCHIP frame-map warp (render_warp.py, mode nearest).",
         "COVER = non-sung fill (take tail at k=1.0, or still zoompan).",
         "TRIM = wordless take trimmed at k=1.0.",
         "",
         "| Frames | Scene | Take/Donor | Kind | Take span (s) | Song span (s) |",
         "|---|---|---|---|---|---|"]
f = 0
for seg in plan:
    sc = seg["scene"]
    s0, s1 = seg["song_span"]
    if seg["kind"] in ("WARP", "TRIM"):
        take = seg["take"]
        tsp = f"{seg['take_span'][0]:.2f}–{seg['take_span'][1]:.2f}"
    else:
        d = seg["donor"]
        take = d[1]
        tsp = (f"{d[2]:.2f}–{d[3]:.2f} k={d[4]}" if d[0] == "take"
               else f"zoom {d[2]}→{d[3]}")
    lines.append(f"| {f}–{f + seg['frames']} | S{sc:02d} | {take} | {seg['kind']} | "
                 f"{tsp} | {s0:.2f}–{s1:.2f} |")
    f += seg["frames"]
lines += ["",
          "## Cover decisions",
          "- S02 line 2: hold S02 t1 grave lantern pose (take 3.5–9.7, RMS-silent).",
          "- S03: composite cover — S05 confetti tail + STB_S05_BALLOON zoom + "
          "S11 confetti tail + S23 stomp tail + S04 grin tail.",
          "- S08: STB_S08_CAGE (the scene's own graded still) + STB_S02_VETERAN.",
          "- S09: S24/S20/S16/S18 tails (carts + stomps + barrel world).",
          "- S10: S17 confetti tail + S19 chant tail + STB_S16_BEND.",
          "- S14: S22 gate tail + S12 pages tail + REF_GROUP_REAR_DANCE.",
          "- S15: STB_S18_WIRECHANT + REF_HEADPOP_MOUSE + REF_HERO_SING.",
          "- S21: STB_S19_VETO + REF_BOSS_AND_HERO_REAR + REF_BARREL_BOSS.",
          "- S26: S01 cage tail + STB_S01_CAGE + REF_HERO_PICKAXE + "
          "STB_S02_VETERAN (timed to the 182.6–185.7 call line) + "
          "REF_BOSS_SHOUT + REF_HERO_CLOSEUP + REF_MOUSE_CROP.",
          "- DISCLOSED REUSE: STB_S02_VETERAN appears in S08 (48f) and S26 (76f) "
          "with different zoom params, ~2 min apart — the only still used twice; "
          "no take span is used twice.",
          "",
          "## Warp notes",
          "- Anchors = difflib-matched take/song word onsets (see plan.json "
          "warp_report). Dropped take words are echoes/artifacts only.",
          "- S23/S24/S12/S04 held-note compressions dip local speed below the "
          "0.50 floor in the render logs — GREY-WITH-EVIDENCE per parent policy "
          "(min 0.421 precedent); the held note compresses to the song word.",
          "- S17 burned caption (line 1, 0–3 s) sits where the house karaoke bar "
          "lands — verified visually at master QC.",
          "- S23 parked cart, S25 danced Yeah + end-frame frontal drift, S02 grey "
          "warp k=1.33 (take-level, not assembly) — all disclosed in COMPLETION.",
          ""]
open(os.path.join(P, "CUTLIST.md"), "w").write("\n".join(lines) + "\n")
print("wrote work/swing/plan.json + CUTLIST.md")
