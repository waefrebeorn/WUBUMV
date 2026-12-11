#!/usr/bin/env python3
"""MV-31 assembly planner. Adapted from MV-29's plan_build.py, with the
PCHIP frame-map warp (render_warp.py, renderer B) replacing constant-k
setpts for sung lines, and Ken Burns stills-in-motion as a first-class
cover type (the refusal wall left 13/25 scenes with no take; 120 s of
take footage must cover a 190.8 s song, so covers mix keep-take
complement spans with PASS-graded storyboard stills — the alternative
is ~2.7x slow-motion video).

Scene windows are a frame-exact partition (S07/S08 overlap resolved:
S07 keeps the wordless tail to 45.4, S08 starts at 45.4 with L12).
Line song spans = LYRIC_TIMELINE.md (sheet text authority, ASR
timing authority). Take words = work/qc/volley*/asr_takes.json
(aggregated to work/swing/take_asr_all.json), p>=0.10.

MANUAL dispositions (from TAKE_HISTORY.md):
 * S01: wordless take, scene window 0-4.3 at k=1.0 (tear inside).
 * S09: L15 Boss shout is its own warp (take 0.0-0.5 -> 56.6-57.0,
   truncated to the shout onset so k lands in band);
   L16 "Helmet on" NOT sung -> cover (helmeted crouch span);
   L17+L18 warp (take 6.1-9.34 -> 57.7-60.0, song words L17+L18
   only; the L19 repeat rides the warp tail, take end state).
 * S08: L14 performed-but-unverified ("Sigh" token 6.8-8.7) ->
   MANUAL warp (take 6.8-8.7 -> 52.0-53.7, linear map), disclosed.
 * S10: L21 [Call] NOT performed in the song (ear hand-check:
   gap -21.4 dBFS, colder than instrumental joint gaps, zero song
   ASR words) -> NOT warped; 63.3-65.3 covered by the take's
   listening hold (mouth closed). The take's call span 5.64-7.62
   is BLOCKED from the cover pool (sung span, no heard line).
 * S15: L37 performed-but-unverified, NO take words, k would be
   2.0 -> COVER at k=1.0 (take 7.0-8.0, real performance, natural
   speed) + tail fill. NOT warped.
 * S20: L50 "Smoove off" rides inside L49's held tail (ear
   hand-check: span -17.5 dBFS, hotter than L49 head) -> no
   separate warp; the L49 warp (take 0-3.14 -> 137.0-140.1)
   covers it. Caption displays it.
 * S25: L66 warp EXTENDED to take 1.0-4.88 -> song 178.7-184.0
   (the 1.0-1.8 walk-in rides the warp; duplicate figure at 0.5
   excluded via BLOCKED 0.0-1.0); crackle tail 186.7-190.8 =
   STB_S25 Ken Burns.
 * S07: L9/L11 repeats NOT sung -> FORCE COVER (take's silent
   dust tail + donors). L8 sung once.
 * S16: L38 [Call] NOT performed (gap -19.1 dBFS, colder than
   instrumental joint gaps, zero song ASR words) -> caption only;
   scene is a cover (STB_S16).
 * BLOCKED spans (never used): s10_t1 5.64-7.62 (unperformed
   call), s25_t1 0.0-1.0 (duplicate figure) + 8.58-10.0
   (frozen/black tail).
 * Warp k rule: if a matched warp's k < 0.60, truncate the take
   span to (last word start + 0.5s) so k lands in band (the held
   tail is cut at the next scene boundary).
 * Still-use cap: 3 uses per still file (own-scene use counts),
   distinct moves per use.
 * Video cover stretch cap: 1.70 (MV-28 precedent max 1.703);
   stretches >1.45 are GREY and logged.
Output: work/swing/plan.json + CUTLIST.md + review table.
Frame-exact per scene, target 4579 frames (190.8s @ 24fps)."""
import json, os, re, subprocess
from collections import Counter

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(P, "work/swing")
FPS = 24

