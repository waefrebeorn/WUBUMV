#!/usr/bin/env python3
"""MV-32 FIX1 assembly planner (campaign-2 re-cut).
One shot per scene per work/fix/FIX_LEDGER.md shot plan (~26 shots);
render pieces inside a shot are NOT edit units (pacing law counts
shots). Timing per msg 968 ribbon discipline: anchors from each
take's OWN ASR word timings; chunk (maximal word run bounded by
>=0.35s song pauses / line edges) -> SLIP (one offset per chunk,
verified per word) -> WARP last resort via render_warp PCHIP map,
slope-capped [0.50, 2.00] (msg 966) and QC-measured after build.
Covers: run-1 motion takes (improvised words, disclosed), donor
complements, callbacks CB-1 (intro) + CB-6 (S23) per msg 932.
No stills anywhere (msg 964). Output: work/fix/plan_fix1.json +
printed match log + pacing stats (the pre-encode gate record)."""
import json, os, re, subprocess, sys
from collections import Counter

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
FPS = 24
TRACK_DUR = 172.4
TARGET = round(TRACK_DUR * FPS)  # 4138

LINES = [
 (1,"Coal mines are calling",7.2,9.46),(2,"Spread them cheeks wide",12.34,18.7),
 (3,"Coal inside",18.84,19.98),(4,"Get your bootyhole in the coal",25.82,27.76),
 (5,"Get your bootyhole in the coal",29.06,31.18),(6,"Spread them cheeks wide",32.0,34.24),
 (7,"Coal inside",34.24,35.26),(8,"Blow your shit smoove off",35.26,37.02),
 (9,"Blow your shit smoove off",37.06,38.62),(10,"Off your shoulders",39.18,41.24),
 (11,"Smoove off your shoulders",41.3,43.98),(12,"Spread them cheeks wide",44.78,46.72),
 (13,"Coal inside",46.98,47.92),(14,"Spread them cheeks wide",47.94,49.56),
 (15,"Coal inside",50.12,51.12),(16,"Put the fries in the bag",51.18,52.92),
 (17,"They hired the kid",52.96,54.42),(18,"Lied to your face",54.7,55.84),
 (19,"Nigga it's over",56.44,57.58),(20,"Coal mines are calling",57.64,59.02),
 (21,"Get your bootyhole in the coal",59.06,62.34),(22,"Get your bootyhole in the coal",62.38,64.18),
 (23,"Spread them cheeks wide",64.26,65.98),(24,"Coal inside",65.98,66.92),
 (25,"Blow your shit smoove off",66.94,68.68),(26,"Blow your shit smoove off",68.68,70.22),
 (27,"Off your shoulders",70.56,72.06),(28,"Smoove off your shoulders",72.88,76.26),
 (29,"Money job ain't real",76.38,78.0),(30,"Clock in for nothing",78.06,79.54),
 (31,"Spread them cheeks wide",79.6,81.56),(32,"Coal inside",81.56,82.54),
 (33,"Unacceptable",82.64,84.08),(34,"It'll never end",84.24,85.74),
 (35,"Fries in the bag",85.84,87.16),(36,"Blow your shit smoove off",87.4,88.96),
 (37,"Coal mines are calling",89.0,90.24),(38,"Get your bootyhole in the coal",90.6,94.06),
 (39,"Get your bootyhole in the coal",94.06,95.58),(40,"Spread them cheeks wide",95.68,96.58),
 (41,"Coal inside",96.58,98.26),(42,"Blow your shit smoove off",98.26,101.76),
 (43,"Blow your shit smoove off",101.76,102.5),(44,"Off your shoulders",102.5,103.3),
 (45,"Smoove off your shoulders",103.32,107.32),(46,"Spread them cheeks",107.66,108.66),
 (47,"Wide",108.94,110.82),(48,"Coal inside",111.16,112.84),
 (49,"Spread them cheeks",113.94,115.0),(50,"Wide",115.16,117.28),
 (51,"Coal inside",117.42,119.16),(52,"Nigga it's over",119.16,120.36),
 (53,"Smoove off",120.56,123.72),(54,"Off your shoulders",123.74,125.84),
 (55,"It's over",125.88,126.54),(56,"Get your bootyhole in the coal",126.6,128.44),
 (57,"Get your bootyhole in the coal",129.72,131.62),(58,"Spread them cheeks wide",132.64,134.78),
 (59,"Coal inside",134.84,135.8),(60,"Blow your shit smoove off",135.8,137.56),
 (61,"Blow your shit smoove off",137.56,139.14),(62,"Off your shoulders",139.26,141.16),
 (63,"Smoove off your shoulders",141.7,143.98),(64,"Nigga it's over",145.34,146.54),
 (65,"Coal mines are calling",149.34,161.68),(66,"It's over",161.98,166.68),
]
LINE_MAP = {lid: (txt, s, e) for lid, txt, s, e in LINES}
SCENE_LINES = {
 1:[1,2,3],2:[4,5],3:[6,7],4:[8,9,10,11],5:[12,13,14,15],6:[16,17,18],
 7:[19],8:[20],9:[21,22],10:[23,24,25],11:[26,27,28],12:[29,30],
 13:[31,32,33],14:[34,35,36],15:[37],16:[38,39],17:[40,41,42],
 18:[43,44,45],19:[46,47,48,49],20:[50,51,52],21:[53,54,55],
 22:[56,57,58,59],23:[60,61,62,63,64],24:[65,66],
}
# lines whose spans ride as picture (no warp/slip claim), with reasons
FORCE_COVER = {
 (4,10): "run-5 take merges L9->L10 ('...shmoove off shoulders' — 'Off your' elided, 'shoulders' landed at take 5.48-5.94); L10 span rides the take's own merged tail as fill; L11 matched clean at take 6.76-8.58",
 (2,5): "run-5 take: L5 repeat performed-but-unverified (RMS voice-active 4-9s, ASR silent)",
 (5,13): "run-5 take: performed-but-unverified (ASR heard L12 only; RMS voice-active 5-9s low level)",
 (5,14): "run-5 take: performed-but-unverified (ASR heard L12 only)",
 (5,15): "run-5 take: performed-but-unverified (ASR heard L12 only)",
 (6,18): "L18 performed-but-unverified (original-build QC)",
 (9,22): "L22 repeat performed-but-unverified (original-build QC)",
 (16,39): "L39 repeat NOT sung in take (original-build QC)",
 (18,45): "L45 performed-but-unverified (original-build QC)",
}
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

