#!/usr/bin/env python3
"""MV-32 assembly planner. Adapted from MV-31's plan_build_mv31.py
(same alignment/warp/fill machinery), retargeted to MV-32's 24-scene
frame-exact partition of the 172.400s track (4138 frames @ 24fps).

MV-32 state entering assembly: 18/24 primary KEEPS. Owed scenes after
volleys 8-9 (every one had >=2 genuinely-new-class volleys; most 3-4):
 S03/S07/S17 -> their provenance-chained stills (Ken Burns covers;
   S03/S17 stills ARE their scenes' event images: the swing peak, the
   fry cascade);
 S05 -> donor video (earlier takes' complements) + chained still;
 S22 -> its landed t1 take as a DISCLOSED cover (defect was the
   unperformed parting + drift, not a hard defect; all 4 lines
   FORCE_COVER so no warp is claimed on unverified singing);
 S23 -> CB-6 callback (MV-31 S15, msg 932) on L60 + donor video +
   the chained swing-peak still (BAG SWING #3). t1 stays BANNED
   (front-butt, msg 939).
FORCE_COVER lines (per TAKE_HISTORY QC): (2,5) L5 repeat not sung;
(16,39) L39 repeat not sung.
Manual stills pre-placed: S01 head 0-7.20 (the ignition still under
the instrumental — the plan's banger frame), S24 crackle tail
166.68-172.40 (stb_s24.webp), S03/S07/S17 full windows, S23 peak span.
Donor rule kept from MV-31: fills draw on the scene's own take first,
then EARLIER scenes' takes only (claims-first starvation guard).
Warp k band [0.60, 1.70] with MV-31's truncation rule; cover stretch
cap 1.70 (GREY > 1.45, logged). Parent policy: a smooth warp whose
local speed dips below the 0.50 floor but passes render measures is
GREY-WITH-EVIDENCE, disclosed, not structural.
Output: work/swing/plan.json + CUTLIST.md + review table."""
import json, os, re, subprocess
from collections import Counter

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(P, "work/swing")
FPS = 24
TRACK_DUR = 172.4

