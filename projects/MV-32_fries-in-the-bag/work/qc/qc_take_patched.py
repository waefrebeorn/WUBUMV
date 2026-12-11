#!/usr/bin/env python3
"""qc_take_patched.py — qc_take.py equivalent with a PyAV compat shim.
The installed PyAV rejects faster-whisper's metadata_errors kwarg; drop it.
Usage: qc_take_patched.py <take.mp4> <outdir>"""
import sys, os, json, subprocess
import av as _av
_orig_open = _av.open
def _patched(*a, **k):
    k.pop("metadata_errors", None)
    return _orig_open(*a, **k)
_av.open = _patched

import numpy as np
import wave as _wave
from faster_whisper import WhisperModel

take, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
wav = os.path.join(outdir, "audio16k.wav")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", take, "-vn", "-ac", "1",
                "-ar", "16000", wav], check=True)
with _wave.open(wav, "rb") as wf:
    sr = wf.getframerate()
    raw = wf.readframes(wf.getnframes())
data = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
rms = {}
for s in range(int(len(data) / sr) + 1):
    seg = data[s * sr:(s + 1) * sr]
    if len(seg):
        rms[s] = round(float(20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-9)), 1)
print("RMS per second dBFS:", rms, flush=True)

model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
segs, _info = model.transcribe(wav, word_timestamps=True, vad_filter=False,
                               beam_size=1)
words = []
for seg in segs:
    for w in (seg.words or []):
        words.append({"word": w.word.strip(), "start": round(w.start, 3),
                      "end": round(w.end, 3)})
name = os.path.basename(outdir.rstrip("/"))
out = os.path.join(outdir, f"asr_{name}.json")
with open(out, "w") as f:
    json.dump({"take": take, "rms_dbfs": rms, "words": words}, f, indent=1)
print(f"WROTE {out} words={len(words)}")
print("TEXT:", " ".join(w["word"] for w in words))