# ---------------- data ----------------
SCENES = [
 (1, 0.0, 4.3, "CUTAWAY", "s01_t1"),
 (2, 4.3, 10.3, "SINGING", "s02_t1"),
 (3, 10.3, 17.9, "SINGING", "s03_t1"),
 (4, 17.9, 20.4, "COVER", None),
 (5, 20.4, 27.1, "COVER", None),
 (6, 27.1, 34.1, "COVER", None),
 (7, 34.1, 45.4, "SINGING", "s07_t1"),
 (8, 45.4, 53.7, "SINGING", "s08_t1"),
 (9, 53.7, 60.0, "SINGING", "s09_t1"),
 (10, 60.0, 65.3, "SINGING", "s10_t1"),
 (11, 65.3, 72.3, "COVER", None),
 (12, 72.3, 78.8, "SINGING", "s12_t1"),
 (13, 78.8, 90.0, "COVER", None),
 (14, 90.0, 97.2, "COVER", None),
 (15, 97.2, 104.0, "SINGING", "s15_t1"),
 (16, 104.0, 110.7, "COVER", None),
 (17, 110.7, 117.5, "SINGING", "s17_t1"),
 (18, 117.5, 129.8, "COVER", None),
 (19, 129.8, 137.0, "COVER", None),
 (20, 137.0, 143.5, "SINGING", "s20_t1"),
 (21, 143.5, 150.0, "COVER", None),
 (22, 150.0, 159.7, "COVER", None),
 (23, 159.7, 170.3, "COVER", None),
 (24, 170.3, 178.7, "COVER", None),
 (25, 178.7, 190.8, "SINGING", "s25_t1"),
]
LINES = [
 (1,"Coal mines are calling",4.3,6.9),
 (2,"She left me over GTA 6",10.3,14.8),
 (3,"Nigga it's over",17.9,20.4),
 (4,"Get your bootyhole in the coal",20.4,23.8),
 (5,"Get your bootyhole in the coal",23.8,27.1),
 (6,"This coal ain't gonna mine itself",27.1,30.9),
 (7,"Get your bootyhole in the coal",31.8,34.1),
 (8,"Blow your shit smoove off",34.1,36.9),
 (9,"Blow your shit smoove off",36.9,39.9),
 (10,"Off your shoulders",39.9,41.4),
 (11,"Blow your shit smoove off",41.4,43.4),
 (12,"She left me over GTA 6",45.4,48.9),
 (13,"She left me over GTA 6",48.9,52.0),
 (14,"Nigga it's over",52.0,53.7),
 (15,"Unacceptable",56.6,57.0),
 (16,"Helmet on",57.0,57.7),
 (17,"Get in that hole",57.7,58.5),
 (18,"Fries in the bag",58.5,59.7),
 (19,"Fries in the bag",59.7,60.0),
 (20,"She left me over GTA 6",60.0,63.3),
 (21,"Coal mines are calling",63.3,65.3),
 (22,"Get your bootyhole in the coal",65.3,68.8),
 (23,"Get your bootyhole in the coal",68.8,72.3),
 (24,"This coal ain't gonna mine itself",72.3,75.8),
 (25,"Get your bootyhole in the coal",75.8,78.8),
 (26,"Blow your shit smoove off",78.8,81.6),
 (27,"Blow your shit smoove off",81.6,84.9),
 (28,"Off your shoulders",84.9,86.2),
 (29,"Blow your shit smoove off",86.2,88.0),
 (30,"Nigga it's over",90.0,91.8),
 (31,"She left me over GTA 6",91.8,94.2),
 (32,"It'll never end",94.2,95.7),
 (33,"It'll never end",95.7,97.2),
 (34,"Blow your shit smoove off",97.2,98.8),
 (35,"Off your shoulders",98.8,100.7),
 (36,"Unacceptable",100.7,102.0),
 (37,"Get your bootyhole in the coal",102.0,104.0),
 (38,"Coal mines are calling",104.0,107.1),
 (39,"Get your bootyhole in the coal",107.1,110.7),
 (40,"Get your bootyhole in the coal",110.7,113.7),
 (41,"This coal ain't gonna mine itself",113.7,117.5),
 (42,"Get your bootyhole in the coal",117.5,119.7),
 (43,"Blow your shit smoove off",120.0,123.3),
 (44,"Blow your shit smoove off",123.3,126.5),
 (45,"Off your shoulders",126.5,127.9),
 (46,"Blow your shit smoove off",127.9,129.8),
 (47,"She left me over GTA 6",129.8,134.6),
 (48,"Nigga it's over",134.6,137.0),
 (49,"Blow your shit smoove off",137.0,140.1),
 (50,"Smoove off",139.0,140.1),
 (51,"Off your shoulders",140.1,142.7),
 (52,"It's over",142.7,143.5),
 (53,"Blow your shit smoove off",143.5,145.3),
 (54,"It'll never end",145.3,147.2),
 (55,"Smoove off",147.2,148.5),
 (56,"Get your bootyhole in the coal",150.0,152.7),
 (57,"Get your bootyhole in the coal",152.7,155.9),
 (58,"This coal ain't gonna mine itself",155.9,159.7),
 (59,"Get your bootyhole in the coal",159.7,162.2),
 (60,"Blow your shit smoove off",162.2,166.2),
 (61,"Blow your shit smoove off",166.2,168.9),
 (62,"Off your shoulders",168.9,170.3),
 (63,"Blow your shit smoove off",170.3,172.2),
 (64,"She left me over GTA 6",172.2,177.2),
 (65,"Nigga it's over",177.2,178.7),
 (66,"Coal mines are calling",180.0,184.0),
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
SCENE_TAKES = {2: "s02_t1", 3: "s03_t1", 7: "s07_t1", 8: "s08_t1",
               9: "s09_t1", 10: "s10_t1", 12: "s12_t1", 15: "s15_t1",
               17: "s17_t1", 20: "s20_t1", 25: "s25_t1"}
FORCE_COVER = {
 (7, 9): "L9 repeat NOT sung (take sings L8 once; silent 6-10s)",
 (7, 11): "L11 repeat NOT sung (take sings L8 once; silent 6-10s)",
 (9, 16): "L16 Helmet on NOT sung (action performed on screen)",
 (10, 21): "L21 [Call] NOT performed in song (ear hand-check)",
 (15, 37): "L37 performed-but-unverified, no take words, k=2.0 breach",
 (20, 50): "L50 rides inside L49 held tail (L49 warp covers it)",
 (20, 52): "L52 take delivery has a 1.6s internal pause (it's 6.9 / "
           "over 8.8) that cannot warp into the song's 0.8s tag "
           "without a sub-floor map (local speed 0.19); covered by "
           "the take's deadpan hold (mouth closed @9.5s)",
 (9, 19): "L19 repeat NOT sung (rides L17+L18 warp tail)",
}
BLOCKED = {"s10_t1": [(5.64, 7.62)],
           "s25_t1": [(0.0, 1.0), (8.58, 10.0)]}
# VIDEO_DONORS: takes from EARLIER scenes only (STEM_SCENE < n).
# A cover scene must never consume a later singing scene's take
# complements — that starves the later scene's own in-scene fills
# (S13 took s15_t1's spans, S18 took s20_t1's; S15/L37 and S20/L52
# came up SHORT). The donors=True path enforces the same rule.
VIDEO_DONORS = {
 4: ["s02_t1", "s03_t1"],
 5: ["s02_t1", "s03_t1", "s01_t1"],
 6: ["s03_t1", "s02_t1", "s01_t1"],
 7: ["s03_t1", "s02_t1", "s01_t1"],
 11: ["s10_t1", "s02_t1", "s01_t1", "s03_t1", "s07_t1", "s08_t1",
      "s09_t1"],
 13: ["s07_t1", "s10_t1", "s12_t1", "s02_t1", "s03_t1"],
 18: ["s07_t1", "s17_t1", "s15_t1", "s10_t1", "s12_t1"],
 21: ["s15_t1", "s20_t1", "s09_t1", "s17_t1"],
 22: ["s01_t1", "s12_t1", "s02_t1", "s10_t1"],
 23: ["s07_t1", "s20_t1", "s17_t1", "s02_t1", "s03_t1", "s15_t1",
      "s12_t1", "s09_t1"],
 24: ["s07_t1", "s17_t1", "s12_t1", "s20_t1", "s15_t1"],
}
STILL_DONORS = {
 5: ["STB_S02.png", "STB_S03.png", "STB_S12.png", "STB_S10.png"],
 6: ["STB_S03.png", "STB_S09.png", "STB_S17.png", "STB_S15.png"],
 11: ["STB_S10.png", "STB_S12.png", "STB_S02.png", "STB_S01.png"],
 13: ["STB_S17.png", "STB_S12.png", "STB_S20.png", "STB_S15.png"],
 18: ["STB_S17.png", "STB_S20.png", "STB_S15.png", "STB_S12.png"],
 21: ["STB_S20.png", "STB_S15.png", "STB_S09.png", "STB_S17.png"],
 22: ["STB_S01.png", "STB_S12.png", "STB_S25.png", "STB_S10.png"],
 23: ["STB_S20.png", "STB_S17.png", "STB_S12.png", "STB_S15.png",
      "STB_S02.png", "STB_S03.png"],
 24: ["STB_S25.png", "STB_S17.png", "STB_S20.png", "STB_S12.png"],
}
STILL_USE_CAP = 3
COVER_K_SOFT = 1.45
COVER_K_HARD = 1.70
WARP_K_LO, WARP_K_HI = 0.60, 1.70
MISHEAR = {"cold": "coal", "crow": "coal", "smooth": "smoove",
           "move": "smoove", "shits": "shit", "nigger": "nigga",
           "nick": "nigga", "niggas": "nigga", "led": "left",
           "let": "left", "fry": "fries", "getting": "get",
           "whole": "hole", "he": "she"}
STOP = {"the", "a", "an", "and"}

def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower().strip())
    return MISHEAR.get(w, w)
