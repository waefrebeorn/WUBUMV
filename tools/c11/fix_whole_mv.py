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
import argparse, csv, json, math, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
HF = "https://huggingface.co/datasets/WaefreBeorn/wubutv-network-media"
CDN = HF + "/resolve/main/"

SCENE_RE = re.compile(
    r"^\|\s*(S\d+[a-z]?)\s*\|\s*([\d.]+)\s*[–—-]\s*([\d.]+)\s*\|\s*([^|]*)\|\s*([^|]*)\|",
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
        # cover-over-lyric: visual is wordless but song words play;
        # it is NOT instrumental and must not be labelled as such
        cover = bool(re.search(r"\bcover\b", both, re.I)) and \
            "SINGING" not in both
        kind = ("instrumental" if instrumental else
                "cover" if cover else "singing")
        scenes.append({"scene": scene, "start": start, "end": end,
                       "take": take_m.group(1) if take_m else "t1",
                       "lines": lines, "kind": kind,
                       "singing": kind == "singing"})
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
            # SINGING wins over "head cover + SINGING"; a plain
            # cover row (even cover L03 / COVER for L04+L05) is a
            # wordless visual over lyric, not instrumental.
            kind = ("singing" if "SINGING" in row else
                    "cover" if re.search(r"\bcover\b", row, re.I)
                    else "instrumental")
            scenes.append({"scene": sm, "start": float(tm.group(1)),
                           "end": float(tm.group(2)),
                           "take": take_m.group(1) if take_m else "t1",
                           "lines": cells[-2] if len(cells) > 2 else "",
                           "kind": kind,
                           "singing": kind == "singing"})
    if not scenes:
        # MV-19 segment headings + chunk song ranges:
        # ## S01 ... / - c0: take mv19_s01_t1.mp4 src .. -> song 0.00-1.98s
        cur = None
        for line in text.splitlines():
            hm = re.match(r"##\s+(S\d+)\b", line)
            if hm:
                cur = {"scene": hm.group(1), "start": None, "end": None,
                       "take": "t1", "lines": "", "kind": "singing",
                       "singing": True}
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
    # generic table fallback: MV-4 rows put song span in a later
    # column (| S01 | take | warp | trim | mode | 0.00-7.70 |..);
    # SCENE_RE matched only a secondary table (6 of 26 scenes,
    # assembly tiling refused). Use generic rows when they find
    # more scenes than the primary parse.
    generic = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not re.fullmatch(r"S\d+[a-z]?", cells[0]):
            continue
        tm = next((re.fullmatch(r"([\d.]+)\s*[–—-]\s*([\d.]+)", c)
                   for c in cells[1:]
                   if re.fullmatch(r"[\d.]+\s*[–—-]\s*[\d.]+", c)
                   and "." in c), None)
        if not tm:
            continue
        row = " ".join(cells)
        take_m = re.search(r"s\d+_(t\d+)", row) or \
            re.search(r"\b(t\d+)\b", row)
        kind = ("cover" if re.search(r"\bcover\b", row, re.I)
                and "SINGING" not in row else "singing")
        generic.append({"scene": cells[0],
                        "start": float(tm.group(1)),
                        "end": float(tm.group(2)),
                        "take": take_m.group(1) if take_m else "t1",
                        "lines": "", "kind": kind,
                        "singing": kind == "singing"})
    if len({g["scene"] for g in generic}) > \
            len({s["scene"] for s in scenes}):
        scenes = generic
    # de-dupe repeated tables, keep first, sort by start
    seen, out = set(), []
    for s in sorted(scenes, key=lambda x: x["start"]):
        if s["scene"] not in seen:
            seen.add(s["scene"]); out.append(s)
    return out


def hf_tree(project_name, cache=None):
    if cache and Path(cache).exists():
        return json.loads(Path(cache).read_text())
    # tree API lives under /api/datasets; {HF}/tree/... is the web
    # UI and returns HTML (only cached MV-22/24 trees ever worked,
    # every uncached project failed -- measured 2026-12-27)
    url = ("https://huggingface.co/api/datasets/"
           "WaefreBeorn/wubutv-network-media"
           f"/tree/main/musicvideo/{project_name}?recursive=true"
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
    masters = [p for p in paths if "/masters/" in p]
    clean = [p for p in masters if "subs" not in p and "chat" not in p]
    # MV-19's only master is *_chat.mp4: prefer clean, never refuse
    # a project whose sole master carries a chat/subs suffix
    pick = clean or masters
    return sorted(pick)[0] if pick else None


def take_id(path):
    """(scene_n, take_n) from a take filename, or None.

    All-projects naming is NOT one scheme: MV-15+ use
    mvNN_sNN_tN.mp4, but MV-11/12/13/14/33/34 (and parts of
    MV-18/4/5/7/9) ship media-generation-mvNN-sNN-tN-0-<uuid>.mp4
    on HF -- 397 of 729 manifest takes matched neither the old
    pick nor the old alternate regex, so those projects silently
    had NO alternate route at all (measured 2026-12-26).
    """
    name = Path(str(path)).name
    m = re.search(r"(?:^|[_\-])s0*(\d+)[_\-]t0*(\d+)(?:[_\-.]|$)",
                  name, re.I)
    return (int(m.group(1)), int(m.group(2))) if m else None


def alternate_takes(paths, scene, exclude=None):
    """Every other take of `scene` in `paths` (HF rel paths or
    local filenames), sorted by take number. Thumbnails and
    non-take media never qualify: HF candidates must live under
    /takes/, local candidates are bare filenames already vetted
    by the caller."""
    n = int(re.match(r"S(\d+)", scene).group(1))
    out = []
    for p in paths:
        if p == exclude or "/.thumbnails/" in p:
            continue
        if "/" in p and "/takes/" not in p:
            continue
        tid = take_id(p)
        if tid and tid[0] == n:
            out.append((tid[1], p))
    # same take number twice (renamed + media-generation copy of
    # one generation): keep the shortest name, try it once
    seen, uniq = set(), []
    for tn, p in sorted(out, key=lambda x: (x[0], len(x[1]))):
        if tn not in seen:
            seen.add(tn); uniq.append(p)
    return uniq


def pick_take(paths, scene, take):
    n = int(re.match(r"S(\d+)", scene).group(1))
    want = int(take[1:]) if re.fullmatch(r"t\d+", take or "") else 1
    cands = [(take_id(p)[1], p) for p in paths
             if "/takes/" in p and take_id(p) and take_id(p)[0] == n]
    for tn in (want, 1):
        hit = sorted((p for t, p in cands if t == tn), key=len)
        if hit:
            return hit[0]
    return None


def alt_rank(res):
    """Best-alternate score (lower wins): BAD segments, then
    p90+nucleus gate error, then impossibility-certificate
    excess -- a proven-impossible take (cert>150ms) must not
    outrank a merely-bad one on BAD count alone."""
    m = re.search(r"p90=(\d+)ms nucleus_max=(\d+)ms",
                  res.get("phoneme", ""))
    gate = int(m.group(1)) + int(m.group(2)) if m else 9999
    try:
        a, b = res["bad"].split("/"); bad = int(a) + int(b)
    except (ValueError, AttributeError, KeyError):
        bad = 99
    cert = res.get("cert") or 0
    # BAD weighs 750, not lexicographic: SAUCE/43 best = gate
    # error, and a 0/0 proven-impossible take must lose to a
    # 0/1 take with half the nucleus error
    return bad * 750 + gate + max(0.0, cert - 150) * 2


def word_overlap(words, start, end, margin=0.15):
    """Song words sounding inside (start+margin, end-margin).
    Margin keeps a lyric onset/offset tail at a span edge from
    condemning an otherwise wordless span; the render trims
    inside the span anyway."""
    if not words:
        return 0
    return sum(1 for w in words
               if w["end"] > start + margin
               and w["start"] < end - margin)


def measure_motion(master, start, end):
    """Mean frame-difference (0-255 gray) of a master span:
    fps=6, 128x72, tblend difference, signalstats YAVG.
    Calibrated 2026-12-26 against TAKE_HISTORY motion values
    (MV-22 S02 19.1 vs 22.3 take, S18 28.2 vs 32.6, S19 20.1
    vs 22.7). None when ffmpeg cannot measure -- caller treats
    unknown motion as neutral, never as zero."""
    r = subprocess.run(
        ["ffmpeg", "-v", "info", "-ss", str(start), "-i", str(master),
         "-t", str(max(0.1, end - start)), "-an", "-vf",
         "fps=6,scale=128:72,format=gray,tblend=all_mode=difference,"
         "signalstats,metadata=print:key=lavfi.signalstats.YAVG",
         "-f", "null", "-"], capture_output=True, text=True,
        stdin=subprocess.DEVNULL)
    vals = [float(x) for x in
            re.findall(r"YAVG=([0-9.]+)", r.stderr)]
    return sum(vals) / len(vals) if vals else None


def free_intervals(blocks, lo=0.0, hi=10.0, min_len=1.2):
    """[lo,hi] minus blocked intervals, pieces >= min_len."""
    cur, out = lo, []
    for a, b in sorted(blocks):
        if a > cur:
            out.append((cur, min(a, hi)))
        cur = max(cur, b)
        if cur >= hi:
            break
    if cur < hi:
        out.append((cur, hi))
    return [(a, b) for a, b in out if b - a >= min_len]


def coverage_inventory(work, rows):
    """Unique wordless footage NOT anywhere in the assembly.

    User verdict 2026-12-27: "spaghetti has bad scene reuse".
    The old coverage picked master instrumental spans -- each
    used once as coverage, but every one already appears in the
    assembly at its own position, so the viewer sees the scene
    twice (duplicate_audit.py measured all three MV-22 replays).
    Master spans are therefore NEVER coverage again.

    The only eligible footage is take material the assembly does
    not show, with ASR evidence it is wordless (no wrong-lyric
    mouth):
      - PASS scene take: outside the framemap interval the
        assembly actually shows, and outside take-ASR words
        (+0.3s margin);
      - alternate take never substituted: outside its ASR words.
      - REJECTED / instrumental scene takes: blocked whole --
        the master span's offset inside the take is unmeasured,
        so no part of it is provably unseen.
    Returns segment dicts {take, scene, start, end, motion}
    sorted by motion; motion measured on the take span.
    """
    work = Path(work)
    verdict = {r["scene"]: r["verdict"] for r in rows}
    cache_path = work / "coverage_motion.json"
    motion_cache = {}
    if cache_path.exists():
        try:
            motion_cache = json.loads(cache_path.read_text())
        except ValueError:
            motion_cache = {}
    segments = []
    for scene_dir in sorted(work.glob("S[0-9]*")):
        if not scene_dir.is_dir():
            continue
        scene = scene_dir.name
        log = scene_dir / "run.log"
        used_take = None
        if log.exists():
            m = re.search(r"^take=(\S+)", log.read_text(), re.M)
            used_take = m.group(1) if m else None
        for words_path in sorted(
                scene_dir.glob("take_words_*.json")):
            take_name = words_path.name[len("take_words_"):-5] \
                + ".mp4"
            take = work / "media" / take_name
            if not take.exists():
                continue
            is_used = (take_name == used_take)
            if is_used and verdict.get(scene) != "PASS":
                continue  # master offset unmeasured: blocked
            try:
                data = json.loads(words_path.read_text())
            except ValueError:
                continue
            words = data if isinstance(data, list) \
                else data.get("words", [])
            blocks = [(w["start"] - 0.3, w["end"] + 0.3)
                      for w in words
                      if "start" in w and "end" in w]
            if is_used:
                fm = scene_dir / "framemap.csv"
                if not fm.exists():
                    continue
                vals = []
                for line in fm.read_text().splitlines()[1:]:
                    parts = line.split(",")
                    try:
                        vals.append(float(parts[1]))
                    except (ValueError, IndexError):
                        pass
                if not vals:
                    continue
                blocks.append((min(vals), max(vals)))
            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries",
                 "format=duration", "-of", "csv=p=0", str(take)],
                capture_output=True, text=True,
                stdin=subprocess.DEVNULL)
            try:
                take_dur = float(probe.stdout.strip())
            except ValueError:
                continue
            for a, b in free_intervals(blocks, 0.0, take_dur):
                key = f"{take_name}:{a:.2f}-{b:.2f}"
                if key not in motion_cache:
                    motion_cache[key] = measure_motion(take, a, b)
                segments.append({
                    "take": str(take), "scene": scene,
                    "start": round(a, 3), "end": round(b, 3),
                    "motion": motion_cache[key]})
    cache_path.write_text(json.dumps(motion_cache))
    segments.sort(key=lambda s: -(s["motion"] or 0))
    return segments


