#!/usr/bin/env python3
"""MV-31 karaoke captions. Adapted from MV-29's build_captions.py
(DP segmentation, start-based slotting). Text authority = the 67
sheet lines (LYRIC_TIMELINE.md); timing authority = SONG_WORDS.json
(297 words). Header copied VERBATIM from MV-28's shipped
captions_karaoke.ass (never MV-28's build_captions.py source).
Differences from MV-29:
 - norm keeps digits (sheet has "GTA 6" in 8 lines);
 - MISHEAR map extended for MV-31's ASR garbles (cold/crow->coal,
   smooth/move->smoove, nigger/nick->nigga, led/let->left, fry->fries,
   getting->get, whole->hole, he->she, names->mines);
 - context rule: atom "on" matches target "off" only when the previous
   target is "smoove" (the song ASR hears L49/L55's closing "Smoove
   off" as "Move on"; a global on->off would break L16 "Helmet on");
 - target-skip rule (max 2 per line): when the DP's walk fails at a
   target, the target may take a zero-duration span at the next atom's
   start (or the line end) instead of failing the whole line. This
   covers ASR-elided words (L30/L48/L65's "it's", L34's "off",
   L6's "itself", L17's "in") while keeping the real timings of the
   words the ASR did hear. The walk is always tried first, so a skip
   never overrides a real match.
Expected syllable-split fallbacks (disclosed): L21/L38 (calls NOT
performed — ear hand-check, zero song-ASR words), L19 (ASR truncates
to a single "Fry" — 3 skips needed, cap is 2). L50 segments via the
context rule + 1 skip (the "on" tail atom carries "off"; "Smoove"
is a 0.12s flash at the tail onset)."""
import json, os, re, sys
from functools import lru_cache

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(P, "work/swing")
SONG = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
LINES = [
 ("Coal mines are calling", 4.3, 6.9),
 ("She left me over GTA 6", 10.3, 14.8),
 ("Nigga it's over", 17.9, 20.4),
 ("Get your bootyhole in the coal", 20.4, 23.8),
 ("Get your bootyhole in the coal", 23.8, 27.1),
 ("This coal ain't gonna mine itself", 27.1, 30.9),
 ("Get your bootyhole in the coal", 31.8, 34.1),
 ("Blow your shit smoove off", 34.1, 36.9),
 ("Blow your shit smoove off", 36.9, 39.9),
 ("Off your shoulders", 39.9, 41.4),
 ("Blow your shit smoove off", 41.4, 43.4),
 ("She left me over GTA 6", 45.4, 48.9),
 ("She left me over GTA 6", 48.9, 52.0),
 ("Nigga it's over", 52.0, 53.7),
 ("Unacceptable", 56.6, 57.0),
 ("Helmet on", 57.0, 57.7),
 ("Get in that hole", 57.7, 58.5),
 ("Fries in the bag", 58.5, 59.7),
 ("Fries in the bag", 59.7, 60.0),
 ("She left me over GTA 6", 60.0, 63.3),
 ("Coal mines are calling", 63.3, 65.3),
 ("Get your bootyhole in the coal", 65.3, 68.8),
 ("Get your bootyhole in the coal", 68.8, 72.3),
 ("This coal ain't gonna mine itself", 72.3, 75.8),
 ("Get your bootyhole in the coal", 75.8, 78.8),
 ("Blow your shit smoove off", 78.8, 81.6),
 ("Blow your shit smoove off", 81.6, 84.9),
 ("Off your shoulders", 84.9, 86.2),
 ("Blow your shit smoove off", 86.2, 88.0),
 ("Nigga it's over", 90.0, 91.8),
 ("She left me over GTA 6", 91.8, 94.2),
 ("It'll never end", 94.2, 95.7),
 ("It'll never end", 95.7, 97.2),
 ("Blow your shit smoove off", 97.2, 98.8),
 ("Off your shoulders", 98.8, 100.7),
 ("Unacceptable", 100.7, 102.0),
 ("Get your bootyhole in the coal", 102.0, 104.0),
 ("Coal mines are calling", 104.0, 107.1),
 ("Get your bootyhole in the coal", 107.1, 110.7),
 ("Get your bootyhole in the coal", 110.7, 113.7),
 ("This coal ain't gonna mine itself", 113.7, 117.5),
 ("Get your bootyhole in the coal", 117.5, 119.7),
 ("Blow your shit smoove off", 120.0, 123.3),
 ("Blow your shit smoove off", 123.3, 126.5),
 ("Off your shoulders", 126.5, 127.9),
 ("Blow your shit smoove off", 127.9, 129.8),
 ("She left me over GTA 6", 129.8, 134.6),
 ("Nigga it's over", 134.6, 137.0),
 ("Blow your shit smoove off", 137.0, 140.1),
 ("Smoove off", 139.0, 140.1),
 ("Off your shoulders", 140.1, 142.7),
 ("It's over", 142.7, 143.5),
 ("Blow your shit smoove off", 143.5, 145.3),
 ("It'll never end", 145.3, 147.2),
 ("Smoove off", 147.2, 148.5),
 ("Get your bootyhole in the coal", 150.0, 152.7),
 ("Get your bootyhole in the coal", 152.7, 155.9),
 ("This coal ain't gonna mine itself", 155.9, 159.7),
 ("Get your bootyhole in the coal", 159.7, 162.2),
 ("Blow your shit smoove off", 162.2, 166.2),
 ("Blow your shit smoove off", 166.2, 168.9),
 ("Off your shoulders", 168.9, 170.3),
 ("Blow your shit smoove off", 170.3, 172.2),
 ("She left me over GTA 6", 172.2, 177.2),
 ("Nigga it's over", 177.2, 178.7),
 ("Coal mines are calling", 180.0, 184.0),
 ("It's over", 184.0, 186.7),
]
def words(text): return [w for w in re.split(r"[\s,]+", text) if w]
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
MISHEAR = {"cold": "coal", "crow": "coal", "smooth": "smoove",
           "move": "smoove", "nigger": "nigga", "nick": "nigga",
           "led": "left", "let": "left", "fry": "fries",
           "getting": "get", "whole": "hole", "he": "she",
           "names": "mines", "gone": "gonna", "is": "its"}