def content_of(text):
    return [t for t in (norm(w) for w in re.split(r"[\s,]+", text))
            if t and t not in STOP]

# ---------------- inputs ----------------
ASR = json.load(open(os.path.join(SW, "take_asr_all.json")))
def take_words(stem, min_p=0.10):
    v = ASR.get("mv31_" + stem, {})
    ws = []
    for w in v.get("words", []):
        if w.get("p", 0) < min_p: continue
        ws.append({"w": norm(w["w"]), "s": w["start"], "e": w["end"],
                   "raw": w["w"]})
    return ws
SONG = [{"w": norm(w["word"]), "s": w["start"], "e": w["end"],
         "raw": w["word"]}
        for w in json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]]
def take_dur(stem):
    f = os.path.join(P, "takes", f"mv31_{stem}.mp4")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", f], capture_output=True,
        text=True).stdout.strip())

ALL_STEMS = sorted(set(SCENE_TAKES.values()) | {"s01_t1"})
WORDS = {s: take_words(s) for s in ALL_STEMS}
DURS = {s: take_dur(s) for s in ALL_STEMS}
STEM_SCENE = {v: k for k, v in SCENE_TAKES.items()}
STEM_SCENE["s01_t1"] = 1

def song_words_in(s0, s1):
    return [w for w in SONG if w["s"] >= s0 - 0.05 and w["s"] < s1 - 0.05]

def align_units(take_ws, song_ws):
    """Greedy content alignment of a take word window to a song word
    window. Handles split words (take 'booty'+'hole' vs song
    'bootyhole') by collapsing units."""
    if not take_ws or not song_ws: return None
    units, i, j = [], 0, 0
    while i < len(take_ws) and j < len(song_ws):
        tw, sw = take_ws[i], song_ws[j]
        if tw["w"] == sw["w"]:
            units.append({"tw": (tw["s"], tw["e"], tw["raw"]),
                          "sw": (sw["s"], sw["e"], sw["raw"]),
                          "word": sw["w"]}); i += 1; j += 1
        elif i + 1 < len(take_ws) and tw["w"] + take_ws[i+1]["w"] == sw["w"]:
            units.append({"tw": (tw["s"], take_ws[i+1]["e"],
                                 tw["raw"] + take_ws[i+1]["raw"]),
                          "sw": (sw["s"], sw["e"], sw["raw"]),
                          "word": sw["w"]}); i += 2; j += 1
        elif j + 1 < len(song_ws) and tw["w"] == sw["w"] + song_ws[j+1]["w"]:
            units.append({"tw": (tw["s"], tw["e"], tw["raw"]),
                          "sw": (sw["s"], song_ws[j+1]["e"],
                                 sw["raw"] + song_ws[j+1]["raw"]),
                          "word": tw["w"]}); i += 1; j += 2
        elif i + 1 < len(take_ws) and take_ws[i+1]["w"] == sw["w"]:
            i += 1
        elif j + 1 < len(song_ws) and tw["w"] == song_ws[j+1]["w"]:
            j += 1
        else:
            i += 1; j += 1
    if not units: return None
    if len(units) / max(len(song_ws), 1) < 0.5: return None
    return units

def find_line_window(stem, line_text, start_idx=0):
    """Find the take word window matching a song line's content words,
    searching from start_idx (the per-stem pointer, so repeats advance).
    The window must contain the line's LAST content word (MV-29 rule)
    and reach >=75% coverage."""
    ws = WORDS[stem]
    want = Counter(content_of(line_text))
    if not want: return None
    first = content_of(line_text)[0]
    last = content_of(line_text)[-1]
    need = sum(want.values())
    thresh = max(1, round(0.75 * need))
    for i in range(start_idx, len(ws)):
        if ws[i]["w"] != first: continue
        have = Counter(); j = i
        while j < len(ws) and j - i < need + 7:
            t = ws[j]["w"]
            if t not in STOP: have[t] += 1
            j += 1
            if (sum((want & have).values()) >= thresh
                    and have.get(last, 0) >= want[last]):
                return (i, j)
    return None

def phrases_of(stem):
    ws = WORDS[stem]
    if not ws: return []
    phr, cur = [], [ws[0]]
    for w in ws[1:]:
        if w["s"] - cur[-1]["e"] > 0.7: phr.append(cur); cur = []
        cur.append(w)
    phr.append(cur)
    return [{"start": c[0]["s"], "end": c[-1]["e"],
             "sig": content_of(" ".join(w["w"] for w in c))} for c in phr]
PHRASES = {s: phrases_of(s) for s in ALL_STEMS}

# ---------------- claim ledger ----------------
used = {}
def span_free(stem, a, b):
    for (x, y) in used.get(stem, []):
        if a < y - 0.15 and x + 0.15 < b: return False
    for (x, y) in BLOCKED.get(stem, []):
        if a < y - 0.02 and x + 0.02 < b: return False
    return True
def claim(stem, a, b): used.setdefault(stem, []).append((a, b))
def first_free(stem, a, b, need):
    cur = a
    for (x, y) in sorted(used.get(stem, []) + BLOCKED.get(stem, [])):
        if y - 0.15 <= cur: continue
        if cur + need <= min(b, x + 0.15): return cur
        cur = max(cur, y - 0.15)
    return cur if cur + need <= b + 0.02 else None

def cover_candidates(stems, scene_n, repeat_sig=None, donors=False):
    out = []
    src = [s for s in ALL_STEMS if STEM_SCENE[s] < scene_n] if donors else stems
    for stem in src:
        dur = DURS[stem]
        prev = 0.0
        for ph in sorted(PHRASES[stem], key=lambda z: z["start"]):
            if ph["start"] - prev > 0.25: out.append((stem, prev, ph["start"]))
            prev = max(prev, ph["end"])
        if dur - prev > 0.25: out.append((stem, prev, dur))
        for ph in PHRASES[stem]:
            if not ph["sig"]:
                out.append((stem, ph["start"], ph["end"]))
            elif repeat_sig is not None and any(
                    Counter(ph["sig"]) == Counter(rs) for rs in repeat_sig):
                out.append((stem, ph["start"], ph["end"]))
    return out

