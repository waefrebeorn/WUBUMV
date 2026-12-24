"""mouth_audit37.py — MV-37 mouth-onset audit sheet builder + FA onset overlay list.
Usage: python mouth_audit37.py <take_name> <line_n>
Builds labeled 6-frame sheet (0.3..4.8s in 0.9 steps, house pattern) for a take and
prints the FA word onsets of the assigned line (from SONG_WORDS_fa.json) so the human
vision verdict can check: mouth OPEN at/just-before word onsets, CLOSED only at line end,
no jaw anticipating audio by >2 frames (research rule), no frozen-open holds.
Vision verdict stays human (vision_analyze) — this tool only assembles evidence.
"""
import json, os, pathlib, subprocess, sys
P = pathlib.Path(os.path.expandvars(r"$WUBU_HOME/wubu/loremotion/projects/MV-37_intake_20261213"))
FF = os.path.expandvars(r"$WUBU_HOME/wubu/tools/bin/ffmpeg.exe")
OUT = P/"work/qc_g1/mouth"; OUT.mkdir(parents=True, exist_ok=True)
TIMES = [0.3,1.2,2.1,3.0,3.9,4.8]
def main():
    name, line_n = sys.argv[1], int(sys.argv[2])
    src = P/"takes"/f"{name}.mp4"; assert src.exists(), src
    r = subprocess.run([FF.replace("ffmpeg.exe","ffprobe.exe"),"-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(src)],capture_output=True,text=True)
    try: dur=float(r.stdout.strip())
    except Exception: dur=5.28
    times=[min(t, max(0.1,dur-0.3)) for t in TIMES]
    cells=[]
    for i,t in enumerate(times):
        f=OUT/f"_tmp_{name}_{i}.png"
        subprocess.run([FF,"-v","error","-y","-ss",str(t),"-i",str(src),"-frames:v","1",str(f)],check=True)
        cells.append(f)
    from PIL import Image, ImageDraw
    im0=Image.open(cells[0]); w,h=im0.size; lab=22
    sheet=Image.new("RGB",(w*3,(h+lab)*2),(10,10,10)); d=ImageDraw.Draw(sheet)
    for i,f in enumerate(cells):
        im=Image.open(f); x,y=(i%3)*w,(i//3)*(h+lab)
        sheet.paste(im,(x,y+lab)); d.text((x+6,y+4),f"{name} @{TIMES[i]:.1f}s",fill=(255,220,0))
    out=OUT/f"{name}_mouth.png"; sheet.save(out)
    fa=json.loads((P/"SONG_WORDS_fa.json").read_text())["words"]
    onsets=[(w["word"],w["start"]) for w in fa if w["line"]==line_n]
    print("SHEET:", out)
    print(f"LINE {line_n} FA onsets (song clock):", onsets)
    print("CHECK: mouth OPEN at each onset cell, CLOSED only after last word; jaw must not lead audio >2 frames (~0.08s); no held-open flapping on sustained vowels.")
if __name__=="__main__": main()
