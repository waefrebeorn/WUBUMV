#!/usr/bin/env python3
"""MV-29 master-audio spot-check: transcribe the FINISHED MASTER's
audio (Checkpoint A: faster-whisper large-v3-turbo int8, no VAD,
word timestamps) and diff the normalized word stream against the
track's own SONG_WORDS.json. The master audio is track.mp3
re-encoded to AAC, so the streams should agree almost exactly;
landmark word times are checked against the lyric timeline."""
import json, os, re, subprocess, sys

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MASTER = os.path.join(P, "masters/mv29_dario-belongs-in-the-rubber-room_16x9.mp4")
WAV = "/tmp/mv29_master_audio.wav"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", MASTER,
                "-vn", "-ac", "1", "-ar", "16000", WAV], check=True)

from faster_whisper import WhisperModel
import numpy as np
from scipy.io import wavfile
_sr, _pcm = wavfile.read(WAV)
audio = _pcm.astype(np.float32) / 32768.0
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8",
                     cpu_threads=2)
segments, _ = model.transcribe(audio, word_timestamps=True, vad_filter=False)
mw = []
for seg in segments:
    for w in seg.words or []:
        mw.append({"w": re.sub(r"[^a-z]", "", w.word.lower()),
                   "s": round(w.start, 2), "e": round(w.end, 2)})
json.dump(mw, open(os.path.join(P, "work/qc/master_asr_words.json"), "w"), indent=1)

song = [{"w": re.sub(r"[^a-z]", "", w["word"].lower()),
         "s": w["start"], "e": w["end"]}
        for w in json.load(open(os.path.join(P, "SONG_WORDS.json")))]
a = [w["w"] for w in mw if w["w"]]
b = [w["w"] for w in song if w["w"]]
import difflib
sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
print(f"master words: {len(a)}  track words: {len(b)}  "
      f"sequence similarity: {sm.ratio():.4f}")
def at(t, tol=0.6):
    return [w for w in mw if abs(w["s"] - t) <= tol]
for t, expect in [(0.00, "rubber"), (3.52, "dario"), (105.22, "dario"),
                  (142.86, "dario"), (168.56, "yeah"), (183.08, "rubber")]:
    got = at(t)
    hit = any(w["w"] == expect for w in got)
    print(f"landmark {t:7.2f} expect '{expect}': {'OK' if hit else 'MISS'} "
          f"-> {[(w['w'], w['s']) for w in got][:4]}")
print(f"last master word: {mw[-1] if mw else None}")