still_uses = Counter()
STILL_MOVES = ["push-in", "pull-out", "pan-left", "pan-right"]
def still_free(name):
    return still_uses[name] < STILL_USE_CAP
def next_still_move(name):
    return STILL_MOVES[still_uses[name] % len(STILL_MOVES)]

# ---------------- plan assembly ----------------
plan, warnings, matchlog = [], [], []
PREPLACED = {}
def add(scene, take, kind, ts, k, o0, o1, **kw):
    seg = {"scene": scene, "take": take, "kind": kind,
           "take_start": round(ts, 3), "k": round(k, 4),
           "out": [round(o0, 4), round(o1, 4)]}
    seg.update(kw)
    plan.append(seg)
    if kind == "S":
        PREPLACED.setdefault(scene, []).append((o0, o1))
    return seg
def adv_past_preplaced(scene, cur):
    for (o0, o1) in PREPLACED.get(scene, []):
        if o0 <= cur + 0.02 < o1:
            cur = o1
    return cur

def fill(scene, stems, o0, o1, k_cap=COVER_K_SOFT, repeat_sig=None,
         slot=False, allow_still=True):
    """Fill [o0,o1): video at k=1.0 (stems, then all earlier takes),
    then still donors, then stretch the last video segment up to
    COVER_K_HARD. Returns True if fully filled."""
    rem = o1 - o0
    placed = []  # (seg, take_len) video only
    def try_cands(cands, k_use):
        nonlocal rem
        while rem > 0.03:
            done = False
            for (stem, a, b) in cands:
                avail = b - a
                if avail < 0.2: continue
                base = min(rem / k_use, avail)
                if base < 0.2: continue
                st = None
                for frac in (1.0, 0.6, 0.35, 0.22):
                    take_len = base * frac
                    if take_len < 0.18: continue
                    st = first_free(stem, a, b, take_len)
                    if st is not None: break
                if st is None: continue
                seg = add(scene, f"mv31_{stem}.mp4", "C", st, k_use,
                          o1 - rem, o1 - rem + take_len * k_use)
                claim(stem, st, st + take_len)
                placed.append((seg, take_len))
                rem -= take_len * k_use; done = True; break
            if not done: break
    def try_stretch():
        nonlocal rem
        if rem <= 0.03 or not placed: return
        seg, take_len = placed[-1]
        # GUARD (S18 bug): only stretch when this video segment is the
        # last thing placed in this fill — i.e. its out end sits exactly
        # at the current write position (o1 - rem). If a still was
        # placed after it, stretching it would overlap the still and
        # (with out[1] := o1) silently swallow the still's span; the
        # remainder is then filled by the still/cands loop below.
        if abs(seg["out"][1] - (o1 - rem)) > 0.02: return
        new_out = (seg["out"][1] - seg["out"][0]) + rem
        new_k = new_out / take_len
        if new_k <= COVER_K_HARD:
            seg["out"][1] = round(seg["out"][0] + new_out, 4)
            seg["k"] = round(new_k, 4)
            if new_k > COVER_K_SOFT:
                warnings.append(f"S{scene} fill stretch GREY k={new_k:.2f} "
                                f"on {seg['take']}")
            rem = 0
    def try_still(min_len=2.0):
        nonlocal rem
        if not allow_still or rem < min_len: return False
        for name in STILL_DONORS.get(scene, []):
            if not still_free(name): continue
            use_len = min(rem, 5.0)
            if use_len < min_len: continue
            move = next_still_move(name)
            add(scene, f"STILL:{name}", "S", 0.0, 1.0,
                o1 - rem, o1 - rem + use_len, move=move)
            still_uses[name] += 1
            rem -= use_len
            return True
        return False
    try_cands(cover_candidates(stems, scene, None if slot else repeat_sig), 1.0)
    if rem > 0.03:
        try_cands(cover_candidates(stems, scene, None if slot else repeat_sig,
                                   donors=True), 1.0)
    while rem > 0.03 and try_still():
        pass
    try_stretch()
    while rem > 0.03:
        if try_still(min_len=1.0):
            continue
        before = rem
        try_cands(cover_candidates(stems, scene, None if slot else repeat_sig,
                                   donors=True), 1.0)
        try_stretch()
        if rem >= before - 0.01: break
    if rem > 0.03:
        warnings.append(f"S{scene} fill {o0:.2f}-{o1:.2f} SHORT by {rem:.2f}s")
        print(f"DEBUG SHORT S{scene} {o0:.2f}-{o1:.2f} rem={rem:.2f} "
              f"stems={stems} cands={cover_candidates(stems, scene, None if slot else repeat_sig)} "
              f"cands_all={cover_candidates(stems, scene, None if slot else repeat_sig, donors=True)} "
              f"used={ {s: used.get(s) for s in set(stems) | set(ALL_STEMS)} } "
              f"stills={dict(still_uses)}")
        return False
    return True

# ---- MANUAL STILL SCENES (pre-claimed) ----
add(4, "STILL:STB_S04.png", "S", 0.0, 1.0, 17.9, 20.4, move="push-in")
still_uses["STB_S04.png"] += 1
matchlog.append("S04 <- MANUAL STILL STB_S04 (own still, wave-off staging)")
add(14, "STILL:STB_S14.png", "S", 0.0, 1.0, 90.0, 93.6, move="push-in")
still_uses["STB_S14.png"] += 1
add(14, "STILL:STB_S14_V2.png", "S", 0.0, 1.0, 93.6, 97.2, move="pan-right")
still_uses["STB_S14_V2.png"] += 1
matchlog.append("S14 <- MANUAL STILLS STB_S14 + STB_S14_V2 (own stills)")
add(16, "STILL:STB_S16.png", "S", 0.0, 1.0, 104.0, 110.7, move="push-in")
still_uses["STB_S16.png"] += 1
matchlog.append("S16 <- MANUAL STILL STB_S16 (own still; L38 captioned, not performed)")
add(19, "STILL:STB_S19.png", "S", 0.0, 1.0, 129.8, 137.0, move="push-in")
still_uses["STB_S19.png"] += 1
matchlog.append("S19 <- MANUAL STILL STB_S19 (own still, confession lean)")
add(25, "STILL:STB_S25.png", "S", 0.0, 1.0, 186.7, 190.8, move="push-in")
still_uses["STB_S25.png"] += 1
matchlog.append("S25 crackle tail <- MANUAL STILL STB_S25 (vista closing image)")