SCENES = [
 (1, 0.0, 25.82, "SINGING", "s01_t1"),
 (2, 25.82, 32.00, "SINGING", "s02_t1"),
 (3, 32.00, 35.26, "STILLSCENE", None),
 (4, 35.26, 44.78, "SINGING", "s04_t2"),
 (5, 44.78, 51.18, "COVER", None),
 (6, 51.18, 56.44, "SINGING", "s06_t1"),
 (7, 56.44, 57.64, "STILLSCENE", None),
 (8, 57.64, 59.06, "SINGING", "s08_t1"),
 (9, 59.06, 64.26, "SINGING", "s09_t1"),
 (10, 64.26, 68.68, "SINGING", "s10_t1"),
 (11, 68.68, 76.38, "SINGING", "s11_t1"),
 (12, 76.38, 79.60, "SINGING", "s12_t1"),
 (13, 79.60, 84.24, "SINGING", "s13_t1"),
 (14, 84.24, 89.00, "SINGING", "s14_t1"),
 (15, 89.00, 90.60, "SINGING", "s15_t1"),
 (16, 90.60, 95.68, "SINGING", "s16_t1"),
 (17, 95.68, 101.76, "STILLSCENE", None),
 (18, 101.76, 107.66, "SINGING", "s18_t1"),
 (19, 107.66, 115.16, "SINGING", "s19_t1"),
 (20, 115.16, 120.56, "SINGING", "s20_t1"),
 (21, 120.56, 126.60, "SINGING", "s21_t1"),
 (22, 126.60, 135.80, "SINGING", "s22_t1"),
 (23, 135.80, 149.34, "COVER", None),
 (24, 149.34, 172.40, "SINGING", "s24_t1"),
]
LINES = [
 (1,"Coal mines are calling",7.2,9.46),
 (2,"Spread them cheeks wide",12.34,18.7),
 (3,"Coal inside",18.84,19.98),
 (4,"Get your bootyhole in the coal",25.82,27.76),
 (5,"Get your bootyhole in the coal",29.06,31.18),
 (6,"Spread them cheeks wide",32.0,34.24),
 (7,"Coal inside",34.24,35.26),
 (8,"Blow your shit smoove off",35.26,37.02),
 (9,"Blow your shit smoove off",37.06,38.62),
 (10,"Off your shoulders",39.18,41.24),
 (11,"Smoove off your shoulders",41.3,43.98),
 (12,"Spread them cheeks wide",44.78,46.72),
 (13,"Coal inside",46.98,47.92),
 (14,"Spread them cheeks wide",47.94,49.56),
 (15,"Coal inside",50.12,51.12),
 (16,"Put the fries in the bag",51.18,52.92),
 (17,"They hired the kid",52.96,54.42),
 (18,"Lied to your face",54.7,55.84),
 (19,"Nigga it's over",56.44,57.58),
 (20,"Coal mines are calling",57.64,59.02),
 (21,"Get your bootyhole in the coal",59.06,62.34),
 (22,"Get your bootyhole in the coal",62.38,64.18),
 (23,"Spread them cheeks wide",64.26,65.98),
 (24,"Coal inside",65.98,66.92),
 (25,"Blow your shit smoove off",66.94,68.68),
 (26,"Blow your shit smoove off",68.68,70.22),
 (27,"Off your shoulders",70.56,72.06),
 (28,"Smoove off your shoulders",72.88,76.26),
 (29,"Money job ain't real",76.38,78.0),
 (30,"Clock in for nothing",78.06,79.54),
 (31,"Spread them cheeks wide",79.6,81.56),
 (32,"Coal inside",81.56,82.54),
 (33,"Unacceptable",82.64,84.08),
 (34,"It'll never end",84.24,85.74),
 (35,"Fries in the bag",85.84,87.16),
 (36,"Blow your shit smoove off",87.4,88.96),
 (37,"Coal mines are calling",89.0,90.24),
 (38,"Get your bootyhole in the coal",90.6,94.06),
 (39,"Get your bootyhole in the coal",94.06,95.58),
 (40,"Spread them cheeks wide",95.68,96.58),
 (41,"Coal inside",96.58,98.26),
 (42,"Blow your shit smoove off",98.26,101.76),
 (43,"Blow your shit smoove off",101.76,102.5),
 (44,"Off your shoulders",102.5,103.3),
 (45,"Smoove off your shoulders",103.32,107.32),
 (46,"Spread them cheeks",107.66,108.66),
 (47,"Wide",108.94,110.82),
 (48,"Coal inside",111.16,112.84),
 (49,"Spread them cheeks",113.94,115.0),
 (50,"Wide",115.16,117.28),
 (51,"Coal inside",117.42,119.16),
 (52,"Nigga it's over",119.16,120.36),
 (53,"Smoove off",120.56,123.72),
 (54,"Off your shoulders",123.74,125.84),
 (55,"It's over",125.88,126.54),
 (56,"Get your bootyhole in the coal",126.6,128.44),
 (57,"Get your bootyhole in the coal",129.72,131.62),
 (58,"Spread them cheeks wide",132.64,134.78),
 (59,"Coal inside",134.84,135.8),
 (60,"Blow your shit smoove off",135.8,137.56),
 (61,"Blow your shit smoove off",137.56,139.14),
 (62,"Off your shoulders",139.26,141.16),
 (63,"Smoove off your shoulders",141.7,143.98),
 (64,"Nigga it's over",145.34,146.54),
 (65,"Coal mines are calling",149.34,161.68),
 (66,"It's over",161.98,166.68),
]
LINE_MAP = {lid: (txt, s, e) for lid, txt, s, e in LINES}
SCENE_LINES = {
 1: [1, 2, 3], 2: [4, 5], 3: [6, 7], 4: [8, 9, 10, 11],
 5: [12, 13, 14, 15], 6: [16, 17, 18], 7: [19], 8: [20],
 9: [21, 22], 10: [23, 24, 25], 11: [26, 27, 28], 12: [29, 30],
 13: [31, 32, 33], 14: [34, 35, 36], 15: [37], 16: [38, 39],
 17: [40, 41, 42], 18: [43, 44, 45], 19: [46, 47, 48, 49],
 20: [50, 51, 52], 21: [53, 54, 55], 22: [56, 57, 58, 59],
 23: [60, 61, 62, 63, 64], 24: [65, 66],
}
SCENE_TAKES = {1: "s01_t1", 2: "s02_t1", 4: "s04_t2", 6: "s06_t1",
               8: "s08_t1", 9: "s09_t1", 10: "s10_t1", 11: "s11_t1",
               12: "s12_t1", 13: "s13_t1", 14: "s14_t1", 15: "s15_t1",
               16: "s16_t1", 18: "s18_t1", 19: "s19_t1", 20: "s20_t1",
               21: "s21_t1", 22: "s22_t1", 24: "s24_t1"}
