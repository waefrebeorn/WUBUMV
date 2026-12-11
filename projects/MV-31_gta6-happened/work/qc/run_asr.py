#!/usr/bin/env python3
"""MV-31 ASR: faster-whisper large-v3-turbo int8, cpu_threads=2, NO VAD,
word_timestamps=True, 30s chunked windows (single-pass drops repeated sections —
MV-30 lesson). Audio fed as decoded float array (PyAV file decode unreliable).
Outputs: SONG_WORDS.json (project root) + work/qc/asr_chunked.json (raw segments).
"""
import json, os, sys
import numpy as np
from scipy.io import wavfile

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
os.environ.setdefault("HF_HUB_OFFLINE", "1")

sr, data = wavfile.read(f"{PROJ}/work/track_16k.wav")
assert sr == 16000
y = data.astype(np.float32)
if np.abs(y).max() > 1.5:
    y = y / 32768.0
dur = len(y) / sr
print(f"audio: {dur:.2f}s", flush=True)

from faster_whisper import WhisperModel
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
print("model loaded", flush=True)

CH = 30.0
words, segs = [], []
t0 = 0.0
while t0 < dur:
    t1 = min(t0 + CH, dur)
    chunk = y[int(t0 * sr):int(t1 * sr)]
    segments, info = model.transcribe(chunk, language="en", vad_filter=False,
                                      word_timestamps=True, beam_size=5)
    for s in segments:
        segs.append({"start": round(t0 + s.start, 2), "end": round(t0 + s.end, 2),
                     "text": s.text})
        if s.words:
            for w in s.words:
                words.append({"word": w.word.strip(),
                              "start": round(t0 + w.start, 2),
                              "end": round(t0 + w.end, 2)})
    print(f"chunk {t0:.0f}-{t1:.0f}s done, words so far={len(words)}", flush=True)
    t0 = t1

out = {"language": "en",
       "source": "faster-whisper large-v3-turbo int8, chunked 30s windows, no VAD, word_timestamps",
       "words": words}
tmp = f"{PROJ}/SONG_WORDS.json.tmp"
with open(tmp, "w") as f:
    json.dump(out, f, indent=1)
with open(tmp) as f:
    json.load(f)
os.replace(tmp, f"{PROJ}/SONG_WORDS.json")

tmp2 = f"{PROJ}/work/qc/asr_chunked.json.tmp"
with open(tmp2, "w") as f:
    json.dump(segs, f, indent=1)
with open(tmp2) as f:
    json.load(f)
os.replace(tmp2, f"{PROJ}/work/qc/asr_chunked.json")

print(f"DONE words={len(words)} first={words[0]['start'] if words else None} last={words[-1]['end'] if words else None}", flush=True)
