#!/usr/bin/env python3
"""Fix a WHOLE music video, every singing scene, no partial shipping.

User verdict 2026-12-25: "it always falls apart after the first couple
scenes ... you're only checking the first couple scenes." Correct:
previous full-MV renders substituted 3-13 hand-picked fixed scenes and
left the rest of the singing at master timing. This tool is the fix
for everybody walking into the repo:

  1. Parse the project CUTLIST.md (every scene, window, take, lines).
  2. Download master + the cutlist take of EVERY scene from the HF CDN.
  3. Run syllable_sync.py --aligner fa (true MMS_FA forced alignment,
     per-syllable anchors, time-morph only) on EVERY singing scene.
     Instrumental/wordless scenes are listed, not silently skipped.
  4. Per-scene verdict table for ALL scenes: PASS / REJECTED (reason) /
     INSTRUMENTAL / NO-MEDIA. HARD RULE (2026-12-25): if its not
     synced proper ITS REJECTED -- phoneme timing matched to the
     song, per syllable means it (SAUCE/38). PASS requires the
     syllable_sync hard gate on the SPLICE MAP (take-audio FA
     per-phoneme timing matched to song FA, SAUCE/39); mouth ROI
     is advisory unless it conclusively falsifies. A rejected scene keeps
     its master span in the assembly, is named REJECTED in the
     table, and is NEVER substituted -- never silently shipped as
     "fixed", never silently dropped from the count.
  5. Assemble the full MV (assemble_mv.py) substituting only PASS
     clips; master audio unbroken.
  6. Contact sheet per fixed scene (from syllable_sync) + one full-MV
     contact sheet. The operator MUST view them before delivery;
     this tool prints the paths and the counts, it does not claim
     measured lip-sync (mouth verification is often INCONCLUSIVE).

Exit 4 = any singing scene REJECTED/NO-MEDIA (strict is the
DEFAULT; --no-strict is the explicit legacy escape hatch and must
never ship a music video). Exit 0 = every singing scene PASS.
Exit 1 = could not run (no cutlist scenes / no master).

Usage:
  fix_whole_mv.py --project projects/MV-22_i-love-spaghetti \
      --work ~/workspace/whole-mv/MV-22 --out ~/workspace/your_files/MV-22_FULL_whole.mp4
  fix_whole_mv.py --project ... --scenes-csv scenes.csv   # override parse
  fix_whole_mv.py --all projects --work ...               # batch every MV

Scenes CSV override columns: scene,start_s,end_s,take_file,singing(0/1)
(take_file relative to --work/media or absolute). Use it when a
cutlist format does not parse; the parser failing loudly is a feature.
"""
import argparse, csv, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
HF = "https://huggingface.co/datasets/WaefreBeorn/wubutv-network-media"
CDN = HF + "/resolve/main/"

SCENE_RE = re.compile(
    r"^\|\s*(S\d+)\s*\|\s*([\d.]+)\s*[–—-]\s*([\d.]+)\s*\|\s*([^|]*)\|\s*([^|]*)\|",
    re.M)