FORCE_COVER = {
 (2, 5): "L5 repeat NOT sung (take sings L4 once; ambient after ~3s)",
 (9, 22): "L22 repeat performed-but-unverified (RMS voice-active 6-8s; ASR silent after 4.5s)",
 (16, 39): "L39 repeat NOT sung (take sings L38 once; ambient after ~4s)",
 (6, 18): "L18 performed-but-unverified (QC) — ASR does not verify the line; fill carries the span",
 (18, 45): "L45 performed-but-unverified (QC) — ASR merge of the repeat-dense chorus; fill carries the span",
 (20, 50): "S20 take sings improvised words (QC) — picture carries, track audio sings",
 (20, 51): "S20 take sings improvised words (QC)",
 (20, 52): "S20 take sings improvised words (QC)",
 (21, 53): "S21 take sings improvised words (QC) — picture carries, track audio sings",
 (21, 54): "S21 take sings improvised words (QC)",
 (21, 55): "S21 take sings improvised words (QC)",
 (24, 65): "S24 take sings one sustained improvised call (QC) — picture carries, track audio sings",
 (24, 66): "S24 take sings one sustained improvised call (QC)",
 (22, 56): "S22 t1 is a disclosed COVER (parting not performed) — no warp claimed",
 (22, 57): "S22 t1 cover — no warp claimed",
 (22, 58): "S22 t1 cover — no warp claimed",
 (22, 59): "S22 t1 cover — no warp claimed",
}
BLOCKED = {}
CHAIN = os.path.join(P, "work/stills/chain8")
STACK = os.path.join(P, "work/stills/stack")
STILL_FILES = {
 "stb_s01_v3.png": os.path.join(CHAIN, "stb_s01_v3.png"),
 "stb_s03_v3.png": os.path.join(CHAIN, "stb_s03_v3.png"),
 "stb_s05_v3.png": os.path.join(CHAIN, "stb_s05_v3.png"),
 "stb_s07_v3.png": os.path.join(CHAIN, "stb_s07_v3.png"),
 "stb_s17_v3.png": os.path.join(CHAIN, "stb_s17_v3.png"),
 "stb_s23_v3.png": os.path.join(CHAIN, "stb_s23_v3.png"),
 "stb_s24.webp": os.path.join(STACK, "stb_s24.webp"),
}
VIDEO_DONORS = {
 5: ["s04_t2", "s02_t1", "s01_t1"],
 23: ["s19_t1", "s21_t1", "s20_t1", "s18_t1", "s16_t1", "s13_t1",
      "s12_t1", "s10_t1"],
}
STILL_DONORS = {
 1: ["stb_s01_v3.png"],
 5: ["stb_s05_v3.png"],
 23: ["stb_s23_v3.png"],
 24: ["stb_s24.webp"],
}
STILL_USE_CAP = 3
COVER_K_SOFT = 1.45
COVER_K_HARD = 1.70
WARP_K_LO, WARP_K_HI = 0.60, 1.70
MISHEAR = {"cold": "coal", "crow": "coal", "smooth": "smoove",
           "move": "smoove", "shits": "shit", "nigger": "nigga",
           "nick": "nigga", "niggas": "nigga", "led": "left",
           "let": "left", "fry": "fries", "getting": "get",
           "whole": "hole", "he": "she", "dim": "them",
           "woody": "booty", "names": "mines", "gone": "gonna",
           "is": "its", "shmoove": "smoove"}
