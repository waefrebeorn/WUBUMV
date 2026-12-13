#!/usr/bin/env python3
"""MV-32 Stage-1 forced alignment (PRIMARY): torchaudio MMS-FA on the
Demucs vocal stem, sheet text from lyrics.txt.

Method note (roles inverted vs the Slopcannon default): WhisperX was the
briefed primary but its transcribe path stalled in the pyannote VAD stage
on this VM (33 min, no segments — evidence work/qc/whisperx_stalled.log).
MMS-FA therefore runs as PRIMARY; chunked faster-whisper ASR on the same
stem (work/qc/asr_stem_words.json) is the cross-check (fa_crosscheck.py).

Outputs:
  SONG_WORDS_FA.json  {method, language, words[], lines[]}
  SONG_WORDS.json     {language, source, words:[{word,start,end}]} (MV-31 format)
Word score = mean of the word's TokenSpan scores (emission probabilities).
Frame rate: MMS emission is 50 Hz -> seconds = frame * 0.02.
"""
import json, os, re, wave
import numpy as np
import torch
import torchaudio

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
VOC = os.path.join(PROJ, "work/swing/vocals_16k.wav")
SHEET = os.path.join(PROJ, "lyrics.txt")
OUT_FA = os.path.join(PROJ, "SONG_WORDS_FA.json")
OUT_W = os.path.join(PROJ, "SONG_WORDS.json")
FRAME_S = 0.02

def load_wav16(path):
    w = wave.open(path)
    n, ch, sr = w.getnframes(), w.getnchannels(), w.getframerate()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype("float32") / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a, sr

def parse_sheet():
    """Return (sections, lines): lines = [{line, section, text, words[]}]"""
    sections, lines = [], []
    cur = None
    for raw in open(SHEET):
        s = raw.strip()
        if not s:
            continue
        if s.startswith("[") and s.endswith("]"):
            cur = s[1:-1]
            sections.append(cur)
            continue
        words = s.split()
        lines.append({"line": len(lines) + 1, "section": cur, "text": s,
                      "words": words})
    return sections, lines

def main():
    sections, lines = parse_sheet()
    print(f"sheet: {len(lines)} lines, sections={sections}", flush=True)
    bundle = torchaudio.pipelines.MMS_FA
    model = bundle.get_model()
    tokenizer = bundle.get_tokenizer()
    aligner = bundle.get_aligner()
    vocab = set(tokenizer.dictionary.keys())

    def norm_word(w):
        w = w.lower()
        return "".join(c for c in w if c in vocab)

    # Build token input: one entry per sheet word (skip empties defensively)
    flat = []          # (line_idx, word_idx_in_line, surface, normed)
    tok_input = []
    for li, ln in enumerate(lines):
        for wi, w in enumerate(ln["words"]):
            nw = norm_word(w)
            if not nw:
                continue
            flat.append((li, wi, w, nw))
            tok_input.append(nw)
    tokens = tokenizer(tok_input)
    print(f"aligning {len(tok_input)} words...", flush=True)

    audio, sr = load_wav16(VOC)
    assert sr == 16000, sr
    waveform = torch.from_numpy(audio).unsqueeze(0)
    # Chunked emission: a single forward over 172s OOM-killed this VM
    # (wav2vec2 attention over 8612 frames); 20s chunks keep peak memory
    # low, emissions concatenate, forced_align stays global.
    emissions = []
    CH = 20 * 16000
    with torch.inference_mode():
        for i in range(0, waveform.shape[1], CH):
            e, _ = model(waveform[:, i:i + CH])
            emissions.append(e)
            print(f"emission chunk @{i // 16000}s: {tuple(e.shape)}", flush=True)
    emission = torch.cat(emissions, dim=1)
    print(f"emission {tuple(emission.shape)}", flush=True)
    aligned, _scores = aligner(emission[0], tokens), None
    spans_per_word = aligned[0] if isinstance(aligned, tuple) else aligned
    assert len(spans_per_word) == len(flat), (len(spans_per_word), len(flat))

    words_out = []
    for (li, wi, surface, _nw), spans in zip(flat, spans_per_word):
        start = spans[0].start * FRAME_S
        end = spans[-1].end * FRAME_S
        score = float(np.mean([s.score for s in spans]))
        words_out.append({"word": surface, "start": round(start, 3),
                          "end": round(end, 3), "score": round(score, 3),
                          "line": li + 1})
    # line rows
    line_rows = []
    for li, ln in enumerate(lines):
        lw = [w for w in words_out if w["line"] == li + 1]
        line_rows.append({
            "line": li + 1, "section": ln["section"], "text": ln["text"],
            "start": lw[0]["start"] if lw else None,
            "end": lw[-1]["end"] if lw else None,
            "words_matched": len(lw), "words_total": len(ln["words"])})
    method = ("torchaudio MMS-FA forced alignment of lyrics.txt on the "
              "Demucs htdemucs vocal stem (work/swing/vocals_16k.wav). "
              "PRIMARY aligner: WhisperX (briefed primary) stalled in "
              "pyannote VAD on this VM — see work/qc/whisperx_stalled.log — "
              "so roles inverted: MMS-FA primary, chunked faster-whisper "
              "ASR on the stem as cross-check (work/qc/fa_crosscheck.json).")
    json.dump({"method": method, "language": "en", "tempo_bpm": 77.0,
               "words": words_out, "lines": line_rows},
              open(OUT_FA, "w"), indent=1)
    json.dump({"language": "en",
               "source": "MMS-FA forced alignment on Demucs vocal stem (MV-32)",
               "words": [{"word": w["word"], "start": w["start"],
                          "end": w["end"]} for w in words_out]},
              open(OUT_W, "w"), indent=1)
    print(f"WROTE {OUT_FA}: {len(words_out)} words, {len(line_rows)} lines",
          flush=True)
    print(f"first word: {words_out[0]}", flush=True)
    print(f"last word: {words_out[-1]}", flush=True)
    for r in line_rows:
        print(f"  L{r['line']:2d} [{r['section']}] {r['start']}–{r['end']}  {r['text']}",
              flush=True)

if __name__ == "__main__":
    main()
