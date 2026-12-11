#!/usr/bin/env python3
"""MV-30 karaoke captions — house style, copied from MV-28's SHIPPED .ass
header (never its build_captions.py source). Sheet wording is the text
authority; SONG_WORDS (ASR) start times drive the per-word highlight.
Alignment is global difflib over the whole song (sheet tokens vs cleaned
ASR words), so line-boundary bleeds, garbles and echoes resolve by sequence
instead of by time window. Writes work/swing/captions_karaoke.ass +
work/swing/lyrics.srt."""
import difflib, json, os, re

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
SWING = os.path.join(P, "work/swing")
plan = json.load(open(os.path.join(SWING, "plan.json")))
LINES = plan["lines"]

HEADER = """[Script Info]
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


def ass_time(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int((t % 3600) // 60):02d}:{t % 60:05.2f}"


def srt_time(t):
    t = max(0.0, t)
    return f"{int(t // 3600):02d}:{int((t % 3600) // 60):02d}:{t % 60:06.3f}"


def norm(w):
    w = re.sub(r"[^a-z0-9'.]", "", w.lower()).strip("'.")
    return {"smoove": "smoov", "smoove": "smoov", "smoov": "smoov",
            "smoogers": "smoov", "smooth": "smoov",
            "shoot": "super", "blood": "mind", "judged": "judge",
            "callin": "calling", "1": "one", "4": "pointfour"}.get(w, w)


# ---- cleaned ASR stream (same cleaning as the planner) ----
song = json.load(open(os.path.join(P, "SONG_WORDS.json")))["words"]
song = sorted(song, key=lambda w: w["start"])
song = [w for w in song if w["end"] > w["start"]]


def dedupe_phrases(ws):
    out, i = [], 0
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

# ---- sheet token stream (bootyhole expands to 2 timing tokens) ----
# timing token: (line_no, display_index, display_word)
timing = []
for line in LINES:
    for di, dw in enumerate(line["text"].split()):
        if dw.lower().strip(",.") == "bootyhole":
            timing.append((line["no"], di, dw))
            timing.append((line["no"], di, dw))
        else:
            timing.append((line["no"], di, dw))
sheet_norm = []
for idx, (ln, di, dw) in enumerate(timing):
    if dw.lower().strip(",.") == "bootyhole":
        # first of the pair -> booty, second -> hole
        prev_same = sum(1 for j in range(idx) if timing[j] == (ln, di, dw))
        sheet_norm.append("booty" if prev_same == 0 else "hole")
    else:
        sheet_norm.append(norm(dw))
song_norm = [norm(w["word"]) for w in song]

# ---- global alignment ----
sm = difflib.SequenceMatcher(a=sheet_norm, b=song_norm, autojunk=False)
times = [None] * len(timing)   # ASR start per timing token
ends = [None] * len(timing)    # ASR end per timing token
padded = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1):
            times[i1 + k] = song[j1 + k]["start"]
            ends[i1 + k] = song[j1 + k]["end"]
    elif tag == "replace":
        for k in range(min(i2 - i1, j2 - j1)):
            times[i1 + k] = song[j1 + k]["start"]
            ends[i1 + k] = song[j1 + k]["end"]
    # delete/insert: sheet tokens stay None (padded below); ASR dropped
last_end = 0.0
for i in range(len(timing)):
    if times[i] is None:
        times[i] = last_end
        ends[i] = last_end
        padded.append(i)
    last_end = ends[i]

# ---- per-line display times ----
events, srt = [], []
for li, line in enumerate(LINES):
    ln = line["no"]
    idxs = [i for i, (l, _, _) in enumerate(timing) if l == ln]
    disp = line["text"].split()
    dtimes = []
    for di in range(len(disp)):
        tt = [times[i] for i in idxs if timing[i][1] == di]
        dtimes.append(tt[0] if tt else line["start"])
    nxt = LINES[li + 1] if li + 1 < len(LINES) else None
    line_end = nxt["start"] if nxt else line["end"] + 0.3
    for i, tok in enumerate(disp):
        st = dtimes[i]
        en = dtimes[i + 1] if i + 1 < len(dtimes) else line_end
        if en <= st:
            en = st + 0.05
        pre = (" ".join(disp[:i]) + " ") if i else ""
        post = (" " + " ".join(disp[i + 1:])) if i + 1 < len(disp) else ""
        text = f"{pre}{{\\1c&H0000FFFF&}}{tok}{{\\1c&H00FFFFFF&}}{post}"
        events.append(f"Dialogue: 0,{ass_time(st)},{ass_time(en)},V6Line,,0,0,0,,{text}")
    srt.append((dtimes[0], line_end, line["text"]))

with open(os.path.join(SWING, "captions_karaoke.ass"), "w") as f:
    f.write(HEADER + "\n".join(events) + "\n")
with open(os.path.join(SWING, "lyrics.srt"), "w") as f:
    for i, (st, en, text) in enumerate(srt, 1):
        f.write(f"{i}\n{srt_time(st)} --> {srt_time(en)}\n{text}\n\n")

print(f"ASS events: {len(events)}  SRT entries: {len(srt)}")
print(f"sheet timing tokens: {len(timing)}  ASR words: {len(song)}  "
      f"padded (no ASR match): {len(padded)}")
for i in padded:
    ln, di, dw = timing[i]
    print(f"  PADDED L{ln:02d} '{dw}' at {times[i]:.2f}s")
print("CAPTIONS_DONE")