STOP = {"the", "a", "an", "and"}

def norm(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower().strip())
    return MISHEAR.get(w, w)
def content_of(text):
    return [t for t in (norm(w) for w in re.split(r"[\s,]+", text))
            if t and t not in STOP]

# ---------------- inputs ----------------
def load_take_words(stem):
    """Normalize the three on-disk ASR formats:
    (a) list of segments {words:[{w,s,e}]};
    (b) dict {words:[{word,start,end,probability}]};
    (c) dict {words:[{word,start,end}]} (patched runner)."""
    scene = stem.split("_")[0]  # s04_t2 -> s04
    path = os.path.join(P, "work/qc", scene, f"asr_{scene}.json")
    d = json.load(open(path))
    out = []
    def push(w, s, e, p):
        if p is not None and p < 0.10: return
        out.append({"w": norm(w), "s": float(s), "e": float(e),
                    "raw": w.strip()})
    if isinstance(d, list):
        for seg in d:
            for w in seg.get("words", []):
                push(w["w"], w["s"], w["e"], w.get("p", w.get("probability")))
    elif isinstance(d, dict) and "segments" in d:
        for seg in d["segments"]:
            for w in seg.get("words", []):
                if "w" in w:
                    push(w["w"], w["s"], w["e"],
                         w.get("p", w.get("probability")))
                else:
                    push(w["word"], w["start"], w["end"],
                         w.get("probability"))
    else:
        for w in d.get("words", []):
            if "w" in w:
                push(w["w"], w["s"], w["e"], w.get("p", w.get("probability")))
            else:
                push(w["word"], w["start"], w["end"], w.get("probability"))
    return sorted(out, key=lambda z: z["s"])

ALL_STEMS = sorted(set(SCENE_TAKES.values()))
WORDS = {s: load_take_words(s) for s in ALL_STEMS}
SONG = [{"w": norm(w["word"]), "s": w["start"], "e": w["end"],
         "raw": w["word"]}
        for w in json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]]
def take_dur(stem):
    f = os.path.join(P, "takes", f"mv32_{stem}.mp4")
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", f], capture_output=True,
        text=True).stdout.strip())
DURS = {s: take_dur(s) for s in ALL_STEMS}
STEM_SCENE = {v: k for k, v in SCENE_TAKES.items()}

def song_words_in(s0, s1):
    return [w for w in SONG if w["s"] >= s0 - 0.05 and w["s"] < s1 - 0.05]

def align_units(take_ws, song_ws):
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
    rem = o1 - o0
    placed = []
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
                seg = add(scene, f"mv32_{stem}.mp4", "C", st, k_use,
                          o1 - rem, o1 - rem + take_len * k_use)
                claim(stem, st, st + take_len)
                placed.append((seg, take_len))
                rem -= take_len * k_use; done = True; break
            if not done: break
    def try_stretch():
        nonlocal rem
        if rem <= 0.03 or not placed: return
        seg, take_len = placed[-1]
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
                o1 - rem, o1 - rem + use_len, move=move,
                still=STILL_FILES[name])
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
    if rem > 0.30:
        warnings.append(f"S{scene} fill {o0:.2f}-{o1:.2f} SHORT by {rem:.2f}s")
        return False
    return True

# ---- MANUAL STILL SCENES + PRE-PLACED STILLS ----
def manual_still(scene, name, o0, o1, move, note):
    add(scene, f"STILL:{name}", "S", 0.0, 1.0, o0, o1, move=move,
        still=STILL_FILES[name])
    still_uses[name] += 1
    matchlog.append(f"S{scene:02d} <- MANUAL STILL {name} ({note})")