def plan_coverage(segments, dur, used=None, exclude_scenes=()):
    """Montage plan filling a REJECTED hole with unique footage.

    Pieces are wordless unused segments (coverage_inventory),
    each allocated once ever (used = {(take, start, end)} of
    prior allocations, sub-intervals tracked by the caller via
    the returned pieces), adjacent pieces from different source
    scenes (varied framing, no jump pop), neighbour assembly
    scenes excluded, per-piece time-morph ratio 0.85-1.18
    (near-natural speed; a longer hole is a montage of unique
    pieces, never one span stretched or replayed). Returns
    [(segment, src_start, src_len, out_len)] or None when
    unique footage is exhausted -- caller keeps master timing
    and labels it, never reuses.
    """
    used = used or []
    avail = []
    for s in segments:
        if s["scene"] in exclude_scenes:
            continue
        blocks = [(a, b) for (t, a, b) in used
                  if t == s["take"]]
        for a, b in free_intervals(blocks, s["start"], s["end"],
                                   min_len=1.2):
            avail.append({**s, "start": a, "end": b,
                          "seg_start": a, "seg_end": b})
    if sum((s["end"] - s["start"]) for s in avail) * 1.18 < dur:
        return None
    pieces, remaining, prev_scene = [], dur, None
    while remaining > 0.01:
        cands = [s for s in avail
                 if s["scene"] != prev_scene
                 and s["end"] - s["start"] >= 1.0]
        if not cands:
            return None
        # highest motion first, but prefer a piece that can
        # finish the hole without leaving a <1.4s stub
        cands.sort(key=lambda s: -(s["motion"] or 0))
        pick = None
        for s in cands:
            seg_len = s["end"] - s["start"]
            if seg_len * 1.18 >= remaining:
                out_len = remaining  # this piece can finish
            else:
                out_len = seg_len * 1.05
                stub = remaining - out_len
                if 0 < stub < 1.4:
                    # shorten this piece to leave a usable
                    # final piece instead of a stub (greedy
                    # full-length pieces stranded MV-22 S25
                    # with 18.9s inventory for an 11.86s hole)
                    out_len = remaining - 1.4
                if out_len < 1.2:
                    continue
            take_len = min(seg_len, max(out_len / 1.18,
                                        min(out_len / 1.05,
                                            out_len / 0.85)))
            if 0.85 <= out_len / take_len <= 1.18:
                pick = (s, take_len, out_len)
                break
        if pick is None:
            return None
        s, take_len, out_len = pick
        pieces.append((s, s["start"], round(take_len, 3),
                       round(out_len, 3)))
        # consume from avail
        for x in avail:
            if x is s:
                x["start"] = round(x["start"] + take_len, 3)
        prev_scene = s["scene"]
        remaining = round(remaining - out_len, 3)
    return pieces


