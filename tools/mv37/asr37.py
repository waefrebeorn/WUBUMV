# ASR helper: patches PyAV open() mismatch (metadata_errors kwarg, researched) then transcribes a wav path -> JSON words.
import sys, json, pathlib
import av
_orig_open = av.open
def patched(*a, **k):
    k.pop("metadata_errors", None)
    return _orig_open(*a, **k)
av.open = patched
from faster_whisper import WhisperModel
wav = sys.argv[1]
m = WhisperModel("base", device="cpu", compute_type="int8")
segs, info = m.transcribe(wav, beam_size=5, word_timestamps=True, language="en")
words=[]; txt=[]
for s in segs:
    txt.append(s.text.strip())
    for wd in (s.words or []):
        words.append({"word": wd.word.strip(), "start": round(wd.start,3), "end": round(wd.end,3)})
print(json.dumps({"text": " ".join(txt), "words": words}))
