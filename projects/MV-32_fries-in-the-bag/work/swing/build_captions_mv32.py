#!/usr/bin/env python3
"""MV-32 karaoke captions. Adapted from MV-31's build_captions_mv31.py
(DP segmentation, start-based slotting). Text authority = the 66
sheet lines (LYRIC_TIMELINE.md); timing authority = SONG_WORDS.json
(MMS-FA word timings on the vocal stem, 245 words).
Header copied VERBATIM from MV-28's shipped captions_karaoke.ass
(never MV-28's build_captions.py source).
OUTRO HAND-CHECK (owed by the brief): L65 "Coal mines are calling"
spans 149.34-161.68 as ONE sustained call — chunked ASR hears an
"It's over" at ~157.6s inside that span; word placement inside the
sustain is genuinely ambiguous (LYRIC_TIMELINE cross-check note).
The FA word times are used as measured; the ambiguity is disclosed
in COMPLETION.json, not silently resolved. L66 "It's over"
161.98-166.68 is captioned on its own FA span.
Expected syllable-split fallbacks: any line whose FA atoms cannot
DP-match (repeat-dense chorus merges) — printed at the end."""
import json, os, re, sys
from functools import lru_cache

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SW = os.path.join(P, "work/swing")
SONG = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
LINES = [
 ("Coal mines are calling", 7.2, 9.46),
 ("Spread them cheeks wide", 12.34, 18.7),
 ("Coal inside", 18.84, 19.98),
 ("Get your bootyhole in the coal", 25.82, 27.76),
 ("Get your bootyhole in the coal", 29.06, 31.18),
 ("Spread them cheeks wide", 32.0, 34.24),
 ("Coal inside", 34.24, 35.26),
 ("Blow your shit smoove off", 35.26, 37.02),
 ("Blow your shit smoove off", 37.06, 38.62),
 ("Off your shoulders", 39.18, 41.24),
 ("Smoove off your shoulders", 41.3, 43.98),
 ("Spread them cheeks wide", 44.78, 46.72),
 ("Coal inside", 46.98, 47.92),
 ("Spread them cheeks wide", 47.94, 49.56),
 ("Coal inside", 50.12, 51.12),
 ("Put the fries in the bag", 51.18, 52.92),
 ("They hired the kid", 52.96, 54.42),
 ("Lied to your face", 54.7, 55.84),
 ("Nigga it's over", 56.44, 57.58),
 ("Coal mines are calling", 57.64, 59.02),
 ("Get your bootyhole in the coal", 59.06, 62.34),
 ("Get your bootyhole in the coal", 62.38, 64.18),
 ("Spread them cheeks wide", 64.26, 65.98),
 ("Coal inside", 65.98, 66.92),
 ("Blow your shit smoove off", 66.94, 68.68),
 ("Blow your shit smoove off", 68.68, 70.22),
 ("Off your shoulders", 70.56, 72.06),
 ("Smoove off your shoulders", 72.88, 76.26),
 ("Money job ain't real", 76.38, 78.0),
 ("Clock in for nothing", 78.06, 79.54),
 ("Spread them cheeks wide", 79.6, 81.56),
 ("Coal inside", 81.56, 82.54),
 ("Unacceptable", 82.64, 84.08),
 ("It'll never end", 84.24, 85.74),
 ("Fries in the bag", 85.84, 87.16),
 ("Blow your shit smoove off", 87.4, 88.96),
 ("Coal mines are calling", 89.0, 90.24),
 ("Get your bootyhole in the coal", 90.6, 94.06),
 ("Get your bootyhole in the coal", 94.06, 95.58),
 ("Spread them cheeks wide", 95.68, 96.58),
 ("Coal inside", 96.58, 98.26),
 ("Blow your shit smoove off", 98.26, 101.76),
 ("Blow your shit smoove off", 101.76, 102.5),
 ("Off your shoulders", 102.5, 103.3),
 ("Smoove off your shoulders", 103.32, 107.32),
 ("Spread them cheeks", 107.66, 108.66),
 ("Wide", 108.94, 110.82),
 ("Coal inside", 111.16, 112.84),
 ("Spread them cheeks", 113.94, 115.0),
 ("Wide", 115.16, 117.28),
 ("Coal inside", 117.42, 119.16),
 ("Nigga it's over", 119.16, 120.36),
 ("Smoove off", 120.56, 123.72),
 ("Off your shoulders", 123.74, 125.84),
 ("It's over", 125.88, 126.54),
 ("Get your bootyhole in the coal", 126.6, 128.44),
 ("Get your bootyhole in the coal", 129.72, 131.62),
 ("Spread them cheeks wide", 132.64, 134.78),
 ("Coal inside", 134.84, 135.8),
 ("Blow your shit smoove off", 135.8, 137.56),
 ("Blow your shit smoove off", 137.56, 139.14),
 ("Off your shoulders", 139.26, 141.16),
 ("Smoove off your shoulders", 141.7, 143.98),
 ("Nigga it's over", 145.34, 146.54),
 ("Coal mines are calling", 149.34, 161.68),
 ("It's over", 161.98, 166.68),
]
def words(text): return [w for w in re.split(r"[\s,]+", text) if w]
def norm(w): return re.sub(r"[^a-z0-9]", "", w.lower())
MISHEAR = {"cold": "coal", "crow": "coal", "smooth": "smoove",
           "move": "smoove", "nigger": "nigga", "nick": "nigga",
           "led": "left", "let": "left", "fry": "fries",
           "getting": "get", "whole": "hole", "he": "she",
           "names": "mines", "gone": "gonna", "is": "its",
           "dim": "them"}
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
os.makedirs(SW, exist_ok=True)
with open(os.path.join(SW, "captions_karaoke.ass"), "w") as f:
    f.write(hdr)
    for a, b, disp in events:
        f.write(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b)},V6Line,,0,0,0,,{disp}\n")
with open(os.path.join(SW, "lyrics.srt"), "w") as f:
    for i, (a, b, text) in enumerate(srt, 1):
        f.write(f"{i}\n{ts_srt(a)} --> {ts_srt(b)}\n{text}\n\n")
print(f"lines: {len(LINES)}  word events: {len(events)}  srt cues: {len(srt)}")
for fb in fallback: print("FALLBACK (syllable split):", fb)
# Outro hand-check printout (L65/L66 word placement)
for li in (64, 65):
    text, ls, le = LINES[li]
    ev = [(a, b) for (a, b, d) in events if ls - 0.01 <= a < le]
    print(f"OUTRO L{li+1} '{text}' span {ls}-{le}: {len(ev)} word events at",
          [f"{a:.2f}" for a, b in ev])
