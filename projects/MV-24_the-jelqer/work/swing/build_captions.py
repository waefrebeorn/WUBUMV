#!/usr/bin/env python3
"""MV-24 karaoke captions: word-timed ASS (MV-2 v7 house style) + line SRT.
TIMING authority = SONG_WORDS.json (ASR slots). DISPLAY text = lyrics.txt
SHEET words (asterisk censorship intact — never the uncensored words ASR
hears). Sheet words are mapped onto their line's ASR slot boundaries by
proportional index interpolation (handles count mismatches, e.g. L10 sheet
7 words vs ASR 8 slots). The two spoken "Thank you" stage-patter bits are
captioned as performed (audible in the track). Max 6 words per caption line."""
import json, os

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.makedirs(os.path.join(P, "work/swing"), exist_ok=True)

W = [(w["word"].strip(), float(w["start"]), float(w["end"]))
     for w in json.load(open(os.path.join(P, "SONG_WORDS.json"))) if w["word"].strip()]

LINES = [  # (asr_span_start, asr_span_end, sheet text)
 (63.52, 66.42, "I said the Jelqer is a wanted man,"),
 (66.42, 69.52, "And makes his way all across the land"),
 (69.52, 72.72, "I see him twistin' a d*ck in his hands,"),
 (72.72, 74.38, "So I tell you all the story"),
 (74.38, 76.52, "'bout the Jelqer and the Qu**f in the night"),
 (82.54, 85.36, "He looks for victims at the leave of the light"),
 (85.36, 88.72, "He likes it better when they put up a fight"),
 (88.72, 91.70, "The young and pretty are set in his sights"),
 (91.70, 96.04, "And they are not comin' home"),
 (113.46, 118.34, "Can you see the Jelqer creeping over?"),
 (119.86, 124.64, "He's bout to bust, he's going supernova"),
 (126.66, 129.72, "Rubbing it out, every day"),
 (129.72, 132.68, "Why the f*ck haven't we locked him away?"),
 (139.14, 142.38, "I said the Jelqer is a wanted man,"),
 (142.38, 145.40, "And makes his way all across the land"),
 (145.40, 148.48, "I see him twistin' a d*ck in his hands"),
 (148.48, 151.82, "So I tell ya, I tell ya, I tell ya, I tell ya"),
 (151.82, 154.14, "A story 'bout the Jelqer"),
 (154.98, 158.90, "Tell you what he's done"),
]

def line_word_times(s0, s1, n_sheet):
    """ASR slots inside [s0-0.3, s1+0.3]; return n_sheet (start,end) pairs by
    proportional interpolation over the ASR boundary list."""
    slots = [(s, e) for (_, s, e) in W if s >= s0 - 0.3 and s <= s1 + 0.3]
    if not slots:
        return [(s0 + (s1 - s0) * i / n_sheet, s0 + (s1 - s0) * (i + 1) / n_sheet)
                for i in range(n_sheet)]
    bounds = [slots[0][0]] + [e for (_, e) in slots]
    total = len(bounds) - 1
    def at(x):
        i = min(int(x), total - 1)
        frac = x - i
        return bounds[i] + frac * (bounds[i + 1] - bounds[i])
    return [(at(j * total / n_sheet), at((j + 1) * total / n_sheet)) for j in range(n_sheet)]

# Build display word stream: (text, start, end, line_id)
stream = []
for li, (s0, s1, text) in enumerate(LINES):
    sheet_words = text.split()
    times = line_word_times(s0, s1, len(sheet_words))
    for wtext, (ws, we) in zip(sheet_words, times):
        stream.append((wtext, ws, we, li))
# Patter "Thank you" bits (ASR words outside every line span)
for (wtext, ws, we) in W:
    if not any(s0 - 0.3 <= ws <= s1 + 0.3 for (s0, s1, _) in LINES):
        stream.append((wtext.rstrip("."), ws, we, 1000 + int(ws)))
stream.sort(key=lambda x: x[1])

# Group into caption lines: same source line, gap > 0.55s, or 6 words max
lines = []
cur = []
for item in stream:
    if cur and (item[3] != cur[-1][3] or item[1] - cur[-1][2] > 0.55 or len(cur) >= 6):
        lines.append(cur); cur = []
    cur.append(item)
if cur: lines.append(cur)
print(f"{len(stream)} display words -> {len(lines)} caption lines")

def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def fmt_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

events, srt = [], []
for li, line in enumerate(lines):
    text = " ".join(w[0] for w in line)
    nxt_start = lines[li + 1][0][1] if li + 1 < len(lines) else line[-1][2] + 1.0
    srt.append((line[0][1], min(line[-1][2] + 0.30, nxt_start), text))
    for j, (wtext, ws, we, _) in enumerate(line):
        if j + 1 < len(line):
            wend = line[j + 1][1]
        else:
            gap = nxt_start - we
            wend = nxt_start if gap <= 2.5 else we + 1.2
            wend = max(wend, we + 0.25)
        disp = " ".join(
            ("{\\1c&H0000FFFF&}" + w + "{\\1c&H00FFFFFF&}") if k == j else w
            for k, (w, _, _, _) in enumerate(line))
        events.append((ws, wend, disp))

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
out = os.path.join(P, "work/swing/captions_karaoke.ass")
with open(out, "w") as f:
    f.write(hdr)
    for s, e, t in events:
        f.write(f"Dialogue: 0,{fmt(s)},{fmt(e)},V6Line,,0,0,0,,{t}\n")
print(f"ASS: {len(events)} word events -> {out}")

srt_out = os.path.join(P, "work/swing/lyrics.srt")
with open(srt_out, "w") as f:
    for i, (s, e, t) in enumerate(srt, 1):
        f.write(f"{i}\n{fmt_srt(s)} --> {fmt_srt(e)}\n{t}\n\n")
print(f"SRT: {len(srt)} cues -> {srt_out}")