# ---------------- take word loading ----------------
def _push(out, w, s, e, p):
    if p is not None and p < 0.10: return
    out.append({"w": norm(w), "s": float(s), "e": float(e), "raw": w.strip()})

def load_words_for_file(fname):
    """fname like mv32_s05_fix1_sung.mp4 / mv32_s01_fix1.mp4 / mv32_s04_t2.mp4.
    Returns normalized word list [{w,s,e,raw}] in take time."""
    stem = fname[:-4]                      # mv32_s05_fix1_sung
    parts = stem.split("_")                 # [mv32, s05, ...]
    scene = parts[1]                        # s05
    path = None
    if stem.endswith("_fix1_sung"):
        path = os.path.join(FIX, "qc", f"r5_{scene}", f"asr_r5_{scene}.json")
    elif stem.endswith("_fix1"):
        path = os.path.join(FIX, "qc", f"asr_{scene}", f"asr_fix_{scene}.json")
    else:
        path = os.path.join(P, "work/qc", scene, f"asr_{scene}.json")
    if not os.path.exists(path):
        return []
    d = json.load(open(path))
    out = []
    if isinstance(d, list):
        for seg in d:
            for w in seg.get("words", []):
                _push(out, w["w"], w["s"], w["e"], w.get("p", w.get("probability")))
    elif isinstance(d, dict) and "segments" in d:
        for seg in d["segments"]:
            for w in seg.get("words", []):
                if "w" in w: _push(out, w["w"], w["s"], w["e"], w.get("p", w.get("probability")))
                else: _push(out, w["word"], w["start"], w["end"], w.get("probability"))
    else:
        for w in d.get("words", []):
            if "w" in w: _push(out, w["w"], w["s"], w["e"], w.get("p", w.get("probability")))
            else: _push(out, w["word"], w["start"], w["end"], w.get("probability"))
    return sorted(out, key=lambda z: z["s"])

def take_dur(fname):
    f = os.path.join(P, "takes", fname)
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", f], capture_output=True,
        text=True).stdout.strip())

