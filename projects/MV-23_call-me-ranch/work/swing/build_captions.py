#!/usr/bin/env python3
"""Build word-timed karaoke ASS (MV-2 v7 house style) + line-level SRT for MV-23.
Display text = sheet lines (LYRIC_TIMELINE.md). Timing = SONG_WORDS.json ASR words
aligned by order within each line's span. Unmatched lines interpolate evenly
across the gap between neighbouring lines."""
import json, os, re, sys

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.makedirs(os.path.join(P, "work/swing"), exist_ok=True)

# --- parse timeline ---
lines = []  # (num, start, end, text)
for row in open(os.path.join(P, "LYRIC_TIMELINE.md")):
    m = re.match(r"\| (L\d+) \| [^|]+ \| ([\d.]+|—) \| ([\d.]+|—) \| [^|]+ \| (.*) \|", row)
    if m:
        num, s, e, text = m.group(1), m.group(2), m.group(3), m.group(4).strip()
        lines.append([num, None if s == "—" else float(s), None if e == "—" else float(e), text])
# fill unmatched spans from neighbours
for i, L in enumerate(lines):
    if L[1] is None:
        prev_end = lines[i-1][2] if i > 0 else 0.0
        next_start = next((x[1] for x in lines[i+1:] if x[1] is not None), prev_end + 2.0)
        L[1], L[2] = prev_end, next_start
print(f"{len(lines)} sheet lines")

words = json.load(open(os.path.join(P, "SONG_WORDS.json")))
W = [(w["word"].strip(), float(w["start"]), float(w["end"])) for w in words]

def fmt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def fmt_srt(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

events = []   # (start, end, text)
srt = []      # (start, end, text)
for li, (num, ls, le, text) in enumerate(lines):
    sheet_words = text.split()
    nxt_start = lines[li+1][1] if li + 1 < len(lines) else le + 1.0
    # ASR words inside the line span (small slack)
    asr = [w for w in W if ls - 0.25 <= w[1] < le + 0.25]
    timings = []
    if len(asr) == len(sheet_words) and asr:
        timings = [(a[1], a[2]) for a in asr]
    elif asr and abs(len(asr) - len(sheet_words)) <= 2:
        # order-align: scale ASR positions onto sheet word count
        for j in range(len(sheet_words)):
            k = round(j * (len(asr) - 1) / max(1, len(sheet_words) - 1)) if len(sheet_words) > 1 else 0
            timings.append((asr[k][1], asr[k][2]))
    else:
        step = (le - ls) / len(sheet_words)
        timings = [(ls + j * step, ls + (j + 1) * step) for j in range(len(sheet_words))]
    srt.append((ls, le, text))
    for j, wtext in enumerate(sheet_words):
        ws = timings[j][0]
        we = timings[j + 1][0] if j + 1 < len(sheet_words) else None
        if we is None:
            # last word of line: hold to next line start, capped +1.2s if gap > 2.5s
            gap = nxt_start - timings[j][1]
            we = nxt_start if gap <= 2.5 else timings[j][1] + 1.2
            we = max(we, timings[j][1] + 0.25)
        disp = " ".join(
            ("{\\1c&H0000FFFF&}" + w + "{\\1c&H00FFFFFF&}") if k == j else w
            for k, w in enumerate(sheet_words))
        events.append((ws, we, disp))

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
