#!/usr/bin/env python3
"""Lipsync testbed: measure one take per old MV project against its master.

Reads projects/*/MANIFEST.md verified HF paths, downloads the smallest
master + first (preferably s01) take, extracts audio, runs
take_sync --envelope (s01: --song-start 0; otherwise --find-start),
retimes fixable takes through syl_warp anchors and re-measures
(closed loop: anchors come from the same windows, so the after
numbers prove the warp machinery, not independent sync).
Media stays in /tmp and is deleted per project; nothing is committed.
Output: JSON lines to stdout / --out FILE.
"""
import glob, json, math, os, re, shutil, struct, subprocess, sys, tempfile, urllib.parse, urllib.request, wave

BASE = "https://huggingface.co/datasets/WaefreBeorn/wubutv-network-media/resolve/main/"
API = "https://huggingface.co/api/datasets/WaefreBeorn/wubutv-network-media/tree/main/"
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
WORK = "/tmp/testbed"

def sh(cmd, timeout=300):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)

def candidates(proj_dir):
    try:
        with open(os.path.join(proj_dir, "MANIFEST.md")) as f:
            txt = f.read()
    except OSError:
        return None, None, False
    paths = re.findall(r"VERIFIED `([^`]+)`", txt)
    masters = [p for p in paths if "/masters/" in p and p.endswith(".mp4")]
    takes = [p for p in paths if "/takes/" in p and p.endswith(".mp4")]
    def pref(p):
        b = os.path.basename(p)
        return (0 if "_chat" in b else 1 if "50mb" in b else 2, len(b))
    master = sorted(masters, key=pref)[0] if masters else None
    s01 = sorted(p for p in takes if re.search(r"s0?1[-_]", os.path.basename(p)))
    take = (s01 or sorted(takes) or [None])[0]
    return master, take, bool(s01)

def api_first_take(proj):
    """Manifest sample had no take: ask HF tree for the takes folder."""
    try:
        with urllib.request.urlopen(API + "musicvideo/" + urllib.parse.quote(proj) + "/takes?limit=100", timeout=30) as r:
            items = json.load(r)
        mp4 = [i["path"] for i in items if i["path"].endswith(".mp4")]
        s01 = [p for p in mp4 if re.search(r"s0?1[-_]", os.path.basename(p))]
        return (s01 or mp4 or [None])[0], bool(s01)
    except Exception:
        return None, False

def fetch_audio(path, out_wav):
    # Stream-extract audio only: masters are ~45 MB, /tmp is 512 MB,
    # parallel downloads filled it and caused MASTER-FETCH-FAIL rows.
    url = BASE + urllib.parse.quote(path)
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", url, "-vn", "-ac", "1",
            "-ar", "16000", "-c:a", "pcm_s16le", out_wav], 300)
    if r.returncode == 0 and os.path.exists(out_wav) and os.path.getsize(out_wav) > 10000:
        return True
    mp4 = out_wav + ".mp4"
    r = sh(["curl", "-fsSL", "--retry", "2", "--max-time", "240", "-o", mp4, url], 300)
    if r.returncode != 0 or not os.path.exists(mp4) or os.path.getsize(mp4) < 10000:
        if os.path.exists(mp4):
            os.remove(mp4)
        return False
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", mp4, "-vn", "-ac", "1",
            "-ar", "16000", "-c:a", "pcm_s16le", out_wav], 180)
    os.remove(mp4)
    return r.returncode == 0 and os.path.exists(out_wav)

def measure(take_wav, song_wav, start_args, anchors=None):
    cmd = [os.path.join(ROOT, "tools/c11/take_sync"), take_wav, song_wav,
           "--envelope", "--json"] + start_args
    if anchors:
        cmd += ["--anchors-out", anchors]
    r = sh(cmd, 180)
    if r.returncode != 0:
        return {"error": (r.stderr or r.stdout).strip()[:200]}
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"error": "unparseable: " + r.stdout[:200]}