def atom_norm(w): return MISHEAR.get(norm(w), norm(w))
def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    if not w: return 1
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and n > 1 and not w.endswith(("le", "ee", "ye")): n -= 1
    return max(1, n)

def try_segment(atoms, targets, allow_leftover, le):
    A = [(atom_norm(w["word"]), w["start"], w["end"]) for w in atoms]
    T = list(targets)
    def matches(acc, t, prev_t):
        if acc == t or acc + "s" == t or acc == t + "s":
            return True
        # song ASR hears "Smoove off" as "Move on": atom "on" matches
        # target "off" only right after "smoove" (never globally —
        # L16 "Helmet on" must keep its "on").
        if acc == "on" and t == "off" and prev_t == "smoove":
            return True
        return False
    def cont(acc, t):
        return t.startswith(acc) or acc.startswith(t)
    sys.setrecursionlimit(10000)
    @lru_cache(maxsize=None)
    def go(i, j, skips):
        if j == len(T):
            if allow_leftover: return ()
            if all(A[k][2] - A[k][1] < 0.05 for k in range(i, len(A))):
                return ()
            return None
        t = T[j]
        prev_t = T[j - 1] if j > 0 else None
        def walk(k, acc, st):
            if k >= len(A): return None
            dur = A[k][2] - A[k][1]
            if acc == "" and dur < 0.05:
                r = walk(k + 1, acc, st)
                if r is not None: return r
            nacc = acc + A[k][0]
            nst = A[k][1] if st is None else st
            if matches(nacc, t, prev_t):
                rest = go(k + 1, j + 1, skips)
                if rest is not None: return ((nst, A[k][2]),) + rest
            if cont(nacc, t):
                return walk(k + 1, nacc, nst)
            return None
        r = walk(i, "", None)
        if r is not None: return r
        # target-skip (max 2/line): an ASR-elided word takes a
        # zero-duration span at the next atom's start (or the line
        # end). Tried only after the walk fails, so it never
        # overrides a real match.
        if skips < 2:
            t_cur = A[i][1] if i < len(A) else le
            rest = go(i, j + 1, skips + 1)
            if rest is not None:
                return ((t_cur, t_cur),) + rest
        return None
    r = go(0, 0, 0)
    return list(r) if r is not None else None

def ts_ass(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def ts_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

events, srt, fallback = [], [], []
for li, (text, ls, le) in enumerate(LINES):
    ws = words(text)
    targets = [norm(w) for w in ws]
    atoms = [w for w in SONG if ls - 0.05 <= w["start"] < le - 0.05]
    spans = (try_segment(atoms, targets, False, le)
             or try_segment(atoms, targets, True, le))
    if spans is None and len(atoms) > len(targets):
        # drop up to 2 leading atoms (line-boundary bleed from the
        # previous line, e.g. L35's leading "blow")
        for drop in (1, 2):
            spans = (try_segment(atoms[drop:], targets, False, le)
                     or try_segment(atoms[drop:], targets, True, le))
            if spans is not None:
                break
    if spans is None:
        fallback.append((li + 1, text, len(atoms), len(ws)))
        tot = sum(syllables(w) for w in ws); dur = le - ls; t = ls; spans = []
        for w in ws:
            d = dur * syllables(w) / tot; spans.append((t, t + d)); t += d
    for wi, w in enumerate(ws):
        a, b = spans[wi]
        b = min(b, le + 0.30)
        disp = " ".join(
            ("{\\1c&H0000FFFF&}" + x + "{\\1c&H00FFFFFF&}") if j == wi else x
            for j, x in enumerate(ws))
        events.append((a, max(b, a + 0.12), disp))
    nxt = LINES[li + 1][1] if li + 1 < len(LINES) else le + 1.0
    srt.append((ls, min(spans[-1][1] + 0.30, nxt), text))

# Header copied VERBATIM from MV-28's shipped captions_karaoke.ass.
hdr = """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: V6Line,DejaVu Sans,30,&H00FFFFFF,&H00FFFFFF,&H80000000,&H80000000,-1,0,0,0,100,100,0,0,3,2,0,2,60,60,36,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open(os.path.join(SW, "captions_karaoke.ass"), "w") as f:
    f.write(hdr)
    for a, b, disp in events:
        f.write(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b)},V6Line,,0,0,0,,{disp}\n")
with open(os.path.join(SW, "lyrics.srt"), "w") as f:
    for i, (a, b, text) in enumerate(srt, 1):
        f.write(f"{i}\n{ts_srt(a)} --> {ts_srt(b)}\n{text}\n\n")
print(f"lines: {len(LINES)}  word events: {len(events)}  srt cues: {len(srt)}")
for fb in fallback: print("FALLBACK (syllable split):", fb)