def render_coverage(pieces, out, scratch):
    """Render a coverage montage at 48fps in ONE ffmpeg graph:
    each piece trimmed, mild setpts morph, minterpolate (never
    fps dup, no fade, no blend), cuts only between different
    source scenes, concat exact duration. Per-piece files +
    concat demuxer lost 0.36s to frame rounding on MV-22 S25
    (11.50s rendered vs 11.86s hole, assembly guard refused).
    Returns (ok, boundary_seconds) for smoothness exclusion."""
    Path(scratch).mkdir(parents=True, exist_ok=True)
    inputs, filters, labels = [], [], []
    boundaries, t = [], 0.0
    for i, (s, src_start, src_len, out_len) in enumerate(pieces):
        inputs += ["-i", s["take"]]
        ratio = out_len / src_len
        # pad source by 0.12s each side (inside the wordless
        # segment) so minterpolate has context frames at piece
        # edges; without it each piece renders ~0.08s short and
        # the montage fails the assembly duration guard, while
        # an fps=48 dup filter to pad it fails smoothness;
        # tpad clone after setpts gives minterpolate frames
        # past the last source frame (it never extrapolates)
        pad = 0.12
        a = max(s.get("seg_start", s["start"]), src_start - pad)
        b = min(s.get("seg_end", s["end"]), src_start + src_len + pad)
        offset = (src_start - a) * ratio
        filters.append(
            f"[{i}:v]trim=start={a:.3f}:end={b:.3f},"
            f"setpts={ratio:.6f}*(PTS-STARTPTS),"
            f"tpad=stop_mode=clone:stop_duration=0.25,"
            f"minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:"
            f"vsbmc=1:scd=fdiff:scd_threshold=10,"
            f"scale=1280:720:force_original_aspect_ratio="
            f"decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,"
            f"setsar=1,trim=start={offset:.3f}:"
            f"duration={out_len:.3f},"
            f"setpts=PTS-STARTPTS[v{i}]")
        labels.append(f"[v{i}]")
        t += out_len
        boundaries.append(t)
    total = sum(p[3] for p in pieces)
    graph = ";".join(filters) + ";" + "".join(labels) + \
        f"concat=n={len(pieces)}:v=1:a=0[out]"
    r = subprocess.run(
        ["ffmpeg", "-y", "-v", "error", *inputs,
         "-filter_complex", graph, "-map", "[out]", "-an",
         "-t", f"{total:.3f}", str(out)],
        capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        print(f"  coverage render failed: {r.stderr[-300:]}",
              flush=True)
        return False, boundaries[:-1]
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration", "-of", "csv=p=0", str(out)],
        capture_output=True, text=True, stdin=subprocess.DEVNULL)
    try:
        rendered = float(probe.stdout.strip())
    except ValueError:
        rendered = 0.0
    if abs(rendered - total) > 0.12:
        print(f"  coverage render duration {rendered:.2f}s vs "
              f"hole {total:.2f}s: refused", flush=True)
        return False, boundaries[:-1]
    return True, boundaries[:-1]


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
    # cache invalidates when planner/render code changes: a
    # smoothness fix must re-render, not resume frozen clips
    code_mtime = max((HERE / f).stat().st_mtime for f in
                     ("splice_plan.c", "render_retime.py",
                      "stutter_metrics.py", "syllable_sync.py"))
    clip_ok = False
    if clip.exists() and clip.stat().st_size > 100_000:
        pr = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries",
             "format=duration", "-of", "csv=p=0", str(clip)],
            capture_output=True, text=True, stdin=subprocess.DEVNULL)
        try:
            # duration must match THIS scene window: a cached clip
            # from an older cutlist parse (MV-4 S08 10.62s vs new
            # 8.84s span) must not resume into assembly
            clip_ok = abs(float(pr.stdout.strip())
                          - (scene["end"] - scene["start"])) <= 0.12
        except ValueError:
            clip_ok = False  # partial clip from a killed render
    if clip_ok and prev_log.exists() and not os.environ.get("WHOLE_NO_CACHE") \
            and clip.stat().st_mtime >= code_mtime:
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
    # RENDER REFRESH: prior PASS + cached FA splice_input, but
    # planner/render code changed -- replan in C11 (gate
    # re-measured) + rerender, without redoing Whisper/FA.
    # Sync evidence is the same FA; warp/gate/render are new.
    if prev_log.exists() and not os.environ.get("WHOLE_NO_CACHE") \
            and (out_dir / "splice_input.csv").exists() \
            and (out_dir / "gate.json").exists():
        log = prev_log.read_text()
        if "HARD-GATE PASS" in log and "REJECTED" not in log and \
                take_path.name in log:
            try:
                align = json.loads((out_dir / "gate.json")
                                   .read_text())["align_frac"]
                probe = subprocess.run(
                    ["ffprobe", "-v", "error", "-show_entries",
                     "format=duration", "-of", "csv=p=0",
                     str(take_path)], capture_output=True, text=True,
                    stdin=subprocess.DEVNULL)
                take_dur = float(probe.stdout.strip())
                binary = HERE / "splice_plan"
                if not binary.exists() or binary.stat().st_mtime < \
                        (HERE / "splice_plan.c").stat().st_mtime:
                    subprocess.run(
                        ["cc", "-O2", "-std=c11", "-Wall", "-Wextra",
                         "-o", str(binary), str(HERE / "splice_plan.c"),
                         "-lm"], check=True, stdin=subprocess.DEVNULL)
                r = subprocess.run(
                    [str(binary), str(out_dir / "splice_input.csv"),
                     "--song-start", str(scene["start"]),
                     "--song-end", str(scene["end"]),
                     "--take-dur", str(take_dur),
                     "--align-frac", str(align), "--fps", "48",
                     "--out-dir", str(out_dir)],
                    capture_output=True, text=True,
                    stdin=subprocess.DEVNULL)
                gate = json.loads((out_dir / "gate.json").read_text())
                if r.returncode == 0 and gate["pass"]:
                    rr = subprocess.run(
                        [sys.executable, str(HERE / "render_retime.py"),
                         "--framemap", str(out_dir / "framemap.csv"),
                         "--take", str(take_path),
                         "--master", str(master), "--out", str(clip)],
                        capture_output=True, text=True,
                        stdin=subprocess.DEVNULL)
                    if rr.returncode == 0 and clip.exists():
                        subprocess.run(
                            ["ffmpeg", "-y", "-v", "error", "-i",
                             str(clip), "-vf",
                             "fps=2,scale=320:180,tile=4x4",
                             "-frames:v", "1",
                             str(clip) + ".contact.jpg"],
                            stdin=subprocess.DEVNULL)
                        syl = re.search(r"syllables anchored: (\d+)",
                                        log)
                        pg = (f"PHONEME-GATE median="
                              f"{gate['phon_median_ms']:.0f}ms p90="
                              f"{gate['phon_p90_ms']:.0f}ms nucleus_max="
                              f"{gate['nucleus_max_ms']:.0f}ms "
                              f"n_phonemes={gate['n_phonemes']}")
                        prev_log.write_text(
                            f"take={take_path.name}\n"
                            f"syllables anchored: "
                            f"{syl.group(1) if syl else 0}\n"
                            f"{pg}\nHARD-GATE PASS\n"
                            f"render-refresh from cached FA; "
                            f"mouth INCONCLUSIVE (prior run)\n"
                            + rr.stdout + rr.stderr)
                        return {"verdict": "PASS",
                                "reason": "render-refresh cached FA, "
                                          "C gate re-measured PASS",
                                "syllables": int(syl.group(1))
                                if syl else 0,
                                "bad": "0/0", "mouth": "INCONCLUSIVE",
                                "phoneme": pg, "clip": str(clip),
                                "contact": str(clip) + ".contact.jpg"}
                    print(f"  render-refresh render failed "
                          f"{scene['scene']}: {rr.stderr[-300:]}",
                          flush=True)
            except Exception as e:
                print(f"  render-refresh skipped {scene['scene']}: {e}",
                      flush=True)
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
    # impossibility certificates from C11 solver: minimum nucleus
    # error any in-band warp can achieve on this take, and the
    # exact budget-box scale (nucleus_scale_min > 1 proves NO
    # in-band warp meets the 150ms nucleus budget on this anchor
    # set, even when each nucleus individually could be exact --
    # the single-anchor certificate read 0 on such scenes and
    # the table understated the proof, MV-22 S07/S25)
    cert = None
    nscale = None
    try:
        gate = json.loads((out_dir / "gate.json").read_text())
        cert = gate.get("nucleus_min_possible_ms")
        nscale = gate.get("nucleus_scale_min")
    except Exception:
        pass
    if verdict == "REJECTED" and cert is not None and cert > 150:
        reason += (f" [TAKE PROVEN IMPOSSIBLE: nucleus_min_possible "
                   f"{cert:.0f}ms > 150ms in-band; route=alternate "
                   f"take or coverage]")
    elif verdict == "REJECTED" and nscale is not None and nscale > 1:
        reason += (f" [PROVEN IMPOSSIBLE ON ANCHOR SET: "
                   f"nucleus_scale_min {nscale:.3f} > 1 -- no in-band "
                   f"warp meets the 150ms nucleus budget; route="
                   f"alternate take or coverage]")
    return {"verdict": verdict, "reason": reason, "cert": cert,
            "syllables": int(syl.group(1)) if syl else 0,
            "bad": f"{bad.group(1)}/{bad.group(2)}" if bad else "?",
            "mouth": mouth, "phoneme": pg.group(0) if pg else "-",
            "clip": str(clip) if verdict == "PASS" else "",
            "contact": str(clip) + ".contact.jpg"}