SONG = [{"w": norm(w["word"]), "s": w["start"], "e": w["end"], "raw": w["word"]}
        for w in json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]]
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
            units.append({"tw": (tw["s"], take_ws[i+1]["e"], tw["raw"] + take_ws[i+1]["raw"]),
                          "sw": (sw["s"], sw["e"], sw["raw"]), "word": sw["w"]}); i += 2; j += 1
        elif j + 1 < len(song_ws) and tw["w"] == sw["w"] + song_ws[j+1]["w"]:
            units.append({"tw": (tw["s"], tw["e"], tw["raw"]),
                          "sw": (sw["s"], song_ws[j+1]["e"], sw["raw"] + song_ws[j+1]["raw"]),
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

def find_line_window(ws, line_text, start_idx=0):
    want = Counter(content_of(line_text))
    if not want: return None
    first = content_of(line_text)[0]; last = content_of(line_text)[-1]
    need = sum(want.values()); thresh = max(1, round(0.75 * need))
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

def phrases_of(ws):
    if not ws: return []
    phr, cur = [], [ws[0]]
    for w in ws[1:]:
        if w["s"] - cur[-1]["e"] > 0.7: phr.append(cur); cur = []
        cur.append(w)
    phr.append(cur)
    return [{"start": c[0]["s"], "end": c[-1]["e"],
             "sig": content_of(" ".join(w["w"] for w in c))} for c in phr]

# ---------------- shot table ----------------
# kind: W (sung, ribbon), C1 (single own-take cover seg), CF (fill from
# own take), D (donor fill), B (callbacks + donor fill), X (special)
SHOTS = [
 # name, scene, out0, out1, kind, take file, extra
 ("INTRO", 0, 0.00, 7.20, "B", None, None),
 ("S01", 1, 7.20, 19.98, "C1", "mv32_s01_fix1.mp4", {"k": 1.278, "take_start": 0.0}),
 ("RAMP", 0, 19.98, 25.82, "D", None,
  ["mv32_s02_fix1_sung.mp4", "mv32_s01_t1.mp4", "mv32_s02_t1.mp4"]),
 ("S02", 2, 25.82, 31.18, "W", "mv32_s02_fix1_sung.mp4", None),
 ("S03", 3, 31.18, 35.26, "C1", "mv32_s03_fix1.mp4", {"k": 1.0, "take_start": 1.00}),
 ("S04", 4, 35.26, 43.98, "W", "mv32_s04_fix1_sung.mp4", None),
 ("S05", 5, 43.98, 51.18, "W", "mv32_s05_fix1_sung.mp4", None),
 ("S06", 6, 51.18, 56.44, "W", "mv32_s06_t1.mp4", None),
 ("S07", 7, 56.44, 57.64, "C1", "mv32_s07_fix1.mp4", {"k": 1.0, "take_start": 2.00}),
 ("S08", 8, 57.64, 59.06, "W", "mv32_s08_t1.mp4", None),
 ("S09", 9, 59.06, 64.26, "W", "mv32_s09_t1.mp4", None),
 ("S10", 10, 64.26, 68.68, "W", "mv32_s10_t1.mp4", None),
 ("S11", 11, 68.68, 76.38, "C1", "mv32_s11_fix1.mp4", {"k": 1.0, "take_start": 0.50}),
 ("S12", 12, 76.38, 79.60, "W", "mv32_s12_t1.mp4", None),
 ("S13", 13, 79.60, 84.24, "W", "mv32_s13_t1.mp4", None),
 ("S14", 14, 84.24, 88.96, "W", "mv32_s14_t1.mp4", None),
 ("S15", 15, 88.96, 90.60, "W", "mv32_s15_t1.mp4", None),
 ("S16", 16, 90.60, 95.68, "W", "mv32_s16_t1.mp4", None),
 ("S17", 17, 95.68, 101.76, "D", None,
  ["mv32_s16_t1.mp4", "mv32_s15_t1.mp4", "mv32_s05_fix1_sung.mp4",
   "mv32_s04_fix1_sung.mp4", "mv32_s13_t1.mp4", "mv32_s12_t1.mp4",
   "mv32_s10_t1.mp4"]),
 ("S18", 18, 101.76, 107.66, "W", "mv32_s18_t1.mp4", None),
 ("S19", 19, 107.66, 115.16, "W", "mv32_s19_t1.mp4", None),
 ("S20", 20, 115.16, 120.56, "CF", "mv32_s20_t1.mp4", None),
 ("S21", 21, 120.56, 126.60, "CF", "mv32_s21_t1.mp4",
  ["mv32_s20_t1.mp4"]),
 ("S22", 22, 126.60, 135.80, "C1", "mv32_s22_fix1.mp4", {"k": 1.0, "take_start": 0.40}),
 ("S23", 23, 135.80, 146.54, "B", None,
  ["mv32_s19_t1.mp4", "mv32_s21_t1.mp4", "mv32_s18_t1.mp4",
   "mv32_s16_t1.mp4", "mv32_s13_t1.mp4", "mv32_s12_t1.mp4",
   "mv32_s10_t1.mp4", "mv32_s22_fix1.mp4"]),
 ("S24", 24, 146.54, 172.40, "CF", "mv32_s24_t1.mp4",
  ["mv32_s20_t1.mp4", "mv32_s21_t1.mp4", "mv32_s22_fix1.mp4",
   "mv32_s07_fix1.mp4"]),
]
MV30 = "/home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine/takes/"
MV31 = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened/takes/"
CALLBACKS = {
 "INTRO": [{"id": "CB-1", "file": MV30 + "mv30_s22_t1.mp4", "take": "mv30_s22_t1",
            "spans": [(0.0, 3.54), (3.64, 7.30)], "words": "Coal mines are calling x2",
            "context": "veteran + hero sing the call walking to the barred gate (MV-30 S22 t1)"}],
 "S23": [{"id": "CB-6", "file": MV31 + "mv31_s15_t1.mp4", "take": "mv31_s15_t1",
          "spans": [(0.0, 2.06)], "words": "Blow your shit smoove off",
          "context": "kneeling sack-swing, head down over the sack (MV-31 S15 t1)"}],
}

# ---------------- claims ----------------
used = {}
def claim(fname, a, b): used.setdefault(fname, []).append((a, b))
def span_free(fname, a, b, pad=0.15):
    for (x, y) in used.get(fname, []):
        if a < y - pad and x + pad < b: return False
    return True
def first_free(fname, a, b, need, pad=0.15):
    cur = a
    for (x, y) in sorted(used.get(fname, [])):
        if y - pad <= cur: continue
        if cur + need <= min(b, x + pad): return cur
        cur = max(cur, y - pad)
    return cur if cur + need <= b + 0.02 else None

WORDS, DURS, PHRASES = {}, {}, {}
def ensure(fname):
    if fname not in WORDS:
        WORDS[fname] = load_words_for_file(fname)
        DURS[fname] = take_dur(fname)
        PHRASES[fname] = phrases_of(WORDS[fname])

plan, log, warnings, warp_ledger = [], [], [], []

def add(scene, take, kind, ts, k, o0, o1, **kw):
    seg = {"scene": scene, "take": take, "kind": kind,
           "take_start": round(ts, 3), "k": round(k, 4),
           "out": [round(o0, 4), round(o1, 4)]}
    seg.update(kw); plan.append(seg); return seg

def cover_candidates(fnames, allow_phrases=True):
    out = []
    for fname in fnames:
        ensure(fname)
        dur = DURS[fname]
        prev = 0.0
        for ph in sorted(PHRASES[fname], key=lambda z: z["start"]):
            if ph["start"] - prev > 0.25: out.append((fname, prev, ph["start"]))
            prev = max(prev, ph["end"])
        if dur - prev > 0.25: out.append((fname, prev, dur))
        if allow_phrases:
            for ph in PHRASES[fname]:
                out.append((fname, ph["start"], ph["end"]))
    return out

def fill(scene, fnames, o0, o1, allow_stretch=0.0):
    """Fill [o0,o1] with unclaimed spans at k=1.0; optionally stretch the
    final placed segment up to allow_stretch k to close a remainder."""
    rem = o1 - o0; placed = []
    cands = cover_candidates(fnames)
    while rem > 0.03:
        done = False
        for (fname, a, b) in cands:
            avail = b - a
            if avail < 0.2: continue
            base = min(rem, avail)
            if base < 0.2: continue
            st = None
            for frac in (1.0, 0.6, 0.35, 0.22):
                take_len = base * frac
                if take_len < 0.18: continue
                st = first_free(fname, a, b, take_len)
                if st is not None: break
            if st is None: continue
            seg = add(scene, fname, "C", st, 1.0, o1 - rem, o1 - rem + take_len)
            claim(fname, st, st + take_len)
            placed.append((seg, fname, take_len)); rem -= take_len; done = True
            break
        if not done: break
    if rem > 0.03 and placed and allow_stretch > 1.0:
        seg, fname, take_len = placed[-1]
        if abs(seg["out"][1] - (o1 - rem)) < 0.02:
            new_out = (seg["out"][1] - seg["out"][0]) + rem
            new_k = new_out / take_len
            if new_k <= allow_stretch:
                seg["out"][1] = round(seg["out"][0] + new_out, 4)
                seg["k"] = round(new_k, 4)
                seg["stretch_note"] = f"fill stretch k={new_k:.3f}"
                if new_k > 1.45:
                    warnings.append(f"S{scene} fill stretch GREY k={new_k:.2f} on {fname}")
                rem = 0
    if rem > 0.30:
        warnings.append(f"S{scene} fill {o0:.2f}-{o1:.2f} SHORT by {rem:.2f}s")
        return False
    if rem > 0.03 and placed:  # absorb <=0.3s into last segment
        seg, fname, take_len = placed[-1]
        seg["out"][1] = round(seg["out"][1] + rem, 4)
        seg["k"] = round((seg["out"][1] - seg["out"][0]) / take_len, 4)
    return True

# ---------------- PASS 1: match all W shots, claim cores ----------------
W_MATCH = {}   # shot name -> {units_by_line, take}
for (name, scene, o0, o1, kind, take, extra) in SHOTS:
    if kind != "W": continue
    ensure(take)
    ws = WORDS[take]
    ptr = 0; matched = {}
    for lid in SCENE_LINES[scene]:
        txt, ls, le = LINE_MAP[lid]
        if (scene, lid) in FORCE_COVER:
            log.append(f"{name} L{lid} <- FORCE COVER ({FORCE_COVER[(scene, lid)]})")
            continue
        win = find_line_window(ws, txt, ptr)
        if not win:
            warnings.append(f"{name} L{lid} '{txt}' UNMATCHED in {take}")
            continue
        tws = ws[win[0]:win[1]]
        units = align_units(tws, song_words_in(ls, le))
        if not units:
            warnings.append(f"{name} L{lid} '{txt}' ALIGNMENT FAILED")
            continue
        ptr = win[1]
        matched[lid] = units
        for u in units:   # per-WORD claims: the take's inter-word
            claim(take, u["tw"][0], u["tw"][1])   # pauses stay fillable
        log.append(f"{name} L{lid} <- {take} [{tws[0]['s']:.2f}-{tws[-1]['e']:.2f}] "
                   f"{len(units)} words aligned")
    W_MATCH[name] = {"matched": matched, "take": take}

# ---------------- warp measurement (renderer-identical) ----------------
import importlib.util
import numpy as np
from scipy.interpolate import PchipInterpolator
_spec = importlib.util.spec_from_file_location(
    "render_warp", "/home/hatch/workspace/research_notes/"
    "lipsync-fix-20261122/prototype_warp/render_warp.py")
_rw = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_rw)

def measure_worst(take_words, song_words, take_span, song_span):
    """Worst per-frame speed ratio of the endpoint-exact PCHIP the
    renderer will build (same build_map anchors; same inverse-frame
    math as warp_qc.py)."""
    anchors = _rw.build_map(song_words, take_words,
                            tuple(take_span), tuple(song_span))
    ax = np.array([a["take_time"] for a in anchors], float)
    ay = np.array([a["song_time"] for a in anchors], float)
    if len(ax) < 2 or ax[-1] <= ax[0]:
        return float("inf")
    M = PchipInterpolator(ax, ay)
    t0, t1 = take_span; s0, s1 = song_span
    dense_t = np.linspace(t0, t1, 2001); dense_s = M(dense_t)
    n_out = max(1, int(round((s1 - s0) * 24)))
    b = s0 + np.arange(n_out + 1) / 24.0; b[-1] = s1
    ta = np.interp(b, dense_s, dense_t)
    fs = np.diff(ta) * 24.0
    if fs.min() <= 0:
        return float("inf")
    return round(max(float(fs.max()), 1.0 / float(fs.min())), 3)

# ---------------- PASS 2: build shots in song order ----------------
def chunks_of(units_list):
    """Group aligned units (flat, song-ordered) into chunks split at
    >=0.35s song pauses or line edges."""
    chunks, cur = [], []
    prev = None
    for (lid, u) in units_list:
        if prev is not None:
            gap = u["sw"][0] - prev["sw"][1]
            if gap >= 0.35 or lid != prev_lid:
                chunks.append(cur); cur = []
        cur.append((lid, u)); prev = u; prev_lid = lid
    if cur: chunks.append(cur)
    return chunks

# PASS 2 order: sung/own-take shots first (their fills claim their own
# takes' spans), donor/callback shots second (they eat what remains).
PASS2 = sorted(SHOTS, key=lambda s: 0 if s[4] in ("W", "C1", "CF") else 1)
for (name, scene, o0, o1, kind, take, extra) in PASS2:
    if kind == "B":
        cur = o0
        for cb in CALLBACKS.get(name, []):
            for (a, b) in cb["spans"]:
                if cur >= o1 - 0.02: break
                seglen = min(b - a, o1 - cur)
                add(scene, cb["take"] + ".mp4", "B", a, 1.0, cur, cur + seglen,
                    take_span=[a, a + seglen], src=cb["file"], cb_id=cb["id"],
                    words=cb["words"], context=cb["context"],
                    note=f"CALLBACK (msg 932): {cb['id']} {cb['take']} "
                         f"[{a:.2f}-{a+seglen:.2f}] -> song [{cur:.2f}-{cur+seglen:.2f}]")
                log.append(f"{name} <- CALLBACK {cb['id']} [{a:.2f}-{a+seglen:.2f}] "
                           f"-> [{cur:.2f}-{cur+seglen:.2f}]")
                cur += seglen
        if cur < o1 - 0.02:
            fill(scene, extra or [], cur, o1)
    elif kind == "C1":
        add(scene, take, "C", extra["take_start"], extra["k"], o0, o1,
            cover_note="disclosed cover (run-1 motion take, improvised words)"
            if "_fix1." in take else "cover")
        claim(take, extra["take_start"],
              extra["take_start"] + (o1 - o0) / extra["k"])
        log.append(f"{name} <- C1 {take} take_start={extra['take_start']} k={extra['k']}")
    elif kind == "D":
        fill(scene, extra, o0, o1)
        log.append(f"{name} <- donor fill")
    elif kind == "CF":
        fnames = [take] + (extra or [])
        ok = fill(scene, fnames, o0, o1, allow_stretch=1.45)
        if not ok:
            fill(scene, fnames, o0, o1, allow_stretch=1.70)
        log.append(f"{name} <- own-take fill ({take})")
    elif kind == "W":
        m = W_MATCH[name]; matched = m["matched"]
        flat = []
        for lid in SCENE_LINES[scene]:
            if lid in matched:
                flat.extend((lid, u) for u in matched[lid])
        flat.sort(key=lambda z: z[1]["sw"][0])
        state = {"cur": o0}

        def fill_to(target):
            if target > state["cur"] + 0.02:
                fill(scene, [take], state["cur"], target)
            state["cur"] = max(state["cur"], target)

        def process_span(units, depth=0, out_end=None, take_ref_end=None):
            """Ribbon ladder (msg 968): slip -> measured re-chunk at
            word edges -> capped warp LAST. Sub-spans (depth 1) tile
            contiguously: each word's out span runs to the next
            word's song start, so its trailing pause rides inside
            its own map/segment."""
            t_first, t_last = units[0]["tw"], units[-1]["tw"]
            s_first, s_last = units[0]["sw"], units[-1]["sw"]
            offset = s_first[0] - t_first[0]
            drifts = [round((u["tw"][0] + offset - u["sw"][0]) * 1000)
                      for u in units]
            core_s0 = s_first[0]
            core_s1 = out_end if out_end is not None else s_last[1]
            ref_end = take_ref_end if take_ref_end is not None else t_last[1]
            end_drift = round((ref_end + offset - core_s1) * 1000)
            slip_ok = (all(-45 <= d <= 125 for d in drifts)
                       and end_drift <= 125)
            cur = state["cur"]
            h = min(0.12, max(0.0, core_s0 - cur)) if slip_ok else 0.0
            ts = max(0.0, t_first[0] - h)
            o_start = core_s0 - (t_first[0] - ts)
            fill_to(o_start if slip_ok else core_s0)
            if slip_ok:
                add(scene, take, "C", ts, 1.0, o_start, core_s1,
                    method="chunk-slip", chunk_words=len(units),
                    drift_ms=drifts, end_drift_ms=end_drift,
                    note=f"SLIP offset {offset:+.3f}s, drifts ms {drifts}, "
                         f"end drift {end_drift}ms")
                warp_ledger.append({"shot": name, "method": "chunk-slip",
                                    "words": len(units), "drift_ms": drifts,
                                    "end_drift_ms": end_drift,
                                    "max_abs_drift_ms":
                                        max(abs(d) for d in drifts)})
                log.append(f"{name} chunk [{core_s0:.2f}-{core_s1:.2f}] SLIP "
                           f"offset {offset:+.3f} drifts {drifts} "
                           f"end {end_drift}")
                state["cur"] = core_s1
                return
            tws_ = [{"word": u["tw"][2], "start": u["tw"][0],
                     "end": u["tw"][1]} for u in units]
            sws_ = [{"word": u["sw"][2], "start": u["sw"][0],
                     "end": u["sw"][1]} for u in units]
            tspan = [t_first[0], ref_end]; sspan = [core_s0, core_s1]
            worst = measure_worst(tws_, sws_, tspan, sspan)
            if depth == 0 and len(units) >= 2 and worst > 4.0:
                # group units at word edges so every sub-span is
                # >=0.125s (3 frames); a too-short final group merges
                # back into its predecessor.
                groups = []
                j = 0
                while j < len(units):
                    m = j
                    while (m + 1 < len(units)
                           and units[m + 1]["sw"][0] - units[j]["sw"][0]
                           < 0.125):
                        m += 1
                    groups.append((j, m)); j = m + 1
                if len(groups) >= 2:
                    j0, m0 = groups[-1]
                    end_last = (units[m0 + 1]["sw"][0] if m0 + 1 < len(units)
                                else s_last[1])
                    if end_last - units[j0]["sw"][0] < 0.125:
                        groups[-2] = (groups[-2][0], m0); groups.pop()
                def group_ends(g):
                    j0, m0 = g
                    nsw = (units[m0 + 1]["sw"][0] if m0 + 1 < len(units)
                           else s_last[1])
                    ntw = (units[m0 + 1]["tw"][0] if m0 + 1 < len(units)
                           else t_last[1])
                    return nsw, ntw
                sub_worsts = []
                for g in groups:
                    j0, m0 = g
                    gu = units[j0:m0 + 1]
                    nsw, ntw = group_ends(g)
                    g_off = gu[0]["sw"][0] - gu[0]["tw"][0]
                    g_drifts = [round((u["tw"][0] + g_off - u["sw"][0])
                                      * 1000) for u in gu]
                    g_end = round((ntw + g_off - nsw) * 1000)
                    if (all(-45 <= d <= 125 for d in g_drifts)
                            and g_end <= 125):
                        sub_worsts.append(1.0)   # group slips clean
                    else:
                        sub_worsts.append(measure_worst(
                            [{"word": u["tw"][2], "start": u["tw"][0],
                              "end": u["tw"][1]} for u in gu],
                            [{"word": u["sw"][2], "start": u["sw"][0],
                              "end": u["sw"][1]} for u in gu],
                            [gu[0]["tw"][0], ntw], [gu[0]["sw"][0], nsw]))
                if max(sub_worsts) < worst:
                    log.append(f"{name} chunk [{core_s0:.2f}-{core_s1:.2f}] "
                               f"RE-CHUNK at word edges: worst {worst} -> "
                               f"{max(sub_worsts)}")
                    for g in groups:
                        j0, m0 = g
                        nsw, ntw = group_ends(g)
                        process_span(units[j0:m0 + 1], depth=1,
                                     out_end=nsw, take_ref_end=ntw)
                    return
            add(scene, take, "W", t_first[0],
                (core_s1 - core_s0) / (ref_end - t_first[0]),
                core_s0, core_s1, take_span=tspan, song_span=sspan,
                take_words=tws_, song_words=sws_,
                method="capped-warp", chunk_words=len(units),
                drift_ms_slip=drifts, measured_worst_ratio=worst,
                note=f"slip failed (drifts {drifts}, end {end_drift}); "
                     f"PCHIP warp, measured worst frame ratio {worst}")
            warp_ledger.append({"shot": name, "method": "capped-warp",
                                "words": len(units), "drift_ms_slip": drifts,
                                "measured_worst_ratio": worst})
            log.append(f"{name} chunk [{core_s0:.2f}-{core_s1:.2f}] WARP "
                       f"(slip drifts {drifts}, measured worst {worst})")
            state["cur"] = core_s1

        for chunk in chunks_of(flat):
            process_span([u for _, u in chunk])
        cur = state["cur"]
        if cur < o1 - 0.02:
            fill(scene, [take], cur, o1)
    plan.sort(key=lambda z: z["out"][0])

# ---------------- holes / overlaps / frame partition ----------------
# micro-gap absorption FIRST (<=0.3s: C/B recompute k; W out-end
# extension clone-pads <=7 frames at build), then the hole check.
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
for idx in range(1, len(plan)):
    prev, cur = plan[idx - 1], plan[idx]
    gap = cur["out"][0] - prev["out"][1]
    if gap > 0.05:
        warnings.append(f"HOLE {prev['out'][1]:.2f}-{cur['out'][0]:.2f} "
                        f"(after {prev['take']} S{prev['scene']})")
    if gap < -0.05:
        warnings.append(f"OVERLAP {cur['out'][0]:.2f} < {prev['out'][1]:.2f} "
                        f"({prev['take']} x {cur['take']})")
# frames: per-shot boundaries from the SHOT table; within a shot,
# boundaries at segment out-ends, last forced to the shot end frame.
shot_bounds = {}
bounds_pts = [round(o0 * FPS) for (_, _, o0, _, _, _, _) in SHOTS] + [TARGET]
for i, (name, scene, o0, o1, kind, take, extra) in enumerate(SHOTS):
    shot_bounds[name] = (bounds_pts[i], bounds_pts[i + 1])
seg_shot = {}
for seg in plan:
    for (name, scene, o0, o1, kind, take, extra) in SHOTS:
        if seg["out"][0] < o1:   # first shot whose end is past the
            seg_shot[id(seg)] = name   # segment start owns it — no
            break                      # overwriting, no pre-claims
final = []
for (name, scene, o0, o1, kind, take, extra) in SHOTS:
    f0, f1 = shot_bounds[name]
    items = sorted([s for s in plan if seg_shot.get(id(s)) == name],
                   key=lambda z: z["out"][0])
    if not items:
        warnings.append(f"shot {name} has NO segments")
        continue
    bnds = [f0] + [round(it["out"][1] * FPS) for it in items]
    bnds[-1] = f1
    rows = []
    for i, it in enumerate(items):
        it["frames"] = [bnds[i], bnds[i + 1]]; it["shot"] = name
        rows.append(it)
    if rows: rows[-1]["frames"][1] = f1
    final.extend(rows)
assert len(final) == len(plan), "grouping lost or duplicated segments"
for r in final:
    n = r["frames"][1] - r["frames"][0]
    if n < 3:
        for rr in final:
            if rr.get("shot") == r.get("shot"):
                print("GROUPROW:", rr["kind"], rr["take"], rr["out"],
                      rr["frames"], rr.get("method"), rr.get("note"))
        assert n >= 3, f"segment under 3 frames: {r}"
    assert abs(n - (r["out"][1] - r["out"][0]) * FPS) <= 9, \
        f"frames/out mismatch: {r['take']} out {r['out']} frames {r['frames']}"
    if r["kind"] == "W":
        nw = round((r["song_span"][1] - r["song_span"][0]) * FPS)
        assert abs(nw - n) <= 8, f"warp frames mismatch: {r['take']} {nw} vs {n}"
total = sum(r["frames"][1] - r["frames"][0] for r in final)
print(f"segments: {len(final)}  total frames: {total} (target {TARGET})")
for ml in log: print("MATCH:", ml)
for w in warnings: print("WARN:", w)
assert total == TARGET, f"total {total} != target {TARGET}"
assert not any("HOLE" in w or "SHORT" in w or "OVERLAP" in w for w in warnings), \
    "plan has holes/shorts/overlaps — fix before building"

# ---------------- pacing gate (edit units = shots) ----------------
durs = sorted(round((shot_bounds[n][1] - shot_bounds[n][0]) / FPS, 3)
              for n, *_ in SHOTS)
names = [n for n, *_ in SHOTS]
shot_durs = {n: (shot_bounds[n][1] - shot_bounds[n][0]) / FPS for n in names}
med = (durs[len(durs) // 2] if len(durs) % 2 else
       (durs[len(durs) // 2 - 1] + durs[len(durs) // 2]) / 2)
mean = sum(durs) / len(durs)
sub1 = [n for n in names if shot_durs[n] < 1.0]
sub05 = [n for n in names if shot_durs[n] < 0.5]
worst30 = 0
starts = [(n, shot_bounds[n][0] / FPS) for n in names]
for n, st in starts:
    cnt = sum(1 for _, st2 in starts if st <= st2 < st + 30)
    worst30 = max(worst30, cnt)
pacing = {"shots": len(names), "median_s": round(med, 3), "mean_s": round(mean, 3),
          "sub_1s": sub1, "sub_0.5s": sub05, "worst_30s_window_shots": worst30,
          "shot_durations_s": {n: round(shot_durs[n], 3) for n in names}}
print("PACING:", json.dumps(pacing))
assert med >= 2.5 and mean >= 2.5, "PACING FAIL: median/mean"
assert len(sub1) <= 8 and sum(shot_durs[n] for n in sub1) <= 0.05 * TRACK_DUR, \
    "PACING FAIL: sub-1s"
assert not sub05, "PACING FAIL: sub-0.5s present"
assert worst30 <= 15, "PACING FAIL: 30s window"

json.dump({"segments": final, "pacing": pacing, "warp_ledger": warp_ledger,
           "warnings": warnings, "match_log": log},
          open(os.path.join(FIX, "plan_fix1.json"), "w"), indent=1)
print("plan_fix1.json written")