def parse_cutlist(text):
    """MV-22-style rows: | S03 | 14.72–19.72 | t1 | L02–L03 | ... |
    Also MV-23-style (Sc|Out window|Take|Parts) and MV-17-style
    (S|Song span|Lines|Ships s01_t1 [..]) where take/lines columns
    move; singing = lines column names lyric lines (L\\d) or, when no
    L-column exists, assumed singing unless marked instrumental/intro.
    Returns list of dicts; empty list = unparseable, caller must say so.
    """
    scenes = []
    for m in SCENE_RE.finditer(text):
        scene, start, end, col3, col4 = (m.group(1), float(m.group(2)),
                                         float(m.group(3)),
                                         m.group(4).strip(), m.group(5).strip())
        if end <= start:
            continue
        take_m = re.search(r"\b(t\d+)\b", col3) or re.search(r"s\d+_(t\d+)", col4)
        lines = col4
        both = col3 + " " + col4
        instrumental = bool(re.search(
            r"instrumental|wordless|\bintro\b|\boutro\b", both, re.I)) \
            and not re.search(r"L\d", both)
        scenes.append({"scene": scene, "start": start, "end": end,
                       "take": take_m.group(1) if take_m else "t1",
                       "lines": lines, "singing": not instrumental})
    if not scenes:
        # MV-24 slot table: | 1 | S01 | 0-254 | 0.00-10.58 | s01_t1 | cover |
        for line in text.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 6:
                continue
            sm = next((c for c in cells if re.fullmatch(r"S\d+", c)), None)
            tm = next((re.fullmatch(r"([\d.]+)\s*[\u2013\u2014-]\s*([\d.]+)", c)
                       for c in cells
                       if re.fullmatch(r"[\d.]+\s*[\u2013\u2014-]\s*[\d.]+", c)
                       and "." in c), None)
            if not sm or not tm:
                continue
            row = " ".join(cells)
            take_m = re.search(r"s\d+_(t\d+)", row) or re.search(r"\b(t\d+)\b", row)
            singing = bool(re.search(r"SINGING|lips|L\d", row)) and \
                not re.fullmatch(r".*\bcover\b.*", row, re.I) or \
                "SINGING" in row
            scenes.append({"scene": sm, "start": float(tm.group(1)),
                           "end": float(tm.group(2)),
                           "take": take_m.group(1) if take_m else "t1",
                           "lines": cells[-2] if len(cells) > 2 else "",
                           "singing": bool(singing)})
    if not scenes:
        # MV-19 segment headings + chunk song ranges:
        # ## S01 ... / - c0: take mv19_s01_t1.mp4 src .. -> song 0.00-1.98s
        cur = None
        for line in text.splitlines():
            hm = re.match(r"##\s+(S\d+)\b", line)
            if hm:
                cur = {"scene": hm.group(1), "start": None, "end": None,
                       "take": "t1", "lines": "", "singing": True}
                scenes.append(cur)
                continue
            if cur is None:
                continue
            tm = re.search(r"take\s+\S*s\d+_(t\d+)\.mp4", line)
            if tm:
                cur["take"] = tm.group(1)
            sm2 = re.search(r"song\s+([\d.]+)[\u2013\u2014-]([\d.]+)s", line)
            if sm2:
                a, b = float(sm2.group(1)), float(sm2.group(2))
                cur["start"] = a if cur["start"] is None else min(cur["start"], a)
                cur["end"] = b if cur["end"] is None else max(cur["end"], b)
        scenes = [s for s in scenes if s["start"] is not None
                  and s["end"] > s["start"]]
    # de-dupe repeated tables, keep first, sort by start
    seen, out = set(), []
    for s in sorted(scenes, key=lambda x: x["start"]):
        if s["scene"] not in seen:
            seen.add(s["scene"]); out.append(s)
    return out


def hf_tree(project_name, cache=None):
    if cache and Path(cache).exists():
        return json.loads(Path(cache).read_text())
    url = (f"{HF}/tree/main/musicvideo/{project_name}?recursive=true"
           f"&cb={int(time.time())}")  # proxy caches an HTML error page
    # curl, not urllib: urllib breaks through this shard's proxy
    for attempt in range(10):  # proxy intermittently returns HTML/empty
        r = subprocess.run(["curl", "-fsSL", "-A", "Mozilla/5.0", "-H", "Accept: application/json", "--max-time", "120", url + f"&a={attempt}{int(time.time())}"],
                           capture_output=True, text=True,
                           stdin=subprocess.DEVNULL)
        try:
            data = json.loads(r.stdout)
            paths = [x["path"] for x in data if x["path"].endswith(".mp4")]
            if cache:
                Path(cache).write_text(json.dumps(paths))
            return paths
        except (ValueError, TypeError, KeyError):
            time.sleep(5 * (attempt + 1))
            if attempt == 9:
                if cache and Path(cache).exists():
                    print(f"HF tree API flaky; using cached tree {cache}",
                          flush=True)
                    return json.loads(Path(cache).read_text())
                raise SystemExit(f"HF tree failed for {project_name}: "
                                 f"rc={r.returncode} out={r.stdout[:120]!r} "
                                 f"err={r.stderr[:200]!r}")


def pick_master(paths):
    masters = [p for p in paths if "/masters/" in p
               and "subs" not in p and "chat" not in p]
    return sorted(masters)[0] if masters else None