def warp_wav(take_wav, framemap, out_wav):
    """Resample take audio through syl_warp framemap (song_rel -> take)."""
    rows = []
    with open(framemap) as f:
        for line in f:
            p = line.strip().split(",")
            if len(p) >= 2:
                try:
                    a, b = float(p[0]), float(p[1])
                except ValueError:
                    continue
                if math.isfinite(a) and math.isfinite(b) and a >= 0 and b >= 0:
                    rows.append((a, b))
    if len(rows) < 2 or any(rows[i][0] <= rows[i-1][0] for i in range(1, len(rows))):
        return False
    with wave.open(take_wav) as w:
        if w.getsampwidth() != 2 or w.getnchannels() != 1:
            return False
        sr = w.getframerate(); n = w.getnframes()
        raw = w.readframes(n)
    x = struct.unpack("<%dh" % (len(raw) // 2), raw)
    dur = rows[-1][0]
    out = []  # output t=0 is song_rel rows[0][0]; caller offsets start
    j = 0
    for i in range(int(rows[0][0] * sr), int(dur * sr)):
        t = i / sr
        while j + 1 < len(rows) and rows[j + 1][0] < t:
            j += 1
        (s0, a0), (s1, a1) = rows[j], rows[min(j + 1, len(rows) - 1)]
        frac = 0 if s1 <= s0 else min(1, max(0, (t - s0) / (s1 - s0)))
        pos = (a0 + frac * (a1 - a0)) * sr
        lo = int(pos); hi = min(lo + 1, len(x) - 1)
        out.append(int(x[lo] + (x[hi] - x[lo]) * (pos - lo)) if 0 <= lo < len(x) else 0)
    out = [max(-32768, min(32767, v)) for v in out]
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(struct.pack("<%dh" % len(out), *out))
    return rows[0][0]

def run_project(proj_dir):
    proj = os.path.basename(proj_dir)
    master, take, is_s01 = candidates(proj_dir)
    if master and not take:
        take, is_s01 = api_first_take(proj)
    row = {"project": proj, "master": master, "take": take, "s01": is_s01}
    if not master or not take:
        row["verdict"] = "NO-MEDIA"
        return row
    os.makedirs(WORK, exist_ok=True)
    work = tempfile.mkdtemp(prefix=proj + "-", dir=WORK)  # unique: parallel sweeps must not rmtree each other
    try:
        song_wav, take_wav = f"{work}/song.wav", f"{work}/take.wav"
        if not fetch_audio(master, song_wav):
            row["verdict"] = "MASTER-FETCH-FAIL"; return row
        if not fetch_audio(take, take_wav):
            row["verdict"] = "TAKE-FETCH-FAIL"; return row
        anchors = f"{work}/anchors.csv"
        start_args = ["--song-start", "0"] if is_s01 else ["--find-start"]
        m = measure(take_wav, song_wav, start_args, anchors)
        row.update(m)
        # retime where fixable: measured, not in sync, enough anchors
        fixable = (m.get("verdict") in ("FIXED OFFSET", "GROWING DRIFT")
                   and m.get("windows", 0) >= 5
                   and abs(m.get("drift_ms", 9999)) <= 400
                   and abs(m.get("median_lag_ms", 9999)) <= 1200
                   and (is_s01 or m.get("find_corr", 0) >= 0.5)
                   and m.get("confidence") != "low"
                   and m.get("confidence_score", 0) >= 0.45)
        if m.get("verdict") in ("FIXED OFFSET", "GROWING DRIFT") and not fixable:
            row["retime"] = "NOT-FIXABLE-AMBIGUOUS"
        if fixable and os.path.exists(anchors):
            framemap = f"{work}/framemap.csv"
            r = sh([os.path.join(ROOT, "tools/c11/syl_warp"), anchors,
                    "--fps", "100", "--out", framemap], 60)
            row["warp"] = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip()[:120]
            offset = warp_wav(take_wav, framemap, f"{work}/retimed.wav") if r.returncode == 0 else False
            if offset is not False:
                after = measure(f"{work}/retimed.wav", song_wav,
                                ["--song-start", str(m.get("song_start_s", 0) + offset)])
                row["after"] = after
        return row
    finally:
        shutil.rmtree(work, ignore_errors=True)

def main():
    argv = sys.argv[1:]
    out_path, jobs, only = None, 1, []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--out", "--jobs"):
            if i + 1 >= len(argv):
                print(f"usage: testbed.py [--out FILE] [--jobs N] [MV-xx ...] ({a} needs a value)", file=sys.stderr)
                return 2
            if a == "--out":
                out_path = argv[i + 1]
            else:
                try:
                    jobs = int(argv[i + 1])
                except ValueError:
                    jobs = 0
                if jobs < 1:
                    print("usage: --jobs must be a positive integer", file=sys.stderr)
                    return 2
            i += 2
        elif a.startswith("--"):
            print(f"usage: testbed.py [--out FILE] [--jobs N] [MV-xx ...] (unknown {a})", file=sys.stderr)
            return 2
        else:
            only.append(a); i += 1
    dirs = sorted(d for d in glob.glob(os.path.join(ROOT, "projects", "MV-*"))
                  if os.path.isdir(d) and os.path.exists(os.path.join(d, "MANIFEST.md")))
    dirs = [d for d in dirs if not only or os.path.basename(d) in only]
    def safe(d):
        try:
            return run_project(d)
        except Exception as e:  # keep the sweep going, record honestly
            return {"project": os.path.basename(d), "verdict": "ERROR", "error": str(e)[:200]}
    rows = []
    if jobs > 1:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=jobs) as ex:
            for row in ex.map(safe, dirs):
                rows.append(row); print(json.dumps(row), flush=True)
    else:
        for d in dirs:
            row = safe(d); rows.append(row); print(json.dumps(row), flush=True)
    if out_path:
        with open(out_path, "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
