import json, os, pathlib, subprocess, statistics
from collections import Counter
P=pathlib.Path(".")
r=subprocess.run([os.path.expandvars(r"$WUBU_HOME/wubu/tools/bin/ffprobe.exe"),"-v","error","-show_entries","format=duration","-of","json","track.mp3"],capture_output=True,text=True)
dur=float(json.loads(r.stdout)["format"]["duration"])
tl=json.loads((P/"LYRIC_TIMELINE.json").read_text())
durs=[L["end"]-L["start"] for L in tl]
print(f"duration {dur:.2f}s frames@24 {round(dur*24)} lines {len(tl)}")
print(f"line dur min {min(durs):.2f} median {statistics.median(durs):.2f} mean {statistics.mean(durs):.2f} max {max(durs):.2f}")
panels=[]; i=0
while i<len(tl):
    if durs[i]>=2.2 or i==len(tl)-1:
        panels.append([i]); i+=1
    else:
        panels.append([i,i+1]); i+=2
print("panels needed:", len(panels))
SECT=[(0,2,"intro"),(3,12,"verse1"),(13,22,"chorus1"),(23,33,"verse2"),(34,43,"chorus2"),(44,51,"breakdown"),(52,61,"final"),(62,64,"outro")]
def sect(n):
    for a,b,nm in SECT:
        if a<=n<=b: return nm
ERA={"intro":"red","verse1":"red","chorus1":"blue","verse2":"blue","chorus2":"red","breakdown":"red","final":"blue","outro":"red"}
FRAMES=["CU","MCU","WIDE","TRACK","OTS","INSERT"]
PARAMS={"red":["casting_user_supplied/03_oil_portrait.jpg","casting_user_supplied/02_ballroom_heart_hands.jpg","casting_user_supplied/01_smoothon_apply_forehead.jpg"],
        "blue":["casting_user_supplied/05_studio_heart_hands.jpg","work/storyboard_batch1/sb04_fries_counter.png","work/storyboard_batch1/sb02_convertible.png"]}
rows=[]
for pi,grp in enumerate(panels):
    L0=tl[grp[0]]; s=sect(grp[0]); era=ERA[s]
    if pi%3==2: era="blue" if era=="red" else "red"
    rows.append({"panel":pi+1,"lines":grp,"t0":L0["start"],"t1":tl[grp[-1]]["end"],"section":s,"era":era,"framing":FRAMES[pi%len(FRAMES)],"src":PARAMS[era][pi%len(PARAMS[era])],"text":" ".join(tl[g]["text"] for g in grp)})
plan=["# MV-37 panel plan - measured from master #3","",
 f"- Duration {dur:.2f}s = {round(dur*24)} frames @24fps; {len(tl)} lyric lines; median line {statistics.median(durs):.2f}s",
 f"- Shot target 2.6-5.5s => **{len(panels)} panels** (1/line, short lines paired).", 
 "- ERA LAW (user): BLUE shirt = PRESENT time. RED coat/wig = VERY OLD time. One gentleman, likeness followed across eras; era flips on hook rhythm.",
 "- Sections: " + ", ".join(f"{nm} {tl[a]['start']:.0f}-{tl[b]['end']:.0f}s={ERA[nm].upper()}" for a,b,nm in SECT),"",
 "| # | t0-t1 | sec | era | framing | src | lines |","|---|---|---|---|---|---|---|"]
for r in rows: plan.append(f"| {r['panel']} | {r['t0']:.1f}-{r['t1']:.1f} | {r['section']} | {r['era'].upper()} | {r['framing']} | {pathlib.Path(r['src']).name} | {r['text'][:58]} |")
(P/"PANEL_PLAN.md").write_text("\n".join(plan))
pathlib.Path("work/panel_plan.json").write_text(json.dumps(rows,indent=1))
print("\n".join(plan[:12]))
print("era split:", Counter(r["era"] for r in rows), "| framing:", Counter(r["framing"] for r in rows))