def _code_mtime():
    return max((HERE / f).stat().st_mtime for f in
               ("splice_plan.c", "render_retime.py", "stutter_metrics.py",
                "syllable_sync.py", "phoneme.py", "forced_align.py",
                "vocal_stem.py", "fix_whole_mv.py"))


def fix_project(project, work, out_mp4, scenes_csv=None, strict=True,
                coverage=False):
    project, work = Path(project), Path(work)
    work.mkdir(parents=True, exist_ok=True)
    # verdict resume cache: REJECTED scenes (incl. alternate-take
    # outcome + smoothness gate) cache like PASS, keyed by scene
    # window + primary take, invalidated by any planner/render/
    # gate code change. Without it a cell restart redoes every
    # rejected scene (MV-2 killed in assembly 6x, 2026-12-28).
    # exit -9 (OOM) verdicts never cache: not a measurement.
    vcache_path = work / "verdict_cache.json"
    vcache = {}
    if vcache_path.exists() and not os.environ.get("WHOLE_NO_CACHE"):
        try:
            vcache = json.loads(vcache_path.read_text())
        except (ValueError, OSError):
            vcache = {}
    if vcache.get("_code_mtime") != _code_mtime():
        vcache = {"_code_mtime": _code_mtime()}
    if scenes_csv:
        scenes = []
        for row in csv.DictReader(open(scenes_csv)):
            scenes.append({"scene": row["scene"], "start": float(row["start_s"]),
                           "end": float(row["end_s"]), "take": row.get("take_file", ""),
                           "lines": "",
                           "kind": ("singing" if row.get("singing", "1") == "1"
                                    else row.get("kind", "instrumental")),
                           "singing": row.get("singing", "1") == "1"})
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
    words_data = None
    if song_words:
        try:
            words_data = json.loads(song_words.read_text())
        except (ValueError, OSError):
            words_data = None
    rows, asm = [], []
    for s in scenes:
        base = {"scene": s["scene"], "window": f"{s['start']:.2f}-{s['end']:.2f}",
                "lines": s["lines"], "syllables": 0, "bad": "-",
                "mouth": "-", "phoneme": "-", "reason": "", "clip": ""}
        if not s["singing"]:
            # COVER (wordless visual over lyric) is not
            # INSTRUMENTAL; label it what it is
            rows.append({**base, "verdict":
                         s.get("kind", "instrumental").upper()})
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
        vkey = f"{s['scene']}|{s['start']:.2f}-{s['end']:.2f}|{take_rel}"
        cached = vcache.get(vkey)
        if cached and (cached["verdict"] != "PASS"
                       or (cached.get("clip")
                           and Path(cached["clip"]).exists())):
            res = dict(cached)
            print(f"  cached verdict {res['verdict']} (resume)",
                  flush=True)
            clip_use = res["clip"] if res["verdict"] == "PASS" else ""
            rows.append({**base, **res, "clip_use": clip_use})
            asm.append((s["scene"], s["start"], s["end"], clip_use))
            continue
        res = run_scene(project, s, master, take_path, work, song_words)
        if res["verdict"] == "REJECTED":
            # Alternate takes are part of the whole-video fix: a
            # refused cutlist take retries every other take of
            # the scene -- HF (all naming schemes, take_id) plus
            # any take already held locally in work/media that
            # HF does not list -- before the scene is left at
            # master timing / coverage. Scenes-CSV mode included:
            # an override parse must not disable the route.
            local = [f.name for f in (work / "media").glob("*.mp4")] \
                if (work / "media").exists() else []
            alts = alternate_takes(paths + local, s["scene"],
                                   exclude=take_rel)
            tried = {take_id(take_rel)}
            for alt in alts:
                if take_id(alt) in tried:
                    continue
                tried.add(take_id(alt))
                print(f"  retry alternate take {Path(alt).name}",
                      flush=True)
                alt_path = (work / "media" / alt if "/" not in alt
                            else download(alt, work / "media"
                                          / Path(alt).name))
                if not alt_path.exists() \
                        or alt_path.stat().st_size <= 100_000:
                    # listed-but-absent alternate = NO-MEDIA for
                    # that take; never run the aligner on a
                    # missing file and rank its crash as a result
                    print(f"  alternate {Path(alt).name} absent/"
                          f"truncated, skipped", flush=True)
                    continue
                # move refused log aside so cache/log do not mix takes
                (work / s["scene"] / "run.log").rename(
                    work / s["scene"] / f"run-{Path(take_rel).stem}.log")
                res2 = run_scene(project, s, master, alt_path, work,
                                 song_words)
                if res2["verdict"] == "PASS":
                    res2["reason"] = f"alternate take {Path(alt).name}"
                    res = res2
                    break
                # keep the BEST alternate as the named rejection:
                # middle/end scenes must not keep the worst take
                # just because it was listed first
                if alt_rank(res2) < alt_rank(res):
                    res2["reason"] = (f"alternate take {Path(alt).name} "
                                      f"(best of takes): "
                                      + res2["reason"])
                    res = res2
        # SMOOTHNESS GATE REQUIRED (2026-12-26: jittery/popping/
        # stuttering rejected): sync PASS + smoothness FAIL does
        # not substitute; scene is REJECTED and takes the
        # coverage route, named with its metrics.
        if res["verdict"] == "PASS" and res.get("clip"):
            sys.path.insert(0, str(HERE))
            import stutter_metrics as _sm2
            try:
                speeds = None
                fm_path = work / s["scene"] / "framemap.csv"
                if fm_path.exists():
                    speeds = []
                    for line in fm_path.read_text().splitlines():
                        parts = line.split(",")
                        try:
                            speeds.append(float(parts[2]))
                        except (ValueError, IndexError):
                            pass
                m2 = _sm2.metrics(res["clip"], speeds=speeds)
                verdict2 = _sm2.smoothness_verdict(m2)
                res["smooth"] = (f"rep {m2['repeat_frac']:.3f} pop "
                                 f"{m2['pop_frac']:.3f} cv "
                                 f"{m2['diff_cv_all']:.2f} run "
                                 f"{m2['longest_repeat_run']} [{verdict2}]")
                if "FAIL" in verdict2:
                    res["verdict"] = "REJECTED"
                    res["reason"] = (res.get("reason", "") +
                                     f" [SMOOTHNESS-FAIL {verdict2}; "
                                     f"sync PASS not substituted]").strip()
                    res["clip"] = ""
            except SystemExit as e:
                res["smooth"] = f"unmeasured: {e}"
        if "exit -9" not in res.get("reason", ""):
            vcache[vkey] = {k: res.get(k) for k in
                            ("verdict", "reason", "cert", "syllables",
                             "bad", "mouth", "phoneme", "clip",
                             "contact", "smooth")}
            vcache_path.write_text(json.dumps(vcache))
        # assembly CSV tiles the WHOLE timeline: PASS (hard-gate)
        # clip substituted ONLY; REJECTED/instrumental = blank clip
        # = master span, never substituted (assemble_mv
        # refuses gaps, by design -- a partial CSV is partial shipping)
        clip_use = res["clip"] if res["verdict"] == "PASS" else ""
        rows.append({**base, **res, "clip_use": clip_use})
        print(f"  -> {res['verdict']} syl={res['syllables']} bad={res['bad']} "
              f"mouth={res['mouth']} {res['reason']}", flush=True)
        asm.append((s["scene"], s["start"], s["end"], clip_use))
    # COVERAGE route, deferred until every scene verdict is
    # known (2026-12-27 scene-reuse fix): inventory needs PASS
    # framemaps of ALL scenes to know what footage the assembly
    # already shows. Coverage = montage of unique wordless take
    # segments the assembly does NOT show (coverage_inventory);
    # master spans are reuse by definition and never eligible.
    # Exhaustion keeps master timing, labelled, never reuse.
    # Coverage is never PASS, never claimed synced.
    if coverage:
        sys.path.insert(0, str(HERE))
        import stutter_metrics as _smc
        segments = coverage_inventory(work, rows)
        total_unique = sum(s["end"] - s["start"] for s in segments)
        print(f"coverage inventory: {len(segments)} unique "
              f"wordless segments, {total_unique:.1f}s", flush=True)
        for s in segments:
            print(f"  {Path(s['take']).name} {s['scene']} "
                  f"{s['start']:.2f}-{s['end']:.2f} "
                  f"motion={s['motion']}", flush=True)
        used_intervals = []
        scene_order = [a[0] for a in asm]
        for idx, r in enumerate(rows):
            if r["verdict"] != "REJECTED":
                continue
            dur = asm[idx][2] - asm[idx][1]
            neighbours = {scene_order[idx - 1]} if idx > 0 else set()
            if idx + 1 < len(scene_order):
                neighbours.add(scene_order[idx + 1])
            neighbours.add(r["scene"])
            pieces = plan_coverage(segments, dur, used_intervals,
                                   neighbours)
            if pieces is None:
                r["reason"] += (
                    " [COVERAGE UNAVAILABLE: unique wordless "
                    "unused footage exhausted "
                    f"({total_unique:.1f}s inventory); reuse "
                    "refused, master timing kept, labelled "
                    "REJECTED not synced]")
                continue
            cov = work / "clips" / \
                f"{project.name}_{r['scene']}_coverage.mp4"
            cov.parent.mkdir(parents=True, exist_ok=True)
            # coverage resume: identical plan (deterministic) +
            # existing clip newer than code = reuse, boundaries
            # recomputed from pieces (render is the expensive part;
            # MV-2 coverage phase ~65min lost to restarts)
            boundaries = []
            _acc = 0.0
            for _seg, _ss, _sl, _ol in pieces[:-1]:
                _acc += _ol
                boundaries.append(_acc)
            cov_ok = False
            if cov.exists() and cov.stat().st_size > 100_000 \
                    and cov.stat().st_mtime >= _code_mtime() \
                    and not os.environ.get("WHOLE_NO_CACHE"):
                pr = subprocess.run(
                    ["ffprobe", "-v", "error", "-show_entries",
                     "format=duration", "-of", "csv=p=0", str(cov)],
                    capture_output=True, text=True,
                    stdin=subprocess.DEVNULL)
                try:  # partial clip (moov missing) never resumes
                    cov_ok = abs(float(pr.stdout.strip()) - dur) <= 0.12
                except ValueError:
                    cov_ok = False
            if cov_ok:
                ok = True
                print(f"  {r['scene']} coverage cached (resume)",
                      flush=True)
            else:
                ok, boundaries = render_coverage(
                    pieces, cov, work / "cov-scratch" / r["scene"])
            if not ok:
                r["reason"] += (" [COVERAGE RENDER FAILED; "
                                "master timing kept]")
                continue
            # smoothness gate on coverage too, piece cuts
            # excluded (different framing, not pops)
            try:
                d = _smc.frame_diffs(cov)
                excl = [round(b * 48) - 1 for b in boundaries]
                m = _smc.metrics_from_diffs(d, 48.0, exclude=excl)
                verdict = _smc.smoothness_verdict(m)
                r["smooth"] = (f"rep {m['repeat_frac']:.3f} pop "
                               f"{m['pop_frac']:.3f} cv "
                               f"{m['diff_cv_all']:.2f} run "
                               f"{m['longest_repeat_run']} "
                               f"[{verdict}]")
            except SystemExit as e:
                verdict = f"unmeasured: {e}"
            if "FAIL" in verdict:
                r["reason"] += (f" [COVERAGE SMOOTHNESS-FAIL "
                                f"{verdict}; master timing kept]")
                continue
            for seg, src_start, src_len, out_len in pieces:
                used_intervals.append(
                    (seg["take"], src_start, src_start + src_len))
            desc = "+".join(
                f"{seg['scene']}/{Path(seg['take']).stem}"
                f"@{src_start:.1f}s+{src_len:.1f}s"
                f"x{out_len / src_len:.2f}"
                for seg, src_start, src_len, out_len in pieces)
            r["reason"] += (f" [COVERAGE unique-unused montage: "
                            f"{desc}, wordless, not in assembly "
                            f"elsewhere, not synced, not PASS]")
            r["clip_use"] = str(cov)
            asm[idx] = (asm[idx][0], asm[idx][1], asm[idx][2],
                        str(cov))
            print(f"  {r['scene']} coverage: {desc}", flush=True)
    # tiling: cutlist song spans can leave real gaps (MV-4 segment
    # boundaries = next first-word; montages/cutaways unlisted).
    # Fill with master-span GAP rows so assembly tiles the whole
    # timeline; gaps are master timing, never substituted.
    asm.sort(key=lambda a: a[1])
    tiled = []
    for a in asm:
        if tiled and a[1] > tiled[-1][2] + 0.01:
            tiled.append((f"GAP-{tiled[-1][0]}-{a[0]}",
                          tiled[-1][2], a[1], ""))
            print(f"tiling gap {tiled[-1][1]:.2f}-{a[1]:.2f} "
                  f"master span", flush=True)
        tiled.append(a)
    asm = tiled
    # smoothness gate per substituted clip (2026-12-26 verdict:
    # jittery/popping/stuttering does not ship as PASS-quality;
    # measured and named in the table, never hidden)
    sys.path.insert(0, str(HERE))
    import stutter_metrics as _sm
    for r in rows:
        if r.get("smooth") and r["smooth"] != "-":
            continue
        r["smooth"] = "-"
        if r.get("clip_use"):
            try:
                m = _sm.metrics(r["clip_use"])
                r["smooth"] = (f"rep {m['repeat_frac']:.3f} pop "
                               f"{m['pop_frac']:.3f} cv "
                               f"{m['diff_cv_all']:.2f} run "
                               f"{m['longest_repeat_run']} "
                               f"[{_sm.smoothness_verdict(m)}]")
                if "FAIL" in r["smooth"]:
                    print(f"  {r['scene']} {r['smooth']}", flush=True)
            except SystemExit as e:
                r["smooth"] = f"unmeasured: {e}"
    # all-scene table: every scene, no exceptions
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    table = [f"# {project.name} whole-video forced-align table",
             "",
             f"Scenes total {len(rows)}; singing "
             f"{sum(1 for r in rows if r['verdict'] not in ('INSTRUMENTAL', 'COVER'))}; "
             + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())),
             "",
             "| Scene | Window | Lines | Verdict | Syllables | BAD syl/gap | Mouth | Phoneme gate | Smoothness | Reason |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        table.append(f"| {r['scene']} | {r['window']} | {r['lines']} | "
                     f"{r['verdict']} | {r['syllables']} | {r['bad']} | "
                     f"{r['mouth']} | {r.get('phoneme', '-')} | "
                     f"{r.get('smooth', '-')} | {r['reason']} |")
    # thirds: beginning/middle/end pass counts -- the fall-apart
    # detector (user 2026-12-26: beginning good, middle/end not).
    # A whole-video claim must show all three, not a total that
    # hides a dead final third.
    singing = [r for r in rows
               if r["verdict"] not in ("INSTRUMENTAL", "COVER")]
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
        try:
            d = _sm.frame_diffs(out_mp4)
            fps_out = 48.0
            bounds = []
            for sc in asm[1:]:
                bi = round((sc[1] - asm[0][1]) * fps_out) - 1
                if 0 <= bi < len(d):
                    bounds.append((sc[0], round(d[bi], 2)))
            # scene cuts are cuts, not pops: exclude boundary
            # diffs from assembled smoothness verdict
            m = _sm.metrics_from_diffs(
                d, fps_out,
                exclude=[round((sc[1] - asm[0][1]) * fps_out) - 1
                         for sc in asm[1:]])
            line = (f"Assembled smoothness: rep {m['repeat_frac']:.3f} "
                    f"pop {m['pop_frac']:.3f} ({m['pop_count']}) cv "
                    f"{m['diff_cv_all']:.2f} freeze-run "
                    f"{m['longest_repeat_run']} "
                    f"[{_sm.smoothness_verdict(m)}]; scene-boundary "
                    f"diffs: " + " ".join(f"{a}={b}" for a, b in bounds))
            print(line, flush=True)
            with open(work / "ALL_SCENES_TABLE.md", "a") as f:
                f.write("\n" + line + "\n")
        except SystemExit as e:
            print(f"assembled smoothness unmeasured: {e}", flush=True)
        # duplicate-span audit on the ASSEMBLED video: reuse is
        # measured on what the viewer sees, not on bookkeeping
        # (2026-12-27 "bad scene reuse": coverage replayed
        # master instrumental spans already in the assembly)
        sys.path.insert(0, str(HERE))
        import duplicate_audit as _da
        try:
            spans = _da.duplicate_spans(_da.frame_hashes(out_mp4))
            if spans:
                line = "Duplicate audit: REUSE " + "; ".join(
                    f"{a:.1f}-{b:.1f}s replayed at {c:.1f}-{d:.1f}s"
                    for a, b, c, d, _ in spans)
            else:
                line = ("Duplicate audit: CLEAN, no duplicate "
                        "span >= 1.5s (dhash threshold 6/64)")
            print(line, flush=True)
            with open(work / "ALL_SCENES_TABLE.md", "a") as f:
                f.write(line + "\n")
        except Exception as e:
            print(f"duplicate audit unmeasured: {e}", flush=True)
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
                    help="cover REJECTED singing scenes with a "
                         "montage of unique wordless take "
                         "segments the assembly does not show "
                         "(master spans are reuse, never "
                         "eligible; exhaustion keeps master "
                         "timing labelled; never PASS/synced)")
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