manual_still(1, "stb_s01_v3.png", 0.0, 7.2, "push-in",
             "ignition still under the instrumental; frame 0 = the peak image")
manual_still(3, "stb_s03_v3.png", 32.0, 35.26, "push-in",
             "BAG SWING #1 peak image — chained still cover (fires #32/#43 refused)")
manual_still(7, "stb_s07_v3.png", 56.44, 57.64, "push-in",
             "Kid-at-the-line sting still (fires #34/#45 refused)")
manual_still(17, "stb_s17_v3.png", 95.68, 101.76, "push-in",
             "fry-cascade still (fires #38/#47 refused)")
manual_still(23, "stb_s23_v3.png", 141.70, 149.34, "push-in",
             "BAG SWING #3 peak image — chained still cover over L63/L64 + tail "
             "(fires #41/#49 refused; t1 front-butt banned)")
manual_still(24, "stb_s24.webp", 166.68, 172.40, "push-in",
             "crackle-outro closing still (own storyboard still)")

# ---- CROSS-MV CALLBACK CB-6 (msg 932) ----
MV31 = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened/takes/"
CALLBACKS = [
  {"id": "CB-6", "scene": 23, "out": (135.80, 137.86),
   "file": MV31 + "mv31_s15_t1.mp4", "take": "mv31_s15_t1",
   "take_span": (0.0, 2.06), "words": "Blow your shit smoove off",
   "context": "kneeling sack-swing, head down over the sack (MV-31 S15 t1)"},
]
for cb in CALLBACKS:
    assert os.path.exists(cb["file"]), f"callback source missing: {cb['file']}"
    assert abs((cb["out"][1] - cb["out"][0])
               - (cb["take_span"][1] - cb["take_span"][0])) < 0.01
def place_callback(cb):
    add(cb["scene"], cb["take"] + ".mp4", "B", cb["take_span"][0], 1.0,
        cb["out"][0], cb["out"][1], take_span=list(cb["take_span"]),
        src=cb["file"], cb_id=cb["id"], words=cb["words"],
        context=cb["context"],
        note=f"CALLBACK (msg 932): {cb['take']} "
             f"[{cb['take_span'][0]:.2f}-{cb['take_span'][1]:.2f}] -> "
             f"song [{cb['out'][0]:.2f}-{cb['out'][1]:.2f}]")
    matchlog.append(f"S{cb['scene']:02d} <- CALLBACK {cb['id']} "
                    f"{cb['take']} [{cb['take_span'][0]:.2f}-{cb['take_span'][1]:.2f}] "
                    f"'{cb['words']}' -> song [{cb['out'][0]:.2f}-{cb['out'][1]:.2f}]")

