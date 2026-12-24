import json, os, pathlib, subprocess, sys, time
P=pathlib.Path(os.path.expandvars(r"$WUBU_HOME/wubu/loremotion/projects/MV-37_intake_20261213"))
PYEXE=os.path.expandvars(r"$WUBU_HOME/AppData/Local/hermes/tools/python-3.14.9+20261021-win32-x64/python.exe")
POSTER=os.path.expandvars(r"$WUBU_HOME/wubu/repos/wubutv-network/musicvideo/c11/poster.py")
MVFIRE=os.path.expandvars(r"$WUBU_HOME/wubu/repos/wubutv-network/musicvideo/c11/bin/mvfire.exe")
TAKES=P/"takes"; WORK=P/"work"; CREDS=str(WORK/"creds37.json")
TAKES.mkdir(exist_ok=True); WORK.mkdir(exist_ok=True)
def refresh():
    r=subprocess.run([PYEXE,POSTER,"creds",CREDS],cwd=str(WORK),capture_output=True,text=True,timeout=120)
    print("refresh rc",r.returncode,(r.stdout+r.stderr)[:200]); return r.returncode==0
def fire_one(job,log):
    tmp=WORK/"_one.json"; tmp.write_text(json.dumps([job],indent=1))
    for attempt in (1,2):
        refresh()
        print(f"FIRING {job['name']} attempt {attempt} ref={job.get('ref','(none)')}", flush=True)
        r=subprocess.run([MVFIRE,"--prompts",str(tmp),"--out-takes",str(TAKES).replace("\\","/"),"--creds",CREDS.replace("\\","/"),"--ledger",str(WORK/"fire_ledger37.jsonl").replace("\\","/"),"--gap","5","--start","0","--limit","1"],cwd=str(WORK),capture_output=True,text=True,timeout=1800)
        out=(r.stdout or "")+(r.stderr or "")
        with open(log,"a") as f: f.write(f"--- {job['name']} attempt{attempt} rc={r.returncode} ---\n{out}\n")
        print(job['name'], "done" if "status done" in out else "FAILED/other", "rc", r.returncode, flush=True)
        print(out[-1200:], flush=True)
        if "status done" in out: return True
        if "captcha_failed" in out and attempt==1: continue
        return False
    return False
def main():
    src,log=sys.argv[1],sys.argv[2]; limit=int(sys.argv[3]) if len(sys.argv)>3 else 99
    jobs=json.loads(pathlib.Path(src).read_text()); done=0
    for job in jobs:
        if done>=limit: break
        landed=TAKES/f"{job['name']}.mp4"
        if landed.exists() and landed.stat().st_size>10000:
            print("SKIP landed",job['name']); continue
        if fire_one(job,log): done+=1
        else: print("FAILED job recorded, continuing:",job['name'])
    print("fire37 done landed_this_run",done)
if __name__=="__main__": main()