# ---- MANUAL WARPS (pre-claimed BEFORE the scene loop) ----
MANUAL_WARPS = {}
_w9 = WORDS["s09_t1"]
_shout = _w9[0]
assert norm(_shout["raw"]) == "unacceptable", f"S09 shout word: {_shout}"
# truncate the shout to onset+0.5s so k lands in band (0.4/0.5 = 0.80)
_shout_t1 = min(_shout["e"], _shout["s"] + 0.5)
MANUAL_WARPS[(9, 15)] = {
    "take": "s09_t1", "take_span": (_shout["s"], _shout_t1),
    "song_span": (56.6, 57.0),
    "take_words": [{"word": _shout["raw"], "start": _shout["s"], "end": _shout_t1}],
    "song_words": [{"word": "Unacceptable", "start": 56.6, "end": 57.0}],
    "note": "Boss shout alone (L15), truncated to onset+0.5s"}
_sw1718 = song_words_in(57.7, 59.7)
_tw1718 = [w for w in _w9 if w["s"] >= 6.0]
_units = align_units(_tw1718, _sw1718)
assert _units, "S09 L17+L18 alignment failed"
MANUAL_WARPS[(9, "L17+L18")] = {
    "take": "s09_t1",
    "take_span": (_units[0]["tw"][0], _units[-1]["tw"][1]),
    "song_span": (57.7, 60.0),
    "take_words": [{"word": u["tw"][2], "start": u["tw"][0], "end": u["tw"][1]}
                   for u in _units],
    "song_words": [{"word": u["sw"][2], "start": u["sw"][0], "end": u["sw"][1]}
                   for u in _units],
    "note": "L17+L18 warp; L19 repeat rides tail (not sung)"}
# S08 L14: performed-but-unverified "Sigh" token span -> linear warp.
_w8 = WORDS["s08_t1"]
_sigh = [w for w in _w8 if w["w"] == "sigh"]
assert _sigh, "S08 Sigh token missing"
_sg = _sigh[0]
MANUAL_WARPS[(8, 14)] = {
    "take": "s08_t1", "take_span": (_sg["s"], _sg["e"]),
    "song_span": (52.0, 53.7),
    "take_words": [{"word": _sg["raw"], "start": _sg["s"], "end": _sg["e"]}],
    "song_words": [{"word": w["raw"], "start": w["s"], "end": w["e"]}
                   for w in song_words_in(52.0, 53.7)],
    "note": "L14 performed-but-unverified (Sigh token span), linear warp"}
# S25 L66: extended warp incl. walk-in (take 1.0-4.88 -> song 178.7-184.0).
_w25 = WORDS["s25_t1"]
_sw66 = song_words_in(180.0, 184.0)
_tw66 = [w for w in _w25 if w["s"] >= 1.8]
_u66 = align_units(_tw66, _sw66)
assert _u66, "S25 L66 alignment failed"
MANUAL_WARPS[(25, 66)] = {
    "take": "s25_t1", "take_span": (1.0, _u66[-1]["tw"][1]),
    "song_span": (178.7, 184.0),
    "take_words": [{"word": u["tw"][2], "start": u["tw"][0], "end": u["tw"][1]}
                   for u in _u66],
    "song_words": [{"word": u["sw"][2], "start": u["sw"][0], "end": u["sw"][1]}
                   for u in _u66],
    "note": "L66 warp extended to take 1.0 (walk-in rides warp; dup figure at 0.5 excluded)"}
for (sc, lid), mw in MANUAL_WARPS.items():
    claim(mw["take"], mw["take_span"][0], mw["take_span"][1])

# ---- CROSS-MV CALLBACKS (Telegram msg 932, STANDING for MV-30/31/32) ----
# Montage-reuse of MV-30 KEEP footage as COVERAGE (never a primary KEEP
# take). Hard rules: each clip (one span of one take) used AT MOST ONCE;
# no two callbacks from the same MV-30 take within 30s of each other in
# MV-31 song time; words AND context must match; k=1.0 (fast cut, no
# warp). The 30s rule is clip-level: it guards the same footage
# reappearing close together. (The song itself repeats every line within
# 30s, so a line-level reading would void the directive; the clip-level
# reading is the enforceable one.) Source words verified against MV-30
# take ASR (work/qc/asr_takes.json + asr_volley2/3); contexts from MV-30
# TAKE_HISTORY.md QC notes. MV-32 has no takes yet — not a source.
MV30 = "/home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine/takes/"
CALLBACKS = [
  # CB-1: S07 wordless dust tail — hero grin + confetti/dust burst after
  # the 2nd Smoove pop (ASR silent 7.36-10.0); matches S07's dust-off cloud.
  {"id": "CB-1", "scene": 7, "out": (43.4, 45.4),
   "file": MV30 + "mv30_s05_t1.mp4", "take": "mv30_s05_t1",
   "take_span": (7.36, 9.36), "words": "(wordless — ASR silent 7.36-10.0)",
   "context": "hero grin + confetti/dust burst after 2nd Smoove pop (S05 t1, 8.5s frame)"},
  # CB-2: S11 L22 head — 'get your booty' (get held 3.46-5.76).
  {"id": "CB-2", "scene": 11, "out": (65.3, 68.36),
   "file": MV30 + "mv30_s04_t1.mp4", "take": "mv30_s04_t1",
   "take_span": (3.46, 6.52), "words": "get your booty",
   "context": "hero mid-swing, pickaxe on shoulder, profile (S04 t1)"},
  # CB-3: S23 L60 head — full Smoove line, 1st delivery.
  {"id": "CB-3", "scene": 23, "out": (162.2, 164.9),
   "file": MV30 + "mv30_s05_t1.mp4", "take": "mv30_s05_t1",
   "take_span": (0.0, 2.70), "words": "Blow your shit smoove off",
   "context": "hero centre, balloon-pop gag (S05 t1)"},
  # CB-4: S23 L59 full — 'hole in the coal mine' (touches CB-2's span at
  # 6.52, no frame overlap; 94s from CB-2 in song time).
  {"id": "CB-4", "scene": 23, "out": (159.7, 162.2),
   "file": MV30 + "mv30_s04_t1.mp4", "take": "mv30_s04_t1",
   "take_span": (6.52, 9.02), "words": "hole in the coal mine",
   "context": "hero mid-swing, pickaxe on shoulder, profile (S04 t1)"},
  # CB-5: S23 L61 full — Smoove line, 2nd delivery, different take from
  # CB-3 (confetti-rain staging).
  {"id": "CB-5", "scene": 23, "out": (166.2, 168.9),
   "file": MV30 + "mv30_s11_t1.mp4", "take": "mv30_s11_t1",
   "take_span": (5.60, 8.30), "words": "Blow your shit smoove off",
   "context": "confetti rain, balloon pop #2 (S11 t1)"},
]
cb_used = {}
def _cb_validate():
    import os as _os
    for cb in CALLBACKS:
        assert _os.path.exists(cb["file"]), f"callback source missing: {cb['file']}"
        t0, t1 = cb["take_span"]
        assert 0.0 <= t0 < t1 <= 10.0, f"{cb['id']} take_span out of range"
        o0, o1 = cb["out"]
        assert abs((o1 - o0) - (t1 - t0)) < 0.01, f"{cb['id']} out/take length mismatch (k must be 1.0)"
        sw = [s for s in SCENES if s[0] == cb["scene"]][0]
        assert sw[1] - 0.01 <= o0 and o1 <= sw[2] + 0.01, f"{cb['id']} out outside scene window"
    for i, a in enumerate(CALLBACKS):
        for b in CALLBACKS[i + 1:]:
            assert not (a["out"][0] < b["out"][1] - 0.01 and
                        b["out"][0] < a["out"][1] - 0.01), \
                f"callbacks {a['id']} and {b['id']} overlap in song time"
            if a["take"] == b["take"]:
                gap = max(b["out"][0] - a["out"][1], a["out"][0] - b["out"][1])
                assert gap >= 30.0, \
                    f"callbacks {a['id']} and {b['id']} same take within 30s ({gap:.1f}s)"
                assert not (a["take_span"][0] < b["take_span"][1] - 0.01 and
                            b["take_span"][0] < a["take_span"][1] - 0.01), \
                    f"callbacks {a['id']} and {b['id']} share take frames"
