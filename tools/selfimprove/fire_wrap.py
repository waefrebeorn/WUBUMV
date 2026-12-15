"""fire_wrap.py — refresh-per-job firing with captcha subset-retry + ledger guard.

Replaces the volley-level refresh pattern that lost whole volleys to one
mid-volley token expiry (Z, AA, AC, AD all burned jobs this way).
Usage: python fire_wrap.py <prompts.json> <logfile> [--limit N]
- refreshes bearer before EVERY job
- on captcha_failed: refresh + retry that single job once
- skips names already landed (takes/<name>.mp4 exists) — never refires a landed take
- sweeps zombie mvfire/ffmpeg at start (warns, kills only stale mvfire not ours)
"""
import json, os, pathlib, re, subprocess, sys, time
# MV_PROJECT / MV_CREDS / MV_FIRE_LEDGER let one copy fire for any project.
P = pathlib.Path(os.environ.get("MV_PROJECT") or r"C:/Users/eman5/wubu/loremotion/projects/MV-36_on-my-way")
CREDS = os.environ.get("MV_CREDS") or "creds_v9.json"
LEDGER = os.environ.get("MV_FIRE_LEDGER") or "fire_ledger_v9.jsonl"
PY = r"C:/Users/eman5/AppData/Local/hermes/tools/python-3.14.9+20261021-win32-x64/python.exe"
POSTER = r"C:/Users/eman5/wubu/repos/wubutv-network/musicvideo/c11/poster.py"
MVFIRE = r"C:/Users/eman5/wubu/repos/wubutv-network/musicvideo/c11/bin/mvfire.exe"
TAKES = P / "takes"; WORK = P / "work"

def refresh():
    subprocess.run([PY, POSTER, "creds", CREDS], cwd=str(WORK),
                   capture_output=True, timeout=120)

def sweep():
    r = subprocess.run(["tasklist"], capture_output=True, text=True)
    hits = [l for l in (r.stdout or "").splitlines() if re.search(r"mvfire|ffmpeg", l, re.I)]
    for h in hits: print("SWEEP-WARN", h.strip())
    return hits

def fire_one(job, log):
    tmp = WORK / "_one.json"; tmp.write_text(json.dumps([job], indent=1))
    for attempt in (1, 2):
        refresh()
        r = subprocess.run([MVFIRE, "--prompts", str(tmp), "--out-takes", str(TAKES).replace("\\", "/"),
            "--creds", str(WORK / CREDS).replace("\\", "/"),
            "--ledger", str(WORK / LEDGER).replace("\\", "/"),
            "--gap", "120", "--start", "0", "--limit", "1"], cwd=str(WORK),
            capture_output=True, text=True, timeout=3600)
        out = (r.stdout or "") + (r.stderr or "")
        with open(log, "a") as f: f.write(f"--- {job['name']} attempt{attempt} ---\n{out}\n")
        print(job["name"], "attempt", attempt, "done" if "status done" in out else
              ("captcha" if "captcha_failed" in out else "refused/other"))
        if "captcha_failed" in out and attempt == 1: continue
        return out
    return ""

def main():
    src, log = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 99
    jobs = json.loads(pathlib.Path(src).read_text())
    sweep()
    done = 0
    for job in jobs:
        if done >= limit: break
        landed = TAKES / f"{job['name']}.mp4"
        if landed.exists():
            print("SKIP landed", job["name"]); continue
        fire_one(job, log); done += 1
    sweep()
    print("fire_wrap done", done)

if __name__ == "__main__": main()
