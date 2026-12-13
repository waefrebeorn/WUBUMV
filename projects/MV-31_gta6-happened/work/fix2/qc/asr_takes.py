import json, sys, wave
import numpy as np
from faster_whisper import WhisperModel
PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
names = sys.argv[1:]
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
try:
    out = json.load(open(f"{PROJ}/work/fix2/qc/asr_takes.json"))
except Exception:
    out = {}
for name in names:
    w = wave.open(f"{PROJ}/work/fix2/qc/{name}.wav", "rb")
    n = w.getnframes(); raw = w.readframes(n); w.close()
    y = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    segs, info = model.transcribe(y, language="en", word_timestamps=True, vad_filter=False, beam_size=5)
    words, text = [], []
    for s in segs:
        text.append(s.text.strip())
        for wd in (s.words or []):
            words.append({"w": wd.word.strip(), "start": round(wd.start, 2), "end": round(wd.end, 2), "p": round(wd.probability, 3)})
    out[name] = {"text": " ".join(text), "words": words}
    print(name, "done", flush=True)
    json.dump(out, open(f"{PROJ}/work/fix2/qc/asr_takes.json", "w"), indent=1)
print("ALL DONE")