_cb_validate()
def place_callback(cb):
    add(cb["scene"], cb["take"] + ".mp4", "B", cb["take_span"][0], 1.0,
        cb["out"][0], cb["out"][1], take_span=list(cb["take_span"]),
        src=cb["file"], cb_id=cb["id"], words=cb["words"],
        context=cb["context"],
        note=f"CALLBACK (msg 932): {cb['take']} "
             f"[{cb['take_span'][0]:.2f}-{cb['take_span'][1]:.2f}] -> "
             f"song [{cb['out'][0]:.2f}-{cb['out'][1]:.2f}]")
    cb_used.setdefault(cb["take"], []).append(cb["take_span"])
    matchlog.append(f"S{cb['scene']:02d} <- CALLBACK {cb['id']} "
                    f"{cb['take']} [{cb['take_span'][0]:.2f}-{cb['take_span'][1]:.2f}] "
                    f"'{cb['words']}' -> song [{cb['out'][0]:.2f}-{cb['out'][1]:.2f}]")

# ---- scene loop ----
ptr = {s: 0 for s in ALL_STEMS}
for (n, w0, w1, tag, stem) in SCENES:
    if n in (4, 14, 16, 19):
        continue  # manual still scenes, fully placed
    stems = [SCENE_TAKES[n]] if n in SCENE_TAKES else []
    if tag == "COVER":
        donors = VIDEO_DONORS.get(n, [])
        cur_cb = w0
        for cb in sorted([c for c in CALLBACKS if c["scene"] == n],
                         key=lambda c: c["out"][0]):
            if cb["out"][0] > cur_cb + 0.02:
                fill(n, donors, cur_cb, cb["out"][0], repeat_sig=None,
                     allow_still=True)
            place_callback(cb)
            cur_cb = cb["out"][1]
        if cur_cb < w1 - 0.02:
            fill(n, donors, cur_cb, w1, repeat_sig=None, allow_still=True)
        continue
    if n == 1:
        add(1, "mv31_s01_t1.mp4", "C", 0.0, 1.0, 0.0, 4.3,
            note="wordless opener, plate tear 1.0-1.5 inside span")
        claim("s01_t1", 0.0, 4.3)
        matchlog.append("S01 <- take 0-4.3 k=1.0 (wordless)")
        continue
    lines = [(lid, LINE_MAP[lid][0], LINE_MAP[lid][1], LINE_MAP[lid][2])
             for lid in SCENE_LINES[n]]
    matched = {}
    for (lid, txt, ls, le) in lines:
        if (n, lid) in FORCE_COVER:
            matchlog.append(f"S{n} L{lid} <- FORCE COVER "
                            f"({FORCE_COVER[(n, lid)]})")
            continue
        if (n, lid) in MANUAL_WARPS:
            mw = MANUAL_WARPS[(n, lid)]
            matched[lid] = {"manual": mw}
            matchlog.append(f"S{n} L{lid} <- MANUAL {mw['take']} "
                            f"[{mw['take_span'][0]:.2f}-{mw['take_span'][1]:.2f}] "
                            f"-> song [{mw['song_span'][0]:.2f}-{mw['song_span'][1]:.2f}]")
            continue
        if (n, "L17+L18") in MANUAL_WARPS and lid in (17, 18):
            if lid == 17:
                mw = MANUAL_WARPS[(n, "L17+L18")]
                matched[lid] = {"manual": mw}
                matchlog.append(f"S{n} L17+L18 <- MANUAL {mw['take']} "
                                f"[{mw['take_span'][0]:.2f}-{mw['take_span'][1]:.2f}] "
                                f"-> song [{mw['song_span'][0]:.2f}-{mw['song_span'][1]:.2f}]")
            else:
                matched[lid] = {"covered_by": 17}
            continue
        stem_take = SCENE_TAKES[n]
        win = find_line_window(stem_take, txt, ptr[stem_take])
        if not win:
            warnings.append(f"S{n} L{lid} '{txt}' UNMATCHED in take")
            continue
        tws = WORDS[stem_take][win[0]:win[1]]
        sws = song_words_in(ls, le)
        units = align_units(tws, sws)
        if not units:
            warnings.append(f"S{n} L{lid} '{txt}' ALIGNMENT FAILED "
                            f"(take {len(tws)}w vs song {len(sws)}w)")
            continue
        t0, t1 = tws[0]["s"], tws[-1]["e"]  # full matched window (not
        # just the aligned units: a song word starting on the line
        # boundary must not truncate the take span)
        k = (le - ls) / (t1 - t0)
        trunc_note = ""
        if k < WARP_K_LO:
            # truncate the take span to last-word-start + 0.5s
            new_t1 = min(t1, units[-1]["tw"][0] + 0.5)
            if new_t1 > t0 + 0.3:
                trunc_note = (f"take span truncated {t1:.2f}->{new_t1:.2f} "
                              f"(k {k:.2f} < {WARP_K_LO})")
                t1 = new_t1
                k = (le - ls) / (t1 - t0)
        ptr[stem_take] = win[1]
        matched[lid] = {"units": units, "take": stem_take,
                        "take_span": (t0, t1), "song_span": (ls, le)}
        claim(stem_take, t0, t1)
        matchlog.append(f"S{n} L{lid} <- {stem_take} [{t0:.2f}-{t1:.2f}] "
                        f"'{' '.join(u['word'] for u in units)}' "
                        f"k={k:.2f}" + (f" [{trunc_note}]" if trunc_note else ""))
    vocal_len = sum(LINE_MAP[lid][2] - LINE_MAP[lid][1]
                    for lid in SCENE_LINES[n] if lid in matched)
    pool_len = sum(DURS[s] for s in stems)
    pool_len -= sum(sum(b - a for (a, b) in used.get(s, [])) for s in stems)
    need_cover = (w1 - w0) - vocal_len
    k_cover = 1.0
    if need_cover > pool_len > 0:
        k_cover = min(COVER_K_SOFT, need_cover / pool_len)
    scene_sigs = [content_of(txt) for _, txt, _, _ in lines]
    cur = adv_past_preplaced(n, w0)
    for (lid, txt, ls, le) in lines:
        if le <= cur + 0.02:
            matchlog.append(f"S{n} L{lid} <- covered by prior warp "
                            f"({ls:.1f}-{le:.1f} inside {cur:.1f})")
            continue
        if lid in matched and "manual" in matched[lid]:
            mw = matched[lid]["manual"]
            s0, s1 = mw["song_span"]
            if s0 > cur + 0.02:
                fill(n, stems, cur, s0, k_cover, repeat_sig=scene_sigs)
            seg = add(n, f"mv31_{mw['take']}.mp4", "W",
                      mw["take_span"][0],
                      (s1 - s0) / (mw["take_span"][1] - mw["take_span"][0]),
                      s0, s1, take_span=list(mw["take_span"]),
                      song_span=list(mw["song_span"]),
                      take_words=mw["take_words"],
                      song_words=mw["song_words"],
                      note=mw.get("note", ""))
            k = seg["k"]
            if not (WARP_K_LO <= k <= WARP_K_HI):
                warnings.append(f"S{n} L{lid} manual warp k={k:.2f} OUT OF BAND")
            cur = adv_past_preplaced(n, max(cur, s1))
        elif lid in matched and "covered_by" in matched[lid]:
            cur = max(cur, le)
        elif lid in matched:
            mm = matched[lid]
            units = mm["units"]
            t0, t1 = mm["take_span"]
            s0, s1 = mm["song_span"]
            k = (s1 - s0) / (t1 - t0)
            if s0 > cur + 0.02:
                fill(n, stems, cur, s0, k_cover, repeat_sig=scene_sigs)
            add(n, f"mv31_{mm['take']}.mp4", "W", t0, k, s0, s1,
                take_span=[t0, t1], song_span=[s0, s1],
                take_words=[{"word": u["tw"][2], "start": u["tw"][0],
                             "end": min(u["tw"][1], t1)} for u in units],
                song_words=[{"word": u["sw"][2], "start": u["sw"][0],
                             "end": u["sw"][1]} for u in units])
            if not (WARP_K_LO <= k <= WARP_K_HI):
                warnings.append(f"S{n} L{lid} warp k={k:.2f} OUT OF BAND")
            cur = adv_past_preplaced(n, max(cur, s1))
        else:
            rs = None if (n, lid) in FORCE_COVER else scene_sigs
            if ls > cur + 0.02:
                fill(n, stems, cur, ls, k_cover, repeat_sig=rs)
            fill(n, stems, ls, le, k_cover, slot=True)
            cur = adv_past_preplaced(n, max(cur, le))
    cur = adv_past_preplaced(n, cur)
    for cb in sorted([c for c in CALLBACKS if c["scene"] == n],
                     key=lambda c: c["out"][0]):
        if cb["out"][0] > cur + 0.02:
            fill(n, stems, cur, cb["out"][0], k_cover,
                 repeat_sig=scene_sigs)
        place_callback(cb)
        cur = adv_past_preplaced(n, max(cur, cb["out"][1]))
    if cur < w1 - 0.02:
        fill(n, stems, cur, w1, k_cover, repeat_sig=scene_sigs)
    if n == 25:
        assert abs(cur - 190.8) < 0.05, f"S25 cur {cur} != 190.8"

