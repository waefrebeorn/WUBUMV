#!/usr/bin/env python3
"""MDX-Net vocal stem for song-side forced alignment.

Research 2026-12-26 (SAUCE/41): center extraction / mid-side /
spectral gating measured useless on MV-22 (side only -9.4dB,
vocal does not dominate center). Neural separation or nothing.
Model UVR-MDX-NET-Voc_FT.onnx (UVR, credit Anjok07/aufr33,
link-depot only, never commit):
  https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/UVR-MDX-NET-Voc_FT.onnx
  SHA-256 534b2070...ce111, 66.8MB. Default local path
  ~/workspace/tools/audio-separator-models/UVR-MDX-NET-Voc_FT.onnx
  or $WUBU_MDX_MODEL.
Runner: numpy port of tools/wubuwizard/mdx_onnx_cpu.py recipe
(n_fft 6144, hop 1024, dim_f 3072, chunk 261120 @44.1k,
overlap 0.25), no scipy/torch. Separation once per song,
cached by master size+mtime; ~15-27min per 3min song on this
shard, run alone (memory).
"""
import hashlib
import os
import subprocess
import sys
import time
import wave
from pathlib import Path

import numpy as np

N_FFT, HOP, DIM_F, SEG = 6144, 1024, 3072, 256
CHUNK = HOP * (SEG - 1)
TRIM = N_FFT // 2
GEN = CHUNK - 2 * TRIM
OVERLAP = 0.25
# periodic Hann == torch.hann_window
WINDOW = (0.5 - 0.5 * np.cos(2 * np.pi * np.arange(N_FFT) / N_FFT)).astype(np.float64)


def find_model():
    cands = [os.environ.get("WUBU_MDX_MODEL"),
             str(Path.home() / "workspace/tools/audio-separator-models/UVR-MDX-NET-Voc_FT.onnx"),
             str(Path.home() / "workspace/wubuwizard-cpu-sep/UVR-MDX-NET-Voc_FT.onnx"),
             str(Path.home() / "workspace/models/UVR-MDX-NET-Voc_FT.onnx")]
    for c in cands:
        if c and Path(c).exists():
            return Path(c)
    raise SystemExit(
        "MDX model not found. Download (link-depot, never commit):\n"
        "  https://github.com/TRvlvr/model_repo/releases/download/"
        "all_public_uvr_models/UVR-MDX-NET-Voc_FT.onnx\n"
        "to ~/workspace/tools/audio-separator-models/ or set $WUBU_MDX_MODEL")


def stft_complex(mix):
    """[2,T] float32 -> [4,DIM_F,frames] float32 raw DFT sums."""
    pad = N_FFT // 2
    chans = []
    for ch in range(2):
        x = np.pad(mix[ch].astype(np.float64), pad, mode="reflect")
        frames = 1 + (len(x) - N_FFT) // HOP
        idx = np.arange(N_FFT)[None, :] + HOP * np.arange(frames)[:, None]
        z = np.fft.rfft(x[idx] * WINDOW, axis=1).T  # [bins, frames]
        chans.append(z[:DIM_F])
    return np.stack([chans[0].real, chans[0].imag,
                     chans[1].real, chans[1].imag]).astype(np.float32)


def istft_complex(spec):
    """[4,DIM_F,frames] -> [2,T] float32, manual trim of center pad."""
    pad = N_FFT // 2
    out = []
    for ch in range(2):
        z = spec[ch * 2].astype(np.float64) + 1j * spec[ch * 2 + 1]
        z = np.vstack([z, np.zeros((1, z.shape[1]), dtype=np.complex128)])
        frames = np.fft.irfft(z, n=N_FFT, axis=0) * WINDOW[:, None]
        length = N_FFT + HOP * (z.shape[1] - 1)
        x = np.zeros(length)
        wsum = np.zeros(length)
        for i in range(z.shape[1]):
            s = i * HOP
            x[s:s + N_FFT] += frames[:, i]
            wsum[s:s + N_FFT] += WINDOW ** 2
        x /= np.maximum(wsum, 1e-10)
        out.append(x[pad:-pad].astype(np.float32))
    return np.stack(out)


