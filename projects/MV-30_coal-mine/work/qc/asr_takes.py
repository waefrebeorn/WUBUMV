import json
import numpy as np
from scipy.io import wavfile
from faster_whisper import WhisperModel
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=2)
out = {}
base = "/home/hatch/workspace/wubutv-network/musicvideo/MV-30_coal-mine/work/qc/"
for name in ["mv30_s01_t1","mv30_s02_t1","mv30_s04_t1","mv30_s05_t1","mv30_s06_t1"]:
    sr, data = wavfile.read(base+name+".wav")
    audio = data.astype(np.float32) / 32768.0
    segs, info = model.transcribe(audio, word_timestamps=True, vad_filter=False)
    words = []
    for s in segs:
        for w in (s.words or []):
            words.append({"w": w.word.strip(), "s": round(w.start,2), "e": round(w.end,2), "p": round(w.probability,2)})
    out[name] = words
    print(name, "|", " ".join(w["w"] for w in words), flush=True)
json.dump(out, open(base+"asr_takes.json","w"), indent=1)
print("DONE")
