#!/usr/bin/env python3
"""MV-32 LYRIC_TIMELINE.md builder.

Inputs: SONG_WORDS_FA.json (MMS-FA primary; WhisperX stalled — see the
  FA file's method field) + work/qc/ocr_lines.json
  (RapidOCR baked-text sweep) + lyrics.txt (TEXT authority).
Output: LYRIC_TIMELINE.md in the MV-31 format:
  sections line + per-line table with [confirmed]/[inferred]/[assumed]
  tags + an OCR-vs-sheet discrepancy section.
Tag rules:
  [confirmed] = every word FA-matched, median word score >= 0.5.
  [inferred]  = some words matched but < all, or median score < 0.5 —
                 times are measured on the matched words; gaps estimated.
  [assumed]   = NO words matched — times estimated from neighbours/grid;
                 flagged, never silently dropped.
OCR note per line: whether the baked text shows the line in a window
overlapping [start-2, end+2] (first-three-words match, normalised).
"""
import json, os, re

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
FA = os.path.join(PROJ, "SONG_WORDS_FA.json")
OCR = os.path.join(PROJ, "work/qc/ocr_lines.json")
OUT = os.path.join(PROJ, "LYRIC_TIMELINE.md")

def norm(s):
    # RapidOCR merges adjacent words ("Coalminesarecalling") — compare
    # with ALL spaces stripped so merged/split renderings match.
    return re.sub(r"[^a-z0-9]", "", s.lower()).strip()

def strip_label(s):
    # OCR merges a section label with the following line, e.g.
    # "[Chorus]Getyourbooty" — drop a leading [label] before comparing.
    return re.sub(r"^\[[^\]]*\]", "", s)