# micro-gap closure (<=0.3s)
plan.sort(key=lambda z: z["out"][0])
for idx in range(1, len(plan)):
    prev, cur = plan[idx - 1], plan[idx]
    gap = cur["out"][0] - prev["out"][1]
    if 0 < gap <= 0.3 and prev["scene"] == cur["scene"] and prev["kind"] != "S":
        take_len = (prev["out"][1] - prev["out"][0]) / prev["k"]
        prev["out"][1] = cur["out"][0]
        prev["k"] = round((prev["out"][1] - prev["out"][0]) / take_len, 4)

# hole check + frame partition
final = []
for (n, w0, w1, tag, stem) in SCENES:
    f0, f1 = round(w0 * FPS), round(w1 * FPS)
    items = sorted([p for p in plan if p["scene"] == n],
                   key=lambda z: z["out"][0])
    t = w0
    for it in items:
        if it["out"][0] > t + 0.05:
            warnings.append(f"S{n} HOLE {t:.2f}-{it['out'][0]:.2f}")
        t = max(t, it["out"][1])
    if t < w1 - 0.05:
        warnings.append(f"S{n} TAIL HOLE {t:.2f}-{w1:.2f}")
    bounds = [f0] + [round(it["out"][1] * FPS) for it in items]
    bounds[-1] = f1
    rows = []
    for i, it in enumerate(items):
        if bounds[i + 1] - bounds[i] < 3 and rows:
            rows[-1]["frames"][1] = bounds[i + 1]
            rows[-1]["out"][1] = it["out"][1]
            continue
        it["frames"] = [bounds[i], bounds[i + 1]]
        rows.append(it)
    if rows: rows[-1]["frames"][1] = f1
    final.extend(rows)
total = sum(r["frames"][1] - r["frames"][0] for r in final)
target = round(190.8 * FPS)
audit_bad = []
for stem, ivs in used.items():
    ivs = sorted(ivs)
    for a in range(1, len(ivs)):
        if ivs[a][0] < ivs[a - 1][1] - 0.15:
            audit_bad.append(f"{stem} {ivs[a-1]} x {ivs[a]}")
