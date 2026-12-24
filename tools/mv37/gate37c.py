import json, os, pathlib, re, subprocess, sys
P = pathlib.Path(os.path.expandvars(r"$WUBU_HOME/wubu/loremotion/projects/MV-37_intake_20261213"))
FF = os.path.expandvars(r"$WUBU_HOME/wubu/tools/bin/ffmpeg.exe")
def norm(s): return re.findall(r"[a-z0-9']+", s.lower())
def sim(a,b):
    A,B=set(a),set(b); return round(len(A&B)/max(len(A|B),1),2)
def main():
    name, sheet_line = sys.argv[1], sys.argv[2]
    span = float(sys.argv[3]) if len(sys.argv)>3 else 0.0
    src = P/"takes"/f"{name}.mp4"; assert src.exists(), src
    QC = P/"work/qc_g1"
    sheet_png = QC/f"{name}_sheet.png"
    subprocess.run([FF,"-v","error","-y","-i",str(src),"-vf","fps=1,scale=320:180,tile=3x2:margin=4:padding=4","-frames:v","1",str(sheet_png)],check=True)
    wav = QC/f"_w_{name}.wav"
    subprocess.run([FF,"-v","error","-y","-i",str(src),"-vn","-ac","1","-ar","16000",str(wav)],check=True)
    # ASR via whisper CLI if available, else faster-whisper on raw file bytes (av workaround)
    heard=""; words=[]
    try:
        from faster_whisper import WhisperModel
        m=WhisperModel("base",device="cpu",compute_type="int8")
        audio = pathlib.Path(wav).read_bytes()
        segs,_=m.transcribe(audio,beam_size=5,word_timestamps=True)
        txt=[]
        for s in segs:
            txt.append(s.text.strip())
            for wd in (s.words or []): words.append({"word":wd.word.strip(),"start":round(wd.start,3),"end":round(wd.end,3)})
        heard=" ".join(txt)
    except Exception as e:
        heard=f"[ASR-ERR {type(e).__name__}: {str(e)[:120]}]"
    (QC/"words").mkdir(exist_ok=True)
    (QC/"words"/f"{name}.json").write_text(json.dumps({"words":words},indent=1))
    sc=sim(norm(sheet_line), norm(heard))
    sp=round(words[-1]["end"]-words[0]["start"],2) if words else 0
    r=subprocess.run([FF,"-v","info","-i",str(src),"-vf","freezedetect=n=0.003:d=0.25","-an","-f","null","-"],capture_output=True,text=True)
    ev=re.findall(r"freeze_start:\s*([\d.]+).*?freeze_duration:\s*([\d.]+)", r.stdout+r.stderr, re.S)
    ft=round(sum(float(d) for _,d in ev),2)
    print(f"{name} TEXT[{heard}] ASRspan {sp} song {span} sim {sc} {'PASS-words' if sc>=0.80 else 'FAIL-words'} freeze {ft}s n={len(ev)}")
    print(f" SHEET: {sheet_png}")
if __name__=="__main__": main()
