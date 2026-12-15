"""gate_take.py — ONE command per take: head crop + ASR words + freeze + mouth sheet
+ structured verdict line appended to TAKE_MAP_V9.md.

Replaces the copy-pasted inline gate snippet (which produced the ad04/ad05
head-filename slicing bug and several '[no result recorded]' verdict gaps).
Usage: python gate_take.py <take_name> "<sheet line>" <song_span> [--append]
       python gate_take.py <take_name> "<sheet line>" <song_span> --append "KEEP|REJECT(words)|BANK|REJECT(mouth)"
Mouth verdict stays human/vision: this prints the sheet path; --append requires
the mouth+identity call already made, so the map line is never half-written.
"""
import json, os, pathlib, re, subprocess, sys, wave
import numpy as np
# MV_PROJECT / MV_QC / MV_TAKE_MAP let one copy gate any project.
P = pathlib.Path(os.environ.get("MV_PROJECT") or r"C:/Users/eman5/wubu/loremotion/projects/MV-36_on-my-way")
FF = r"C:/Users/eman5/wubu/tools/bin/ffmpeg.exe"
PY = r"C:/Users/eman5/AppData/Local/hermes/tools/python-3.14.9+20261021-win32-x64/python.exe"
TK = P / "takes"; W = P / "work"; QC = W / (os.environ.get("MV_QC") or "qc_v9")
MAPFILE = pathlib.Path(os.environ.get("MV_TAKE_MAP") or (QC / "TAKE_MAP_V9.md"))

def main():
    name, sheet, song_span = sys.argv[1], sys.argv[2], float(sys.argv[3])
    append = sys.argv[sys.argv.index("--append") + 1] if "--append" in sys.argv else None
    src = TK / f"{name}.mp4"
    assert src.exists(), f"take missing: {src}"
    head = QC / f"{name}_head.png"
    subprocess.run([FF, "-v", "error", "-y", "-ss", "1.2", "-i", str(src), "-frames:v", "1",
                    "-vf", "crop=340:300:240:20,scale=680:600", str(head)], check=True)
    wav = QC / f"_w_{name}.wav"
    subprocess.run([FF, "-v", "error", "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", "16000", str(wav)], check=True)
    with wave.open(str(wav)) as w:
        audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    from faster_whisper import WhisperModel
    m = WhisperModel("base", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, beam_size=5, word_timestamps=True)
    words, text = [], []
    for s in segs:
        text.append(s.text.strip())
        for wd in (s.words or []):
            words.append({"word": wd.word.strip(), "start": round(wd.start, 3), "end": round(wd.end, 3)})
    (QC / "words" / f"{name}.json").write_text(json.dumps({"words": words}, indent=1))
    sp = round(words[-1]["end"] - words[0]["start"], 2) if words else 0
    r = subprocess.run([FF, "-v", "info", "-i", str(src), "-vf", "freezedetect=n=0.003:d=0.25",
                        "-an", "-f", "null", "-"], capture_output=True, text=True)
    ev = re.findall(r"freeze_start:\s*([\d.]+).*?freeze_duration:\s*([\d.]+)", r.stdout + r.stderr, re.S)
    ft = round(sum(float(d) for _, d in ev), 2)
    subprocess.run([PY, "mouth_sheets.py", name], cwd=str(W), capture_output=True)
    print(f"{name} TEXT: {' '.join(text)} | span {sp} song {song_span} ratio {round(sp/song_span,2) if song_span else 0}")
    print(f" SHEET: {sheet}")
    print(f" FREEZE total {ft} {ev or 'none'}")
    print(f" HEAD: {head}\n SHEET_IMG: {QC/'sheets'/f'{name}.png'}")
    if append:
        line = f"- {name}: {append} ASR span {sp} vs song {song_span} (x{round(sp/song_span,2) if song_span else 0}), freeze {ft}."
        with open(MAPFILE, "a") as f: f.write(line + "\n")
        print("APPENDED:", line)

if __name__ == "__main__": main()
