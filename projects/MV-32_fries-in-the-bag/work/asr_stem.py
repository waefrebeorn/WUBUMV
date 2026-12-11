#!/usr/bin/env python3
"""MV-32 cross-check ASR: chunked faster-whisper on the Demucs vocal stem.

WhisperX stalled in pyannote VAD on this VM (work/qc/whisperx_stalled.log),
so the Stage-1 roles inverted: torchaudio MMS-FA is the primary forced
aligner and this chunked ASR (the MV-30/31 proven path: 30s windows, no
VAD, word timestamps, large-v3-turbo int8 CPU) is the cross-check.

Input:  work/swing/vocals_16k.wav
Output: work/qc/asr_stem_words.json  {words:[{word,start,end,prob}], segments:[...]}
"""
import json, os, sys, wave
import numpy as np
from faster_whisper import WhisperModel

def load_wav16(path):
    w = wave.open(path)
    n, ch, sr = w.getnframes(), w.getnchannels(), w.getframerate()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype("float32") / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a, sr

PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag"
VOC = os.path.join(PROJ, "work/swing/vocals_16k.wav")
OUT = os.path.join(PROJ, "work/qc/asr_stem_words.json")
CHUNK = 30.0

def main():
    audio, sr = load_wav16(VOC)
    assert sr == 16000, sr
    dur = len(audio) / sr
    print(f"audio {dur:.1f}s", flush=True)
    model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
    words, segs = [], []
    t = 0.0
    while t < dur:
        seg_audio = audio[int(t * sr):int(min(t + CHUNK, dur) * sr)]
        segments, info = model.transcribe(
            seg_audio, language="en", beam_size=5, vad_filter=False,
            word_timestamps=True)
        for s in segments:
            segs.append({"start": round(t + s.start, 3),
                         "end": round(t + s.end, 3), "text": s.text})
            for w in (s.words or []):
                words.append({"word": w.word.strip(),
                              "start": round(t + w.start, 3),
                              "end": round(t + w.end, 3),
                              "prob": round(w.probability, 3)})
        print(f"chunk @{t:.0f}s done: {len(words)} words total", flush=True)
        t += CHUNK
    json.dump({"method": "faster-whisper large-v3-turbo int8, chunked 30s, "
                         "no VAD, on Demucs vocal stem",
               "duration": dur, "words": words, "segments": segs},
              open(OUT, "w"), indent=1)
    print(f"WROTE {OUT}: {len(words)} words, {len(segs)} segments", flush=True)

if __name__ == "__main__":
    main()