def demix(session, mix):
    step = int((1 - OVERLAP) * CHUNK)
    pad = GEN + TRIM - (mix.shape[-1] % GEN)
    mixture = np.concatenate(
        (np.zeros((2, TRIM), np.float32), mix,
         np.zeros((2, pad), np.float32)), axis=1)
    result = np.zeros((2, mixture.shape[-1]), np.float32)
    divider = np.zeros((2, mixture.shape[-1]), np.float32)
    n = (mixture.shape[-1] + step - 1) // step
    t0 = time.time()
    for i, start in enumerate(range(0, mixture.shape[-1], step)):
        end = min(start + CHUNK, mixture.shape[-1])
        actual = end - start
        part = mixture[:, start:end]
        if actual < CHUNK:
            part = np.concatenate(
                (part, np.zeros((2, CHUNK - actual), np.float32)), axis=1)
        spek = stft_complex(part)[None]
        spek[:, :, :3, :] = 0
        pred = session.run(None, {"input": spek})[0]
        tar = istft_complex(pred[0])
        window = np.hanning(actual).astype(np.float32)
        result[:, start:end] += tar[:, :actual] * window
        divider[:, start:end] += window
        print(f"  stem chunk {i + 1}/{n} {time.time() - t0:.0f}s",
              flush=True)
    waves = result / np.maximum(divider, 1e-8)
    return waves[:, TRIM:-TRIM][:, :mix.shape[-1]]


def read_wav16(path):
    with wave.open(str(path)) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        data = np.frombuffer(w.readframes(n), dtype=np.int16)
    data = data.reshape(-1, ch).T.astype(np.float32) / 32768.0
    if ch == 1:
        data = np.stack([data[0], data[0]])
    return sr, data


def write_wav16(path, sr, data):
    pcm = (np.clip(data.T, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def stem_for(master):
    """Cached vocal stem wav for a master file. Returns Path."""
    master = Path(master)
    st = master.stat()
    # content key, NOT path/mtime: copying media to a new work dir
    # must hit the same stem cache, else every rerun re-separates
    # (245s + OOM under parallel runs, MV-22/MV-24 2026-12-26)
    h = hashlib.sha256()
    with open(master, "rb") as fh:
        h.update(fh.read(1 << 20))
        if st.st_size > (1 << 20):
            fh.seek(-(1 << 20), 2)
            h.update(fh.read())
    key = hashlib.sha256(
        f"{master.name}|{st.st_size}|{h.hexdigest()}".encode()
    ).hexdigest()[:16]
    cache = Path.home() / "workspace/stems" / key
    out = cache / "vocals.wav"
    if out.exists() and out.stat().st_size > 1000:
        return out
    cache.mkdir(parents=True, exist_ok=True)
    raw = cache / "master44.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(master),
                    "-vn", "-ac", "2", "-ar", "44100",
                    "-c:a", "pcm_s16le", str(raw)],
                   check=True, stdin=subprocess.DEVNULL)
    sr, mix = read_wav16(raw)
    assert sr == 44100
    import onnxruntime as ort
    so = ort.SessionOptions()
    so.intra_op_num_threads = 2
    so.inter_op_num_threads = 1
    so.log_severity_level = 3
    session = ort.InferenceSession(str(find_model()),
                                   providers=["CPUExecutionProvider"],
                                   sess_options=so)
    peak = np.abs(mix).max()
    print(f"vocal stem: separating {mix.shape[1] / sr:.1f}s "
          f"(once per song, cached {cache})", flush=True)
    vocals = demix(session, mix / peak if peak else mix) * peak
    write_wav16(out, sr, vocals)
    raw.unlink(missing_ok=True)
    print(f"vocal stem: {out}")
    return out


if __name__ == "__main__":
    print(stem_for(sys.argv[1]))
