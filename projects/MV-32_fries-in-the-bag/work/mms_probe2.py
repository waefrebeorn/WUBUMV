#!/usr/bin/env python3
"""MV-32 MMS-FA API probe: inspect tokenizer/aligner I/O on a 20s slice."""
import wave
import numpy as np
import torch, torchaudio

bundle = torchaudio.pipelines.MMS_FA
model = bundle.get_model()
tokenizer = bundle.get_tokenizer()
aligner = bundle.get_aligner()
print("tokenizer:", type(tokenizer))
print("aligner:", type(aligner))

_w = wave.open(
    "/home/hatch/workspace/wubutv-network/musicvideo/MV-32_fries-in-the-bag/work/swing/vocals_16k.wav")
_n, sr = _w.getnframes(), _w.getframerate()
_a = np.frombuffer(_w.readframes(_n), dtype=np.int16).astype("float32") / 32768.0
waveform = torch.from_numpy(_a).unsqueeze(0)
print("waveform:", waveform.shape, sr)
seg = waveform[:, : 20 * 16000]
transcript = "coal mines are calling spread them cheeks wide coal inside"
toks = tokenizer(transcript.split())
print("tokens type:", type(toks), "n_words:", len(toks))
print("tokens head:", toks[:3])
with torch.inference_mode():
    emission, _ = model(seg)
print("emission:", emission.shape)
try:
    out = aligner(emission[0], toks)
    print("aligner out type:", type(out))
    if isinstance(out, tuple):
        for i, o in enumerate(out):
            print(f"  [{i}] {type(o)}", (o[:3] if hasattr(o, '__getitem__') else o))
    else:
        print("  head:", out[:3])
except Exception as e:
    print("aligner(emission[0], toks) FAILED:", type(e).__name__, e)
    # fallback: functional.forced_align
    targets = torch.tensor([toks], dtype=torch.int32) if not isinstance(toks, torch.Tensor) else toks.unsqueeze(0)
    al, sc = torchaudio.functional.forced_align(emission, targets, blank=0)
    print("forced_align ok:", type(al), al.shape if hasattr(al, 'shape') else len(al),
          type(sc))
