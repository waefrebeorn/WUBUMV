#!/usr/bin/env python3
"""MV-33 track transcription — house lyrics config: faster-whisper
large-v3-turbo int8, cpu_threads=2, NO VAD, word timestamps on.
The dual-ASR (VAD on) collapsed on this track: large-v3 hallucinated
'Amara.org' over 0-32.2s and distil returned fragments only.
Output: work/asr_turbo_mv33.json (segments + per-word times).
"""
import json, subprocess, sys
from faster_whisper import WhisperModel

SRC = "track.mp3"
WAV = "work/track_16k.wav"  # already extracted at 16k mono
OUT = "work/asr_turbo_mv33.json"

model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
segments, info = model.transcribe(
    WAV, language="en", vad_filter=False, word_timestamps=True,
    condition_on_previous_text=False, beam_size=5)
out = {"model": "large-v3-turbo", "language": info.language,
       "language_probability": info.language_probability, "segments": []}
for seg in segments:
    out["segments"].append({
        "start": seg.start, "end": seg.end, "text": seg.text,
        "avg_logprob": seg.avg_logprob,
        "words": [{"w": w.word, "start": w.start, "end": w.end,
                   "prob": w.probability} for w in (seg.words or [])]})
json.dump(out, open(OUT, "w"), indent=1)
print(f"segments={len(out['segments'])} words={sum(len(s['words']) for s in out['segments'])}")
for s in out["segments"]:
    print(f"{s['start']:7.2f}-{s['end']:7.2f} {s['text'].strip()[:100]}")
