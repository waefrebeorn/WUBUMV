import sys, os, json, subprocess, wave, contextlib
import numpy as np

take, outdir = sys.argv[1], sys.argv[2]
os.makedirs(outdir, exist_ok=True)
name = os.path.basename(take).replace('.mp4', '')
scene = name.split('_')[1]  # s20

# audio extract
wav = os.path.join(outdir, 'audio16k.wav')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', take, '-vn', '-ac', '1', '-ar', '16000', wav], check=True)

# per-second RMS dBFS
with contextlib.closing(wave.open(wav, 'r')) as w:
    n = w.getnframes()
    data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768.0
sr = 16000
rms = {}
for s in range(int(np.ceil(len(data) / sr))):
    seg = data[s * sr:(s + 1) * sr]
    if len(seg) == 0:
        break
    v = np.sqrt(np.mean(seg ** 2))
    rms[s] = round(20 * np.log10(v), 1) if v > 0 else -120.0
print('RMS per second dBFS:', rms)

# ASR — house config: large-v3-turbo int8, cpu_threads=2, NO VAD
from faster_whisper import WhisperModel
model = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=2)
segments, info = model.transcribe(wav, word_timestamps=True, vad_filter=False)
out = {'segments': [], 'words': []}
for seg in segments:
    out['segments'].append({'start': seg.start, 'end': seg.end, 'text': seg.text,
                            'avg_logprob': seg.avg_logprob, 'no_speech_prob': seg.no_speech_prob})
    for wd in (seg.words or []):
        out['words'].append({'word': wd.word, 'start': wd.start, 'end': wd.end, 'probability': wd.probability})
        out['segments'][-1].setdefault('words', []).append(
            {'word': wd.word, 'start': wd.start, 'end': wd.end, 'probability': wd.probability})
with open(os.path.join(outdir, f'asr_{scene}.json'), 'w') as f:
    json.dump(out, f, indent=1)
for seg in out['segments']:
    print(f"[{seg['start']:.2f}-{seg['end']:.2f}] logp={seg['avg_logprob']:.3f} :: {seg['text']}")