def pick_take(paths, scene, take):
    n = int(scene[1:])
    pats = [re.compile(rf"s0?{n}_{take}\.mp4$", re.I),
            re.compile(rf"s0?{n}_t1\.mp4$", re.I)]
    takes = [p for p in paths if "/takes/" in p]
    for pat in pats:
        hit = [p for p in takes if pat.search(p)]
        if hit:
            return sorted(hit)[0]
    return None


def download(path, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.stat().st_size > 100_000:
        return dst
    print(f"  download {path}", flush=True)
    r = subprocess.run(["curl", "-fsSL", "-A", "Mozilla/5.0", "--retry", "3", "--max-time", "600", "-o",
                    str(dst) + ".part", CDN + path],
                   stdin=subprocess.DEVNULL)
    if r.returncode != 0 or not Path(str(dst) + ".part").exists() \
            or Path(str(dst) + ".part").stat().st_size <= 100_000:
        # a listed-but-absent alternate take is NO-MEDIA for that
        # take, not a whole-video crash (MV-22 splice run 2026-12-26)
        print(f"  download FAILED rc={r.returncode} {path}", flush=True)
        Path(str(dst) + ".part").unlink(missing_ok=True)
        return dst  # caller checks exists()/size
    Path(str(dst) + ".part").rename(dst)
    return dst


def run_scene(project, scene, master, take_path, work, song_words):
    out_dir = work / scene["scene"]
    clip = work / "clips" / f"{project.name}_{scene['scene']}_fa.mp4"
    # resume: a prior PASS for this scene+take is reused, so rerunning
    # the whole video after fixing refusals does not redo every scene
    prev_log = out_dir / "run.log"
    if clip.exists() and prev_log.exists() and not os.environ.get("WHOLE_NO_CACHE"):
        log = prev_log.read_text()
        if "HARD-GATE PASS" in log and "REJECTED" not in log and \
                (take_path.name in log or "take=" not in log):
            syl = re.search(r"syllables anchored: (\d+)", log)
            return {"verdict": "PASS", "reason": "cached HARD-GATE PASS (resume)",
                    "syllables": int(syl.group(1)) if syl else 0,
                    "bad": "0/0",
                    "mouth": "INCONCLUSIVE" if "INCONCLUSIVE" in log else "usable",
                    "phoneme": (re.search(r"PHONEME-GATE .*", log).group(0)
                                if re.search(r"PHONEME-GATE .*", log) else "-"),
                    "clip": str(clip), "contact": str(clip) + ".contact.jpg"}
    clip.parent.mkdir(parents=True, exist_ok=True)
    # syllable_sync needs faster-whisper+onnxruntime: repo venv wins
    py = os.environ.get("WUBU_PYTHON") or next(
        (str(c) for c in (HERE / "../../venv/bin/python",
                          HERE / "venv/bin/python") if c.exists()),
        sys.executable)
    cmd = [py, str(HERE / "syllable_sync.py"),
           "--take", str(take_path), "--master", str(master),
           "--song-start", str(scene["start"]), "--song-end", str(scene["end"]),
           "--out-dir", str(out_dir), "--render", str(clip),
           "--aligner", "fa", "--skip-rejected-render"]
    # take ASR text only locates the rendition; cache it per take
    # so whole-video reruns do not re-Whisper every scene
    tw_cache = out_dir / f"take_words_{take_path.stem}.json"
    if tw_cache.exists():
        cmd += ["--take-words", str(tw_cache)]
    if song_words:
        cmd += ["--song-words", str(song_words)]
    lyrics = project / "LYRIC_TIMELINE.md"
    if lyrics.exists() and re.search(r"L\d", scene.get("lines", "")):
        cmd += ["--lyrics", str(lyrics),
                "--lyric-lines", scene["lines"]]
    r = subprocess.run(cmd, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL)
    (out_dir / "run.log").write_text(f"take={take_path.name}\n" + r.stdout + "\n" + r.stderr)
    # cache ASR words only: take_words.json in FA mode holds FA
    # spans, and feeding those back as ASR poisoned the rendition
    # crop (MV-22 S09 spans shifted 160-360ms, 2026-12-26)
    if (out_dir / "take_asr_words.json").exists() and not tw_cache.exists():
        tw_cache.write_text((out_dir / "take_asr_words.json").read_text())
    log = r.stdout + r.stderr
    syl = re.search(r"syllables anchored: (\d+)", log)
    bad = re.search(r"BAD-SYLLABLE (\d+).*?BAD-GAP (\d+)", log, re.S)
    verdict = "PASS" if r.returncode == 0 else "REJECTED"
    reason = ""
    if verdict == "REJECTED":
        m = re.search(r"REJECTED:.*", log)
        reason = (m.group(0)[:160] if m else
                  f"exit {r.returncode}: " + log.strip().splitlines()[-1][:160]
                  if log.strip() else f"exit {r.returncode}")
    mouth = ("INCONCLUSIVE" if "INCONCLUSIVE" in log else
             "usable" if "mouth signal usable" in log else "n/a")
    pg = re.search(r"PHONEME-GATE .*", log)
    # impossibility certificate from C11 solver: minimum nucleus
    # error any in-band warp can achieve on this take
    cert = None
    try:
        cert = json.loads((out_dir / "gate.json").read_text()).get(
            "nucleus_min_possible_ms")
    except Exception:
        pass
    if verdict == "REJECTED" and cert is not None and cert > 150:
        reason += (f" [TAKE PROVEN IMPOSSIBLE: nucleus_min_possible "
                   f"{cert:.0f}ms > 150ms in-band; route=alternate "
                   f"take or coverage]")
    return {"verdict": verdict, "reason": reason, "cert": cert,
            "syllables": int(syl.group(1)) if syl else 0,
            "bad": f"{bad.group(1)}/{bad.group(2)}" if bad else "?",
            "mouth": mouth, "phoneme": pg.group(0) if pg else "-",
            "clip": str(clip) if verdict == "PASS" else "",
            "contact": str(clip) + ".contact.jpg"}


def fix_project(project, work, out_mp4, scenes_csv=None, strict=True,
                coverage=False):
    project, work = Path(project), Path(work)
    work.mkdir(parents=True, exist_ok=True)
    if scenes_csv:
        scenes = []
        for row in csv.DictReader(open(scenes_csv)):
            scenes.append({"scene": row["scene"], "start": float(row["start_s"]),
                           "end": float(row["end_s"]), "take": row.get("take_file", ""),
                           "lines": "", "singing": row.get("singing", "1") == "1"})
    else:
        cut = project / "CUTLIST.md"
        scenes = parse_cutlist(cut.read_text()) if cut.exists() else []
    if not scenes:
        print(f"{project.name}: NO SCENES PARSED from CUTLIST.md -- "
              f"supply --scenes-csv; refusing to guess", file=sys.stderr)
        return 1, None
    paths = hf_tree(project.name, work / 'hf_tree_cache.json')
    master_rel = pick_master(paths)
    if not master_rel:
        print(f"{project.name}: no master on HF", file=sys.stderr)
        return 1, None
    master = download(master_rel, work / "media" / Path(master_rel).name)
    song_words = project / "SONG_WORDS.json"
    song_words = song_words if song_words.exists() else None
    rows, asm = [], []
    for s in scenes:
        base = {"scene": s["scene"], "window": f"{s['start']:.2f}-{s['end']:.2f}",
                "lines": s["lines"], "syllables": 0, "bad": "-",
                "mouth": "-", "phoneme": "-", "reason": "", "clip": ""}
        if not s["singing"]:
            rows.append({**base, "verdict": "INSTRUMENTAL"})
            asm.append((s["scene"], s["start"], s["end"], ""))
            continue
        if scenes_csv and s["take"]:
            take_path = Path(s["take"])
            if not take_path.is_absolute():
                take_path = work / "media" / take_path
            take_rel = take_path.name if take_path.exists() else None
        else:
            take_rel = pick_take(paths, s["scene"], s["take"])
            take_path = (download(take_rel, work / "media" / Path(take_rel).name)
                         if take_rel else None)
        if not take_rel or not take_path.exists():
            rows.append({**base, "verdict": "NO-MEDIA",
                         "reason": "no take on HF for scene/take"})
            asm.append((s["scene"], s["start"], s["end"], ""))
            continue
        print(f"[{project.name} {s['scene']}] {s['start']:.2f}-{s['end']:.2f} "
              f"{Path(take_rel).name}", flush=True)
        res = run_scene(project, s, master, take_path, work, song_words)
        if res["verdict"] == "REJECTED" and not scenes_csv:
            # alternate takes on HF are part of the whole-video fix:
            # a refused cutlist take retries every other take of the
            # scene before the scene is left at master timing
            n = int(s["scene"][1:])
            alts = sorted({p for p in paths if "/takes/" in p
                           and re.search(rf"s0?{n}_t\d+\.mp4$", p, re.I)}
                          - {take_rel})
            for alt in alts:
                print(f"  retry alternate take {Path(alt).name}", flush=True)
                alt_path = download(alt, work / "media" / Path(alt).name)
                # move refused log aside so cache/log do not mix takes
                (work / s["scene"] / "run.log").rename(
                    work / s["scene"] / f"run-{Path(take_rel).stem}.log")
                res2 = run_scene(project, s, master, alt_path, work,
                                 song_words)
                if res2["verdict"] == "PASS":
                    res2["reason"] = f"alternate take {Path(alt).name}"
                    res = res2
                    break
                # keep the BEST alternate (fewest BAD) as the named
                # rejection: middle/end scenes must not keep the
                # worst take just because it was listed first
                def bad_n(r):
                    # best take = lowest nucleus+p90 gate error,
                    # not BAD count (solver makes BAD 0/0 while
                    # nucleus differs by hundreds of ms)
                    m = re.search(r"p90=(\d+)ms nucleus_max=(\d+)ms",
                                  r.get("phoneme", ""))
                    try:
                        a, b = r["bad"].split("/")
                        bad = int(a) + int(b)
                    except (ValueError, AttributeError):
                        bad = 99
                    return (bad * 10000 + (int(m.group(1)) + int(m.group(2)))
                            if m else bad * 10000 + 9999)
                if bad_n(res2) < bad_n(res):
                    res2["reason"] = (f"alternate take {Path(alt).name} "
                                      f"(best of takes): " + res2["reason"])
                    res = res2
        rows.append({**base, **res})
        print(f"  -> {res['verdict']} syl={res['syllables']} bad={res['bad']} "
              f"mouth={res['mouth']} {res['reason']}", flush=True)
        # assembly CSV tiles the WHOLE timeline: PASS (hard-gate)
        # clip substituted ONLY; REJECTED/instrumental = blank clip
        # = master span, never substituted (assemble_mv
        # refuses gaps, by design -- a partial CSV is partial shipping)
        clip_use = res["clip"] if res["verdict"] == "PASS" else ""
        if coverage and res["verdict"] == "REJECTED":
            # COVERAGE route (never PASS, never claimed synced):
            # proven-impossible / rejected singing scene is covered
            # by nearest instrumental master span time-morphed to
            # scene duration -- no wrong-lyric mouth on screen.
            inst = [x for x in scenes if not x["singing"]]
            if inst:
                src = min(inst, key=lambda x: abs(x["start"] - s["start"]))
                cov = work / "clips" / f"{project.name}_{s['scene']}_coverage.mp4"
                cov.parent.mkdir(parents=True, exist_ok=True)
                dur = s["end"] - s["start"]
                src_dur = src["end"] - src["start"]
                r = subprocess.run(
                    ["ffmpeg", "-y", "-v", "error", "-ss", str(src["start"]),
                     "-i", str(master), "-t", str(src_dur), "-an",
                     "-vf", f"setpts={dur/src_dur:.6f}*PTS,fps=48,"
                            f"scale=1280:720", "-t", str(dur),
                     str(cov)], capture_output=True, text=True,
                    stdin=subprocess.DEVNULL)
                if r.returncode == 0 and cov.exists():
                    clip_use = str(cov)
                    res["reason"] += (f" [COVERAGE: instrumental "
                                      f"{src['scene']} span, not synced, "
                                      f"not PASS]")
        asm.append((s["scene"], s["start"], s["end"], clip_use))
    # all-scene table: every scene, no exceptions
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    table = [f"# {project.name} whole-video forced-align table",
             "",
             f"Scenes total {len(rows)}; singing "
             f"{sum(1 for r in rows if r['verdict'] != 'INSTRUMENTAL')}; "
             + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())),
             "",
             "| Scene | Window | Lines | Verdict | Syllables | BAD syl/gap | Mouth | Phoneme gate | Reason |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        table.append(f"| {r['scene']} | {r['window']} | {r['lines']} | "
                     f"{r['verdict']} | {r['syllables']} | {r['bad']} | "
                     f"{r['mouth']} | {r.get('phoneme', '-')} | "
                     f"{r['reason']} |")
    # thirds: beginning/middle/end pass counts -- the fall-apart
    # detector (user 2026-12-26: beginning good, middle/end not).
    # A whole-video claim must show all three, not a total that
    # hides a dead final third.
    singing = [r for r in rows if r["verdict"] != "INSTRUMENTAL"]
    thirds = []
    for ti, name in enumerate(("beginning", "middle", "end")):
        part = singing[ti * len(singing) // 3:(ti + 1) * len(singing) // 3] \
            if singing else []
        thirds.append(f"{name} {sum(1 for r in part if r['verdict'] == 'PASS')}"
                      f"/{len(part)} PASS")
    table += ["", "Thirds (singing scenes in order): " + " · ".join(thirds)]
    print("Thirds: " + " · ".join(thirds), flush=True)
    table += ["", "HARD RULE (SAUCE/38): not synced proper = REJECTED. "
              "REJECTED/NO-MEDIA scenes keep master timing in the "
              "assembly, are NOT fixed, and are never substituted. "
              "Gate = splice map (SAUCE/39): per-phoneme FA error "
              "measured; mouth ROI advisory unless conclusive.",
              "Contact sheets: clips/*.contact.jpg per scene + full-MV "
              "contact next to the output. View ALL before delivery."]
    (work / "ALL_SCENES_TABLE.md").write_text("\n".join(table) + "\n")
    print("\n".join(table), flush=True)
    if out_mp4 and asm:
        scenes_csv_out = work / "assemble_scenes.csv"
        with open(scenes_csv_out, "w", newline="") as f:
            w = csv.writer(f); w.writerow(["scene", "start_s", "end_s", "clip"])
            w.writerows(asm)
        r = subprocess.run([sys.executable, str(HERE / "assemble_mv.py"),
                            "--master", str(master), "--scenes",
                            str(scenes_csv_out), "--out", str(out_mp4),
                            "--scratch", str(work / "asm-scratch")],
                           capture_output=True, text=True,
                           stdin=subprocess.DEVNULL)
        print(r.stdout[-2000:], r.stderr[-2000:], flush=True)
        if r.returncode != 0:
            return 1, rows
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(out_mp4),
                        "-vf", "fps=1/6,scale=320:180,tile=6x5",
                        "-frames:v", "1", str(out_mp4) + ".contact.jpg"],
                       stdin=subprocess.DEVNULL)
    refused = counts.get("REJECTED", 0) + counts.get("NO-MEDIA", 0)
    return (4 if strict and refused else 0), rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--project", help="projects/MV-XX_name")
    ap.add_argument("--all", help="projects dir: batch every MV-* with CUTLIST")
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", help="full MV output mp4 (single project)")
    ap.add_argument("--scenes-csv")
    ap.add_argument("--strict", action="store_true", default=True,
                    help="exit 4 if any singing scene REJECTED/no-media "
                         "(DEFAULT, hard rule SAUCE/38)")
    ap.add_argument("--coverage", action="store_true",
                    help="cover REJECTED singing scenes with nearest "
                         "instrumental span (labelled COVERAGE, "
                         "never PASS/synced)")
    ap.add_argument("--no-strict", dest="strict", action="store_false",
                    help="legacy escape hatch: exit 0 despite REJECTED "
                         "scenes. Never ship an MV from this")
    a = ap.parse_args()
    if a.all:
        rc = 0
        for p in sorted(Path(a.all).glob("MV-*")):
            if not (p / "CUTLIST.md").exists():
                continue
            out = Path(a.work) / f"{p.name}_FULL_whole.mp4"
            r, _ = fix_project(p, Path(a.work) / p.name, out,
                               strict=a.strict, coverage=a.coverage)
            print(f"== {p.name}: exit {r}", flush=True)
            rc = rc or r
        return rc
    if not a.project:
        ap.error("--project or --all required")
    r, _ = fix_project(a.project, a.work, a.out, a.scenes_csv, a.strict,
                       coverage=a.coverage)
    return r


if __name__ == "__main__":
    sys.exit(main())
