import json, sys
import numpy as np
from scipy.io import wavfile
from faster_whisper import WhisperModel
PROJ = "/home/hatch/workspace/wubutv-network/musicvideo/MV-31_gta6-happened"
names = sys.argv[1:]
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
try:
    out = json.load(open(f"{PROJ}/work/qc/volley7/asr_takes.json"))
except Exception:
    out = {}
for name in names:
    sr, data = wavfile.read(f"{PROJ}/work/qc/volley7/{name}.wav")
    y = data.astype(np.float32)
    if np.abs(y).max() > 1.5:
        y = y / 32768.0
    segs, info = model.transcribe(y, language="en", word_timestamps=True, vad_filter=False, beam_size=5)
    words, text = [], []
    for s in segs:
        text.append(s.text.strip())
        for w in (s.words or []):
            words.append({"w": w.word.strip(), "start": round(w.start, 2), "end": round(w.end, 2), "p": round(w.probability, 3)})
    out[name] = {"text": " ".join(text), "words": words}
    print(name, "done", flush=True)
    json.dump(out, open(f"{PROJ}/work/qc/volley7/asr_takes.json", "w"), indent=1)
print("ALL DONE")
