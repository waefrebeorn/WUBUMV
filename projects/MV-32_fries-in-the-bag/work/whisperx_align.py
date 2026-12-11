#!/usr/bin/env python3
"""MV-32 forced alignment: WhisperX (primary) on the Demucs vocal stem.

Reads: work/swing/htdemucs/htdemucs/track_48k/vocals.wav
  (16k mono copy made at work/swing/vocals_16k.wav)
Steps: transcribe (large-v3-turbo int8, CPU) -> align (wav2vec2) ->
  match aligned words to the sheet (lyrics.txt) in order, allowing the
  known garble aliases -> per-line start/end from first/last word.
Writes: SONG_WORDS_FA.json (words + aligner scores + line index) and
  SONG_WORDS.json (MV-31 format: language/source/words).
Atomic writes: temp file -> json.load-verify -> os.replace.
"""
import json, os, re, sys
import numpy as np

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
STEM = os.path.join(PROJ, "work/swing/htdemucs/htdemucs/track_48k/vocals.wav")
VOC16 = os.path.join(PROJ, "work/swing/vocals_16k.wav")
LYRICS = os.path.join(PROJ, "lyrics.txt")

# garble aliases: model-heard -> sheet word (normalised, lowercased)
ALIASES = {
    "smooth": "smoove",
    "nigger": "nigga",
    "nick": "nigga",
    "niggas": "nigga",
    "booty": "bootyhole",   # model splits bootyhole -> booty hole
    "hole": None,            # consumed with preceding booty
    "cold": "coal",
    "crow": "coal",
    "shits": "shit",
    "move": None,            # "shits, move off" garble of "shit smoove off"
    "fry": "fries",
    "shit": "shit",
}

def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())

def sheet_lines():
    lines = []
    section = None
    for raw in open(LYRICS):
        s = raw.strip()
        if not s:
            continue
        if s.startswith("[") and s.endswith("]"):
            section = s[1:-1]
            continue
        lines.append({"section": section, "text": s, "words": s.split()})
    return lines

def atomic_json(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1)
    json.load(open(tmp))  # verify
    os.replace(tmp, path)

def main():
    import whisperx
    import subprocess
    if not os.path.exists(STEM):
        print(f"STEM MISSING: {STEM}", flush=True)
        sys.exit(2)
    if not os.path.exists(VOC16):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", STEM,
                        "-ac", "1", "-ar", "16000", VOC16], check=True)
    print("loading whisperx large-v3-turbo (int8, cpu)...", flush=True)
    model = whisperx.load_model("large-v3-turbo", device="cpu",
                                compute_type="int8")
    audio = whisperx.load_audio(VOC16)
    print("transcribing...", flush=True)
    result = model.transcribe(audio, language="en", batch_size=4)
    print("loading align model...", flush=True)
    model_a, metadata = whisperx.load_align_model(language_code="en",
                                                  device="cpu")
    print("aligning...", flush=True)
    result = whisperx.align(result["segments"], model_a, metadata,
                            audio, device="cpu")
    words = []
    for seg in result["segments"]:
        for w in seg.get("words", []):
            if "start" in w and "end" in w:
                words.append({"word": w["word"].strip(),
                              "start": round(float(w["start"]), 3),
                              "end": round(float(w["end"]), 3),
                              "score": round(float(w.get("score", 0.0)), 3)})
    print(f"aligned {len(words)} words", flush=True)
    json.dump({"segments": result["segments"]}, open(
        os.path.join(PROJ, "work/qc/whisperx_raw.json"), "w"), indent=1)

    # ---- match to sheet in order ----
    lines = sheet_lines()
    sheet_words = []
    for li, ln in enumerate(lines):
        for w in ln["words"]:
            sheet_words.append((li, w))
    # normalised model word stream (expand booty hole etc. handled in matcher)
    fa = []
    mi = 0  # model index
    unmatched = []
    for li, sw in sheet_words:
        target = norm(sw)
        found = None
        # scan forward up to 6 model words for the target (or an alias)
        for j in range(mi, min(mi + 6, len(words))):
            mw = norm(words[j]["word"])
            if mw == target or ALIASES.get(mw) == target:
                found = j
                break
            if mw == "" :
                continue
        if found is None:
            unmatched.append({"line": li + 1, "word": sw,
                              "at_model_idx": mi})
            fa.append({"word": sw, "line": li + 1, "start": None,
                       "end": None, "score": None, "status": "unmatched"})
            continue
        # consume any alias-split words (e.g. booty + hole -> one sheet word)
        w = words[found]
        start, end = w["start"], w["end"]
        score = w["score"]
        mi = found + 1
        if target == "bootyhole" and found + 1 < len(words) and \
                norm(words[found + 1]["word"]) == "hole":
            end = words[found + 1]["end"]
            mi = found + 2
        fa.append({"word": sw, "line": li + 1, "start": start, "end": end,
                   "score": score, "status": "matched"})
    # line boundaries from matched words
    line_rows = []
    for li, ln in enumerate(lines):
        lw = [x for x in fa if x["line"] == li + 1 and x["start"] is not None]
        if lw:
            line_rows.append({"line": li + 1, "section": ln["section"],
                              "text": ln["text"], "start": lw[0]["start"],
                              "end": lw[-1]["end"],
                              "words_matched": len(lw),
                              "words_total": len(ln["words"])})
        else:
            line_rows.append({"line": li + 1, "section": ln["section"],
                              "text": ln["text"], "start": None, "end": None,
                              "words_matched": 0,
                              "words_total": len(ln["words"])})
    matched = sum(1 for x in fa if x["status"] == "matched")
    print(f"sheet words: {len(sheet_words)}, matched: {matched}, "
          f"unmatched: {len(unmatched)}", flush=True)
    for u in unmatched:
        print("  UNMATCHED:", u, flush=True)

    atomic_json(os.path.join(PROJ, "SONG_WORDS_FA.json"), {
        "method": "whisperx 3.8.6 large-v3-turbo int8 + wav2vec2 align, "
                  "on Demucs htdemucs two-stem vocal stem",
        "audio": "work/swing/htdemucs/htdemucs/track_48k/vocals.wav",
        "sheet_words": len(sheet_words),
        "matched": matched,
        "unmatched": unmatched,
        "words": fa,
        "lines": line_rows,
    })
    atomic_json(os.path.join(PROJ, "SONG_WORDS.json"), {
        "language": "en",
        "source": "whisperx 3.8.6 large-v3-turbo int8 + wav2vec2 align "
                  "on Demucs vocal stem, matched to lyrics.txt in order",
        "words": [{"word": x["word"], "start": x["start"], "end": x["end"]}
                  for x in fa if x["start"] is not None],
    })
    print("WROTE SONG_WORDS_FA.json + SONG_WORDS.json", flush=True)

if __name__ == "__main__":
    main()