# ---- scene loop ----
ptr = {s: 0 for s in ALL_STEMS}
for (n, w0, w1, tag, stem) in SCENES:
    if tag == "STILLSCENE":
        continue  # fully placed manually
    stems = [SCENE_TAKES[n]] if n in SCENE_TAKES else []
    if tag == "COVER":
        donors = VIDEO_DONORS.get(n, [])
        cur_cb = adv_past_preplaced(n, w0)
        for cb in sorted([c for c in CALLBACKS if c["scene"] == n],
                         key=lambda c: c["out"][0]):
            if cb["out"][0] > cur_cb + 0.02:
                fill(n, donors, cur_cb, cb["out"][0], repeat_sig=None,
                     allow_still=True)
            place_callback(cb)
            cur_cb = adv_past_preplaced(n, max(cur_cb, cb["out"][1]))
        if cur_cb < w1 - 0.02:
            # respect pre-placed still spans inside the window: fill
            # only up to the next pre-placed start, jump it, repeat.
            while cur_cb < w1 - 0.02:
                nxt = w1
                for (p0, p1) in PREPLACED.get(n, []):
                    if p0 > cur_cb + 0.02:
                        nxt = min(nxt, p0)
                if nxt > cur_cb + 0.02:
                    fill(n, donors, cur_cb, nxt, repeat_sig=None,
                         allow_still=True)
                cur_cb = adv_past_preplaced(n, max(cur_cb, nxt))
                if nxt == w1:
                    break
        continue
    lines = [(lid, LINE_MAP[lid][0], LINE_MAP[lid][1], LINE_MAP[lid][2])
             for lid in SCENE_LINES[n]]
    matched = {}
    for (lid, txt, ls, le) in lines:
        if (n, lid) in FORCE_COVER:
            matchlog.append(f"S{n} L{lid} <- FORCE COVER "
                            f"({FORCE_COVER[(n, lid)]})")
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
        t0, t1 = tws[0]["s"], tws[-1]["e"]
        k = (le - ls) / (t1 - t0)
        trunc_note = ""
        if k < WARP_K_LO:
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
        if lid in matched:
            mm = matched[lid]
            units = mm["units"]
            t0, t1 = mm["take_span"]
            s0, s1 = mm["song_span"]
            k = (s1 - s0) / (t1 - t0)
            if s0 > cur + 0.02:
                fill(n, stems, cur, s0, k_cover, repeat_sig=scene_sigs)
            add(n, f"mv32_{mm['take']}.mp4", "W", t0, k, s0, s1,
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
    while cur < w1 - 0.02:
        nxt = w1
        for (p0, p1) in PREPLACED.get(n, []):
            if p0 > cur + 0.02:
                nxt = min(nxt, p0)
        if nxt > cur + 0.02:
            fill(n, stems, cur, nxt, k_cover, repeat_sig=scene_sigs)
        new_cur = adv_past_preplaced(n, max(cur, nxt))
        if new_cur <= cur + 0.02 and nxt == w1:
            break
        cur = new_cur
    if n == 24:
        assert abs(cur - TRACK_DUR) < 0.05 or cur >= 166.68 - 0.05, \
            f"S24 cur {cur}"

# micro-gap absorption (<=0.3s): extend the previous segment's out
# end to the next segment's start (and each scene's last segment to
# the window end). For C/B segments k is recomputed; for W segments
# the build clone-pads the <=7 extra frames at the joint.
plan.sort(key=lambda z: z["out"][0])
for idx in range(1, len(plan)):
    prev, cur = plan[idx - 1], plan[idx]
    gap = cur["out"][0] - prev["out"][1]
    if 0 < gap <= 0.3:
        if prev["kind"] in ("C", "B"):
            take_len = (prev["out"][1] - prev["out"][0]) / prev["k"]
            prev["out"][1] = cur["out"][0]
            prev["k"] = round((prev["out"][1] - prev["out"][0]) / take_len, 4)
        else:
            prev["out"][1] = cur["out"][0]
for (n, w0, w1, tag, stem) in SCENES:
    items = sorted([p for p in plan if p["scene"] == n],
                   key=lambda z: z["out"][0])
    if items and 0 < w1 - items[-1]["out"][1] <= 0.3:
        last = items[-1]
        if last["kind"] in ("C", "B"):
            take_len = (last["out"][1] - last["out"][0]) / last["k"]
            last["out"][1] = w1
            last["k"] = round((last["out"][1] - last["out"][0]) / take_len, 4)
        else:
            last["out"][1] = w1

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
target = round(TRACK_DUR * FPS)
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
_sorted = sorted(final, key=lambda z: z["out"][0])
for _a, _b in zip(_sorted, _sorted[1:]):
    assert _b["out"][0] >= _a["out"][1] - 0.02, \
        f"out-span overlap: {_a['take']} {_a['out']} x {_b['take']} {_b['out']}"
for _r in final:
    if _r["kind"] in ("C", "B"):
        _tl = (_r["out"][1] - _r["out"][0]) / _r["k"]
        # 10.35 tolerance: micro-gap absorption may extend a cover
        # segment's out end by <=0.3s past its claimed take span; the
        # build's tpad clone-pads those <=7 frames at the joint.
        assert _r["take_start"] + _tl <= 10.35, \
            (f"segment take span overruns take: {_r['take']} "
             f"[{_r['take_start']}, {_r['take_start'] + _tl:.2f}]")
    if _r["kind"] == "W":
        assert 0.0 <= _r["take_span"][0] and _r["take_span"][1] <= 10.02, \
            f"warp take span out of range: {_r['take']} {_r['take_span']}"
os.makedirs(SW, exist_ok=True)
json.dump(final, open(os.path.join(SW, "plan.json"), "w"), indent=1)
with open(os.path.join(P, "CUTLIST.md"), "w") as f:
    f.write("# MV-32 CUTLIST — \"Fries In The Bag\"\n\n")
    f.write(f"{len(final)} segments, frame-exact partition of {total} frames "
            f"/ {total/FPS:.3f}s (target {target}).\n")
    f.write("WARP = PCHIP frame-map word-synced singing segment "
            "(render_warp.py, renderer B, nearest-frame, earlier-frame bias).\n")
    f.write("COVER = non-sung fill from keep-take complement spans "
            "(k = cover stretch; >1.45 GREY).\n")
    f.write("STILL = Ken Burns stills-in-motion (move noted); S03/S17/S23 "
            "stills are the scenes' own provenance-chained event images.\n")
    f.write("CALLBACK (B) = msg-932 cross-MV montage reuse of an MV-31 "
            "KEEP take span at k=1.0 (coverage, never a primary take; "
            "each clip once; see work/swing/CALLBACKS_LOG.md).\n\n")
    f.write("| Frames | Scene | Take | Kind | Take start (s) | k | Out (s) |\n")
    f.write("|---|---|---|---|---|---|---|\n")
    for r in final:
        f.write(f"| {r['frames'][0]}–{r['frames'][1]} | S{r['scene']:02d} | "
                f"{r['take']} | {r['kind']} | {r['take_start']:.2f} | "
                f"{r['k']:.3f} | {r['out'][0]:.2f}–{r['out'][1]:.2f} |\n")
with open(os.path.join(SW, "CALLBACKS_LOG.md"), "w") as f:
    f.write("# MV-32 Cross-MV Callback Log (Telegram msg 932)\n\n")
    f.write("Montage-reuse of MV-30/MV-31 KEEP footage as coverage only "
            "(never a primary KEEP take). Each clip used at most once; "
            "no same-take pair within 30s in MV-32 song time. All k=1.0.\n\n")
    f.write("| ID | Target (song) | Source clip | Words | Context |\n")
    f.write("|---|---|---|---|---|\n")
    for cb in CALLBACKS:
        f.write(f"| {cb['id']} | S{cb['scene']:02d} "
                f"{cb['out'][0]:.2f}–{cb['out'][1]:.2f} | {cb['take']} "
                f"[{cb['take_span'][0]:.2f}–{cb['take_span'][1]:.2f}] | "
                f"{cb['words']} | {cb['context']} |\n")
    f.write("\n## Not used (considered, declined)\n\n")
    f.write("- CB-1 (MV-30 S22 -> S08), CB-2 (MV-31 S02 -> S15), CB-3 "
            "(MV-31 S09 -> S06), CB-4 (MV-31 S12 -> S16), CB-5 (MV-30 "
            "S19 -> S13), CB-7 (MV-31 S25 -> S24), CB-8 (MV-30 S18 -> "
            "S20): every one of those scenes landed a PRIMARY KEEP take "
            "in volleys 1-8; a primary take always beats callback "
            "coverage, so the callbacks stand down unused.\n")
    f.write("- MV-30 S19 -> S22 and MV-31 S02 -> S22 variants were "
            "considered for S22; S22's own landed t1 (disclosed cover) "
            "is the scene's own footage and wins the slot.\n")
print("plan.json + CUTLIST.md written")