print(f"segments: {len(final)}  total frames: {total} (target {target})")
for ml in matchlog: print("MATCH:", ml)
for w in warnings: print("WARN:", w)
for b in audit_bad: print("AUDIT-OVERLAP:", b)
n_w = sum(1 for r in final if r["kind"] == "W")
n_c = sum(1 for r in final if r["kind"] == "C")
n_s = sum(1 for r in final if r["kind"] == "S")
n_b = sum(1 for r in final if r["kind"] == "B")
f_w = sum(r["frames"][1] - r["frames"][0] for r in final if r["kind"] == "W")
f_c = sum(r["frames"][1] - r["frames"][0] for r in final if r["kind"] == "C")
f_s = sum(r["frames"][1] - r["frames"][0] for r in final if r["kind"] == "S")
f_b = sum(r["frames"][1] - r["frames"][0] for r in final if r["kind"] == "B")
print(f"warp segs: {n_w} ({f_w}f / {f_w/FPS:.1f}s)  cover segs: {n_c} "
      f"({f_c}f / {f_c/FPS:.1f}s)  still segs: {n_s} ({f_s}f / {f_s/FPS:.1f}s)  "
      f"callback segs: {n_b} ({f_b}f / {f_b/FPS:.1f}s)")
print("still uses:", dict(still_uses))
max_k = max((r["k"] for r in final if r["kind"] == "C"), default=1.0)
print(f"max cover k: {max_k:.2f}")
assert total == target, f"total {total} != target {target}"
assert not any("HOLE" in w or "SHORT" in w for w in warnings), \
    "plan has holes/shorts — fix before building"
assert not audit_bad, "plan has overlapping claims — fix before building"
# out-span partition audit (S18 bug): the final segments must tile
# the song with no out-span overlaps. The hole check above runs on
# the pre-merge list and cannot see a stretch that overlaps a still
# (the partition merge then hides the still entirely).
_sorted = sorted(final, key=lambda z: z["out"][0])
for _a, _b in zip(_sorted, _sorted[1:]):
    assert _b["out"][0] >= _a["out"][1] - 0.02, \
        f"out-span overlap: {_a['take']} {_a['out']} x {_b['take']} {_b['out']}"
# implied take-span audit: every C/B segment's take span must fit
# inside its 10.0s source take; every W span likewise.
for _r in final:
    if _r["kind"] in ("C", "B"):
        _tl = (_r["out"][1] - _r["out"][0]) / _r["k"]
        assert _r["take_start"] + _tl <= 10.02, \
            (f"segment take span overruns take: {_r['take']} "
             f"[{_r['take_start']}, {_r['take_start'] + _tl:.2f}]")
    if _r["kind"] == "W":
        assert 0.0 <= _r["take_span"][0] and _r["take_span"][1] <= 10.02, \
            f"warp take span out of range: {_r['take']} {_r['take_span']}"
json.dump(final, open(os.path.join(SW, "plan.json"), "w"), indent=1)
with open(os.path.join(P, "CUTLIST.md"), "w") as f:
    f.write("# MV-31 CUTLIST — \"GTA6 Happened\"\n\n")
    f.write(f"{len(final)} segments, frame-exact partition of {total} frames "
            f"/ {total/FPS:.3f}s (target {target}).\n")
    f.write("WARP = PCHIP frame-map word-synced singing segment "
            "(render_warp.py, renderer B, nearest-frame, earlier-frame bias).\n")
    f.write("COVER = non-sung fill from keep-take complement spans "
            "(k = cover stretch; >1.45 GREY).\n")
    f.write("STILL = Ken Burns stills-in-motion from a PASS-graded "
            "storyboard still (move noted).\n")
    f.write("CALLBACK (B) = msg-932 cross-MV montage reuse of an MV-30 "
            "KEEP take span at k=1.0 (coverage, never a primary take; "
            "each clip once, no same-take pair within 30s; see "
            "CALLBACKS_LOG.md).\n\n")
    f.write("| Frames | Scene | Take | Kind | Take start (s) | k | Out (s) |\n")
    f.write("|---|---|---|---|---|---|---|\n")
    for r in final:
        f.write(f"| {r['frames'][0]}–{r['frames'][1]} | S{r['scene']:02d} | "
                f"{r['take']} | {r['kind']} | {r['take_start']:.2f} | "
                f"{r['k']:.3f} | {r['out'][0]:.2f}–{r['out'][1]:.2f} |\n")
with open(os.path.join(SW, "CALLBACKS_LOG.md"), "w") as f:
    f.write("# MV-31 Cross-MV Callback Log (Telegram msg 932)\n\n")
    f.write("Montage-reuse of MV-30 KEEP footage as coverage only (never a "
            "primary KEEP take). Each clip (one span of one take) used at "
            "most once; no two callbacks from the same MV-30 take within "
            "30s of each other in MV-31 song time (clip-level rule — the "
            "song itself repeats every line within 30s, so a line-level "
            "reading would void the directive). All k=1.0 fast cuts; the "
            "track audio carries the words.\n\n")
    f.write("| ID | Target (song) | Source clip | Words | Context | 30s clearance |\n")
    f.write("|---|---|---|---|---|---|\n")
    for cb in CALLBACKS:
        same = [o for o in CALLBACKS if o["take"] == cb["take"]
                and o["id"] != cb["id"]]
        clr = "only use of this take" if not same else \
            f"{min(abs(cb['out'][0] - o['out'][1]) for o in same):.1f}s from " \
            f"{same[0]['id']} (same take)"
        f.write(f"| {cb['id']} | S{cb['scene']:02d} "
                f"{cb['out'][0]:.2f}–{cb['out'][1]:.2f} | {cb['take']} "
                f"[{cb['take_span'][0]:.2f}–{cb['take_span'][1]:.2f}] | "
                f"{cb['words']} | {cb['context']} | {clr} |\n")
    f.write("\n## Not used (considered, declined)\n\n")
    f.write("- S23 L60/L61 Smoove callbacks from mv30_s05_t1/s11_t1 are "
            "CB-3/CB-5 (used). The remaining Smoove spans (s05 2nd "
            "delivery 4.62–7.36, s11 1st delivery 0.00–3.58) are reserve, "
            "unneeded once CB-1/CB-3/CB-5 filled their slots.\n")
    f.write("- mv30_s02_t1 tail (held grave pose, lantern, mouths closed) "
            "NOT used for L21/L38 [Call]: the ear hand-check found those "
            "lines NOT performed in the song; a callback singing them "
            "would contradict the track. Captioned only.\n")
    f.write("- MV-32: no takes exist yet; not a callback source.\n")
print("plan.json + CUTLIST.md written")
