import wave, json
import numpy as np
from faster_whisper import WhisperModel

def load_wav16(path):
    w = wave.open(path)
    n, ch = w.getnframes(), w.getnchannels()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype("float32") / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return a

audio = load_wav16("work/qc/s13/audio16k.wav")
m = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8")
segs, info = m.transcribe(audio, word_timestamps=True, language="en")
out = []
for s in segs:
    out.append({"start": round(s.start,2), "end": round(s.end,2), "text": s.text,
                "words": [{"w": w.word, "s": round(w.start,2), "e": round(w.end,2)} for w in (s.words or [])]})
print(json.dumps(out, indent=1))