def main():
    fa = json.load(open(FA))
    ocr = json.load(open(OCR)) if os.path.exists(OCR) else []
    # OCR: per-second visible text, normalised, joined
    ocr_by_t = {}
    for e in ocr:
        txt = " ".join(e["lines"])
        ocr_by_t[e["t"]] = norm(txt)
    lines = fa["lines"]
    words = fa["words"]

    # --- estimate missing line times from neighbours (grid fallback) ---
    # First pass: fill None start/end by interpolating between the nearest
    # measured neighbours, proportional to word counts.
    measured = [(i, r) for i, r in enumerate(lines) if r["start"] is not None]
    for i, r in enumerate(lines):
        if r["start"] is not None:
            continue
        prev = max([m for m in measured if m[0] < i], default=None)
        nxt = min([m for m in measured if m[0] > i], default=None)
        if prev and nxt:
            # linear interpolation by line index
            f = (i - prev[0]) / (nxt[0] - prev[0])
            r["start"] = round(prev[1]["end"] + f * (nxt[1]["start"] - prev[1]["end"]), 2)
            r["end"] = round(r["start"] + 1.5, 2)
            r["estimated"] = True
        elif prev:
            r["start"] = round(prev[1]["end"] + 0.5, 2)
            r["end"] = round(r["start"] + 1.5, 2)
            r["estimated"] = True
        elif nxt:
            r["end"] = round(nxt[1]["start"] - 0.5, 2)
            r["start"] = round(r["end"] - 1.5, 2)
            r["estimated"] = True

    # --- tag + OCR note per line ---
    rows = []
    for r in lines:
        li = r["line"]
        lw = [w for w in words if w["line"] == li and w["start"] is not None]
        scores = [w["score"] for w in lw if w.get("score") is not None]
        med = sorted(scores)[len(scores) // 2] if scores else 0.0
        if r.get("estimated"):
            tag = "[assumed]"
        elif r["words_matched"] == r["words_total"] and med >= 0.5:
            tag = "[confirmed]"
        else:
            tag = "[inferred]"
        # OCR agreement
        needle = norm(" ".join(r["text"].split()[:3]))
        seen = False
        if r["start"] is not None:
            for t in range(max(0, int(r["start"]) - 2),
                           int(r["end"]) + 3):
                if needle and needle in ocr_by_t.get(t, ""):
                    seen = True
                    break
        rows.append({**r, "tag": tag, "median_score": round(med, 3),
                     "ocr_seen": seen})

    # --- sections ---
    sections = []
    cur = None
    for r in rows:
        if cur is None or cur["name"] != r["section"]:
            if cur:
                sections.append(cur)
            cur = {"name": r["section"], "start": r["start"],
                   "end": r["end"]}
        cur["end"] = r["end"]
    if cur:
        sections.append(cur)

    # --- discrepancies: baked lines never in the sheet ---
    sheet_norm = {norm(r["text"]) for r in rows}
    baked_extra = []
    seen_windows = set()
    for e in ocr:
        for ln in e["lines"]:
            n = norm(strip_label(ln))
            if n and n not in sheet_norm and n not in seen_windows:
                # ignore titles/boilerplate; ignore fragments that are a
                # substring of a sheet line (label merged onto a line start)
                if n in ("friesinthebag", "bywaefrebeorn",
                         "madewithsuno") or n.startswith("["):
                    continue
                if any(n in s or s in n for s in sheet_norm):
                    continue
                baked_extra.append((e["t"], ln))
                seen_windows.add(n)
    sheet_never_baked = [r for r in rows if not r["ocr_seen"]]

    with open(OUT, "w") as f:
        f.write("# MV-32 \"Fries In The Bag\" — Lyric Timeline\n\n")
        f.write("Text authority: `lyrics.txt` (user sheet, verbatim) + baked "
                "OCR (`work/qc/ocr_lines.json`, RapidOCR 1fps sweep). Timing "
                "authority: torchaudio MMS-FA forced alignment on the "
                "Demucs vocal stem (`SONG_WORDS_FA.json`) — WhisperX, the "
                "briefed primary, stalled in pyannote VAD on this VM "
                "(`work/qc/whisperx_stalled.log`), so the roles inverted; "
                "chunked faster-whisper ASR cross-check in "
                "`work/qc/fa_crosscheck.json`. Tags: **[confirmed]** = "
                "FA matched every word (median score ≥ 0.5); **[inferred]** "
                "= partial match or low scores — times measured on matched "
                "words, gaps estimated; **[assumed]** = no FA match — times "
                "estimated from neighbours/grid, flagged for swing-stage "
                "hand-check, never silently dropped.\n\n")
        f.write("## Sections\n")
        parts = []
        for s in sections:
            parts.append(f"{s['name']} {s['start']}–{s['end']}")
        f.write("- " + " · ".join(parts) + "\n\n")
        f.write("## Lines\n")
        f.write("| # | Line (sheet) | Start | End | Tag | OCR baked |\n")
        f.write("|---|---|---|---|---|---|\n")
        for r in rows:
            f.write(f"| {r['line']} | {r['text']} | {r['start']} | "
                    f"{r['end']} | {r['tag']} | "
                    f"{'seen' if r['ocr_seen'] else 'NOT SEEN'} |\n")
        f.write("\n## Discrepancies (OCR baked text vs sheet)\n\n")
        if baked_extra:
            f.write("Baked lines NOT in the sheet:\n")
            for t, ln in baked_extra:
                f.write(f"- t={t}s: \"{ln}\"\n")
        else:
            f.write("No baked lines outside the sheet (labels, title and "
                    "\"MADE WITH SUNO\" boilerplate excluded).\n")
        f.write("\nSheet lines never seen baked in an overlapping window:\n")
        if sheet_never_baked:
            for r in sheet_never_baked:
                f.write(f"- L{r['line']} \"{r['text']}\" "
                        f"({r['start']}–{r['end']}, {r['tag']})\n")
        else:
            f.write("None — every sheet line was seen baked.\n")
    print(f"WROTE {OUT}: {len(rows)} lines, "
          f"{sum(1 for r in rows if r['tag']=='[confirmed]')} confirmed, "
          f"{sum(1 for r in rows if r['tag']=='[inferred]')} inferred, "
          f"{sum(1 for r in rows if r['tag']=='[assumed]')} assumed; "
          f"baked-extra={len(baked_extra)}, "
          f"never-baked={len(sheet_never_baked)}")

if __name__ == "__main__":
    main()
