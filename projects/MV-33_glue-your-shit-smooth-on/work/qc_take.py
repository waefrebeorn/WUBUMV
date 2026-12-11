#!/usr/bin/env python3
"""MV-33 take QC ASR — dual checkpoint, house lyrics config.
Usage: qc_take.py <take_mp4> <qc_dir>
Writes <qc_dir>/g7.json in the build's established format:
{file, head_rms_0_1.7, ambient_rms_0_0.5, checkpoints:{large-v3:[...], distil-large-v3:[...]}}
Checkpoints: large-v3 (A) + distil-large-v3 (B), faster-whisper int8,
cpu_threads=2, NO VAD, word timestamps on. RMS per segment from the
16k wav samples.
"""
import json, subprocess, sys, os
import numpy as np
from faster_whisper import WhisperModel

take, qcdir = sys.argv[1], sys.argv[2]
os.makedirs(qcdir, exist_ok=True)
wav = os.path.join(qcdir, "take_16k.wav")
subprocess.run(["ffmpeg", "-v", "error", "-i", take, "-ar", "16000",
                "-ac", "1", wav, "-y"], check=True)
import wave
w = wave.open(wav)
n = w.getnframes()
samples = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
sr = w.getframerate()
w.close()

def rms(a, b):
    i0, i1 = int(a * sr), min(int(b * sr), len(samples))
    if i1 <= i0:
        return 0.0
    return float(np.sqrt(np.mean(samples[i0:i1] ** 2)))

out = {"file": take,
       "head_rms_0_1.7": rms(0.0, 1.7),
       "ambient_rms_0_0.5": rms(0.0, 0.5),
       "checkpoints": {}}
for name in ["large-v3", "distil-large-v3"]:
    model = WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=2)
    segments, info = model.transcribe(
        samples, language="en", vad_filter=False, word_timestamps=True,
        condition_on_previous_text=False, beam_size=5)
    rows = []
    for seg in segments:
        rows.append({
            "start": seg.start, "end": seg.end, "text": seg.text.strip(),
            "avg_logprob": seg.avg_logprob,
            "words": [{"w": wd.word, "start": wd.start, "end": wd.end,
                       "prob": wd.probability} for wd in (seg.words or [])],
            "seg_rms": rms(seg.start, seg.end)})
    out["checkpoints"][name] = rows
    del model
json.dump(out, open(os.path.join(qcdir, "g7.json"), "w"), indent=1)
for name, rows in out["checkpoints"].items():
    print(f"== {name}: {len(rows)} segments")
    for r in rows:
        print(f"  {r['start']:6.2f}-{r['end']:6.2f} rms={r['seg_rms']:.4f} {r['text']!r}")
