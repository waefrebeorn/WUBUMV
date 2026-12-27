#!/usr/bin/env python3
"""Retime a take to the master timeline via a framemap.csv from syl_warp.

framemap.csv (song_s,take_s,speed_pct) -> retimed mp4:
  1. extract every take frame to jpg in a workspace scratch dir
  2. for each output frame, pick the take frame at its mapped take_s
  3. encode the mapped jpg sequence with the master's audio and length

Scratch lives in the workspace (never /tmp) and is removed on exit.

TIME MORPHING ONLY (user verdicts 2026-12-24: jump cut "noooo",
crossfade "FADE EWWW", then "stuttery syncing... need natural frame
interpolation not choppy"). Gap dead time is solved upstream in
syl_warp/syllable_sync as a smooth speed ramp through the gap
footage, so a correct framemap is continuous. A discontinuity here
is a planner bug: reported loudly, never papered over with a fade.

STUTTER FIX (2026-12-24): nearest-frame picking repeats frames
whenever speed < 100% and drops them above, in an irregular pattern
(0,1,1,2,2,3...) -- that quantization IS the stutter. So the take
span the framemap actually uses is first upsampled with ffmpeg
minterpolate (mi_mode=mci, mc_mode=aobmc, vsbmc=1, scd=fdiff:
motion-compensated interpolation between ADJACENT real frames only,
scene-change detection stops it morphing across a cut), then each
output frame picks the nearest upsampled frame at its mapped take_s.
Interpolation is for smoothness only: it happens on the source
timeline before mapping, so a framemap jump still jumps (no fade, no
ghost dissolve, no jump-cut repair), and original frames pass
through at their own timestamps. Factor is adaptive: the slowest
speed in the framemap sets it (50% -> 2x, >=100% -> 1x pure frames
at equal take/output fps), capped by --interp-max-factor.
--interp off restores pure nearest-frame picking. Measure with
stutter_metrics.py.

ALL-SEGMENT INTERP (user verdict 2026-12-26: jittery/popping/
stuttering): old base cap 4x repeated frames on non-slow segments
and the repeat pattern changed at SLERM span boundaries = pops.
Now base factor covers the slowest NON-slow speed (cap 8x) and
slow spans get their own stronger pool (cap 16x), both pools
frame-grid aligned so common timestamps synthesize identically;
every segment steps >=1 upsampled frame (no repeats) unless a
cap starves (warned loudly). A single whole-span pool at the
global-min factor was measured impractical: one 10.7% trough row
(S08) forced 384fps extraction of the whole span.

SLERM SLOW FRAMES (user verdict 2026-12-24: slow parts at x0.25
feel too slow, need SLERM frames): a 25% secant is not the slowest
instant -- easing troughs and gap morph-slow ramps dip well under
their secant (a 25% gap troughs ~19%), so the old x4 cap still
repeated frames exactly where motion was slowest. Contiguous
framemap rows under --slow-pct (default 40%) are detected as slow
spans and re-extracted span-locally at a stronger SLERM factor:
at least 8x, more when the span minimum or the output/take fps
ratio needs it, so every output frame in the span is a unique
motion-compensated in-between (never a repeat, never a blend).
The rest of the take keeps the cheaper base factor (default cap
4x; slow-span default cap 16x). An explicit --interp-max-factor
caps both and is never silently overridden -- if it starves a
slow span, that is warned loudly. SLERM fixes frame uniqueness,
not tempo: a syllable planned at 25% still plays at 25%; the
planner side is syllable_sync/syl_warp --slow-floor (SAUCE/32).
"""
import argparse, json, math, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def run(cmd, what):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        tail = "\n".join(r.stderr.strip().splitlines()[-8:])
        raise RuntimeError(f"{what} failed (ffmpeg exit {r.returncode}):\n{tail}")
    return r


def probe(path):
    r = run(["ffprobe", "-v", "error", "-print_format", "json",
             "-show_streams", "-show_format", str(path)], f"ffprobe {path}")
    info = json.loads(r.stdout)
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not v:
        raise RuntimeError(f"{path}: no video stream")
    fps = 0.0
    for key in ("avg_frame_rate", "r_frame_rate"):
        rate = v.get(key) or ""
        if "/" in rate:
            num, den = rate.split("/", 1)
            if float(den):
                fps = float(num) / float(den)
                break
    try:
        width, height = int(v["width"]), int(v["height"])
    except (KeyError, TypeError, ValueError):
        raise RuntimeError(f"{path}: video stream has no usable dimensions")
    return {
        "fps": fps,
        "width": width,
        "height": height,
        "has_audio": a is not None,
    }


def load_framemap(path):
    rows = []
    for lineno, line in enumerate(Path(path).read_text().splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = [p.strip() for p in s.split(",")]
        if not rows and parts[0].lower().startswith("song"):
            continue  # header row (only a real header is skippable)
        if len(parts) < 2 or len(parts) > 3:
            raise SystemExit(f"framemap row {lineno}: want song_s,take_s[,speed_pct]: {line!r}")
        try:
            song_s, take_s = float(parts[0]), float(parts[1])
            speed = float(parts[2]) if len(parts) > 2 and parts[2] else 100.0
        except ValueError:
            raise SystemExit(f"framemap row {lineno} is not numeric: {line!r}")
        if not all(math.isfinite(x) for x in (song_s, take_s, speed)):
            raise SystemExit(f"framemap row {lineno}: non-finite value: {line!r}")
        if song_s < 0 or take_s < 0:  # speed may be negative: hold excursion
            raise SystemExit(f"framemap row {lineno}: negative value: {line!r}")
        rows.append((song_s, take_s, speed))
    if len(rows) < 2:
        raise SystemExit("framemap needs at least 2 rows")
    for i in range(1, len(rows)):
        if rows[i][0] <= rows[i - 1][0]:
            raise SystemExit(f"framemap song_s not increasing at row {i + 1}")
    return rows


def infer_fps(rows):
    span = rows[-1][0] - rows[0][0]
    fps = (len(rows) - 1) / span
    rounded = round(fps)
    # framemap song_s is printed to 4 decimals; snap near-integer rates
    if rounded > 0 and abs(fps - rounded) <= 0.001 * rounded:
        return float(rounded)
    return fps


SLOW_PCT = 40.0          # under this a span gets SLERM synthesis
SLERM_MIN_FACTOR = 8     # slow spans synthesize at >=8x, not the x4 cap
BASE_MAX_FACTOR = 4      # default cap outside slow spans (cost)
SLERM_MAX_FACTOR = 16    # default cap inside slow spans


def required_interp_factor(min_speed_pct, take_fps, out_fps):
    """Smallest factor whose upsampled step per output frame is >=1.

    Output step in source frames is speed * take_fps/out_fps, so
    the fps ratio matters: 25% from a 24fps take to 48fps output
    needs 8x, to 24fps output 4x, from a 48fps take to 24fps 2x.
    The old math assumed take_fps == out_fps and repeated frames
    whenever output fps exceeded take fps."""
    if min_speed_pct <= 0 or take_fps <= 0 or out_fps <= 0:
        return 1
    return max(1, math.ceil((100.0 / min_speed_pct)
                            * (out_fps / take_fps) - 1e-9))


def slow_spans(rows, slow_pct=SLOW_PCT):
    """Contiguous framemap rows with 0 < speed < slow_pct.

    Speed is the instantaneous framemap column, so easing troughs
    under a healthy secant are caught. Speed 0 (hold) is excluded:
    a hold repeats by design and synthesis cannot invent motion.
    Returns [{i0, i1 (inclusive), song0, song1, min_speed}]."""
    spans, start = [], None
    for i, (song_s, _take_s, speed) in enumerate(rows):
        slow = 0 < abs(speed) < slow_pct
        if slow and start is None:
            start = i
        if start is not None and (not slow or i == len(rows) - 1):
            end = i if slow and i == len(rows) - 1 else i - 1
            # min_speed = 25th percentile, not trough: excursion/
            # cubic troughs touch ~0 at anchors and would demand
            # x125 synthesis for a span whose body needs x8
            vals = sorted(abs(rows[k][2]) for k in range(start, end + 1))
            spans.append({
                "i0": start, "i1": end,
                "song0": rows[start][0], "song1": rows[end][0],
                "min_speed": vals[len(vals) // 4],
            })
            start = None
    return spans


def plan_interp(rows, take_fps, out_fps, max_factor=None,
                slow_pct=SLOW_PCT):
    """Base + slow-span factors, uniqueness on ALL segments.

    Base factor = what slowest non-slow speed needs (cap 8);
    slow spans (merged within 0.25s) factor = what span minimum
    needs, floor 8, cap 16. Explicit max_factor caps both.
    Starved flags when a cap breaks uniqueness."""
    spans = slow_spans(rows, slow_pct)
    merge_gap = max(1, round(0.25 * out_fps))
    merged = []
    for sp in spans:
        if merged and sp["i0"] - merged[-1]["i1"] - 1 <= merge_gap:
            m = merged[-1]
            m["i1"], m["song1"] = sp["i1"], sp["song1"]
            m["min_speed"] = min(m["min_speed"], sp["min_speed"])
        else:
            merged.append(dict(sp))
    slow_cap = max_factor if max_factor is not None else SLERM_MAX_FACTOR
    for sp in merged:
        need = max(SLERM_MIN_FACTOR, required_interp_factor(
            sp["min_speed"], take_fps, out_fps))
        sp["need"] = need
        sp["factor"] = max(1, min(slow_cap, need))
        sp["starved"] = sp["factor"] < need
    in_slow = [False] * len(rows)
    for sp in merged:
        for k in range(sp["i0"], sp["i1"] + 1):
            in_slow[k] = True
    base_speeds = [abs(v) for k, (_s, _t, v) in enumerate(rows)
                   if v != 0 and not in_slow[k]]
    base_min = min(base_speeds) if base_speeds else 100.0
    base_cap = max_factor if max_factor is not None else 8
    base_need = required_interp_factor(base_min, take_fps, out_fps)
    if out_fps > take_fps:
        base_need = max(base_need, 2)
    base_factor = max(1, min(base_cap, base_need))
    speeds = [abs(v) for _s, _t, v in rows if v != 0]
    return {"factor": base_factor, "base_factor": base_factor,
            "base_min_speed": base_min, "base_need": base_need,
            "base_starved": base_factor < base_need,
            "need": base_need, "starved": base_factor < base_need,
            "min_speed": min(speeds) if speeds else 100.0,
            "spans": merged, "raw_spans": spans}


def check_scratch(path):
    resolved = path.resolve()
    tmp = Path(tempfile.gettempdir()).resolve()
    if resolved == tmp or tmp in resolved.parents:
        raise SystemExit(f"scratch must be inside the workspace, not {tmp}: {resolved}")
    return resolved


def main():
    ap = argparse.ArgumentParser(
        description="Retime take.mp4 to the master timeline using framemap.csv "
                    "(song_s,take_s,speed_pct from syl_warp).")
    ap.add_argument("--framemap", required=True, help="framemap.csv from syl_warp")
    ap.add_argument("--take", required=True, help="take video to retime")
    ap.add_argument("--master", required=True, help="master video (audio source, size reference)")
    ap.add_argument("--out", required=True, help="retimed mp4 output path")
    ap.add_argument("--fps", type=float, help="output fps (default: inferred from framemap)")
    ap.add_argument("--scratch", help="workspace scratch dir (default: .scratch/render_retime-<pid>)")
    ap.add_argument("--keep-scratch", action="store_true", help="do not delete scratch on exit")
    ap.add_argument("--keep-size", action="store_true",
                    help="keep the take resolution instead of matching the master")
    ap.add_argument("--crf", type=int, default=18, help="x264 CRF (default 18)")
    ap.add_argument("--audio-bitrate", default="192k", help="AAC bitrate (default 192k)")
    ap.add_argument("--interp", choices=("auto", "off"), default="auto",
                    help="motion-compensated frame interpolation of the take "
                         "before mapping (default auto: factor from slowest "
                         "framemap speed; off = pure nearest frames, stuttery)")
    ap.add_argument("--interp-max-factor", type=int, default=None,
                    help="cap on interpolation factor (default adaptive: "
                         "4x base, 16x in slow spans; an explicit cap "
                         "applies to both and starved slow spans warn)")
    ap.add_argument("--slow-pct", type=float, default=SLOW_PCT,
                    help="framemap speed %% under which a span gets SLERM "
                         ">=8x synthesis (default 40; match planner "
                         "--slow-floor)")
    args = ap.parse_args()

    framemap, take, master, out = map(Path, (args.framemap, args.take, args.master, args.out))
    for p in (framemap, take, master):
        if not p.is_file():
            raise SystemExit(f"missing input: {p}")
    rows = load_framemap(framemap)

    if out.resolve() in {p.resolve() for p in (framemap, take, master)}:
        raise SystemExit(f"--out {out} would overwrite an input")
    if not (0 <= args.crf <= 51):
        raise SystemExit(f"bad --crf {args.crf} (want 0..51)")
    if args.interp_max_factor is not None and args.interp_max_factor < 1:
        raise SystemExit(f"bad --interp-max-factor {args.interp_max_factor} (want >=1)")
    if not (math.isfinite(args.slow_pct) and 0 < args.slow_pct <= 100):
        raise SystemExit(f"bad --slow-pct {args.slow_pct} (want 0<..<=100)")
    fps = args.fps if args.fps else infer_fps(rows)
    if not math.isfinite(fps) or fps <= 0 or fps > 1000:
        raise SystemExit(f"bad fps: {fps}")
    # splice_plan appends exact scene end: last interval may be a
    # partial frame (S11 PASS died in render, 2026-12-26).  Drop a
    # short final row; clip is <1 frame short, assembly pads.
    if len(rows) > 2 and rows[-1][0] - rows[-2][0] < 0.98 / fps:
        rows = rows[:-1]
        fps = args.fps if args.fps else infer_fps(rows)
    deltas = [rows[i][0] - rows[i - 1][0] for i in range(1, len(rows))]
    nominal = 1.0 / fps
    if max(abs(d - nominal) for d in deltas) > 0.02 * nominal:
        raise SystemExit("framemap song_s rows are not evenly spaced at "
                         f"{fps:g} fps; pass --fps to match the framemap")

    take_info = probe(take)
    master_info = probe(master)
    if take_info["fps"] <= 0:
        raise SystemExit(f"cannot determine take frame rate: {take}")

    scratch = check_scratch(
        Path(args.scratch) if args.scratch else ROOT / ".scratch" / f"render_retime-{os.getpid()}")
    # NEVER rmtree a directory we did not create: --scratch pointing at
    # an existing tree (workspace, repo) used to delete it wholesale.
    marker = scratch / ".render_retime-scratch"
    scratch_preexisting = scratch.exists()
    if scratch_preexisting and any(scratch.iterdir()) and not marker.exists():
        raise SystemExit(f"scratch {scratch} exists and is not ours; refusing to delete it")
    if scratch_preexisting and marker.exists():
        shutil.rmtree(scratch)
        scratch_preexisting = False
    scratch.mkdir(parents=True, exist_ok=True)
    marker.write_text("render_retime scratch; safe to delete\n")

    try:
        out_dir = scratch / "out"
        out_dir.mkdir()

        speeds = [abs(v) for _s, _t, v in rows if v != 0]
        min_speed = min(speeds) if speeds else 100.0
        plan = plan_interp(rows, take_info["fps"], fps,
                           args.interp_max_factor, args.slow_pct) \
            if args.interp == "auto" else \
            {"factor": 1, "need": 1, "starved": False, "min_speed": min_speed,
             "base_factor": 1, "base_starved": False,
             "spans": [], "raw_spans": slow_spans(rows, args.slow_pct)}
        if args.interp == "off" and plan["raw_spans"]:
            print(f"WARNING --interp off with {len(plan['raw_spans'])} slow "
                  f"span(s) under {args.slow_pct:g}%: frames will repeat "
                  f"(no SLERM synthesis)", file=sys.stderr)
        for sp in plan["spans"]:
            print(f"SLERM slow span song {sp['song0']:.2f}-{sp['song1']:.2f}s "
                  f"({sp['i1'] - sp['i0'] + 1} frames, slowest "
                  f"{sp['min_speed']:g}%): x{sp['factor']}")
            if sp["starved"]:
                print(f"WARNING slow span starved: needs x{sp['need']}, "
                      f"cap x{sp['factor']}; repeats may remain",
                      file=sys.stderr)
        if plan["base_starved"]:
            print(f"WARNING base interp x{plan['base_factor']} capped "
                  f"below uniqueness (needs x{plan['base_need']} for "
                  f"{plan['base_min_speed']:g}%); repeats may remain",
                  file=sys.stderr)

        def extract_pool(name, row_lo, row_hi, factor, scd=True):
            """Upsampled frames for rows[row_lo..row_hi] at factor.

            Trim aligned to the take frame grid so extracted frame 0
            has a known timestamp (take_lo) and indexing stays exact.
            Synthesis is between adjacent real frames on the source
            timeline only (scd stops it across a cut): no fade."""
            pool_dir = scratch / name
            pool_dir.mkdir()
            take_vals = [rows[k][1] for k in range(row_lo, row_hi + 1)]
            take_lo = max(0.0, (math.floor(min(take_vals)
                                           * take_info["fps"]) - 1)
                          / take_info["fps"])
            take_hi = max(take_vals) + 1.0 / take_info["fps"]
            src_fps = take_info["fps"] * factor
            # Input seek, NOT output seek: output -ss/-t would run
            # minterpolate from t=0 and discard everything before
            # take_lo (a SLERM span at take 9.3s interpolated ~9.8s
            # at 192fps to keep 0.46s). take_lo is frame-grid
            # aligned, so input seek lands frame-exact; +1 frame of
            # input gives minterpolate the closing real frame.
            extract = ["ffmpeg", "-v", "error",
                       "-ss", f"{take_lo:.6f}",
                       "-t", f"{take_hi - take_lo + 1.0 / take_info['fps']:.6f}",
                       "-i", str(take)]
            if factor > 1:
                scd_opt = "scd=fdiff:scd_threshold=10" if scd else "scd=none"
                # tpad clone 2 frames: minterpolate drops tail
                # frames needing a next frame; pool then clamps
                # and freezes the render tail (MV-22 S06 run 11)
                extract += ["-vf", "tpad=stop_mode=clone:stop_duration=0.1,"
                                   f"minterpolate=fps={src_fps:.6f}:mi_mode=mci:"
                                   f"mc_mode=aobmc:vsbmc=1:{scd_opt}"]
            extract += ["-fps_mode", "passthrough", "-q:v", "1",
                        str(pool_dir / "f_%06d.jpg")]
            run(extract, f"extract take frames ({name})")
            frames = sorted(pool_dir.glob("f_*.jpg"))
            if not frames:
                raise RuntimeError(f"no frames extracted from take ({name})")
            return {"frames": frames, "take_lo": take_lo,
                    "src_fps": src_fps, "factor": factor}

        whole_slow = len(plan["spans"]) == 1 and \
            plan["spans"][0]["i0"] == 0 and \
            plan["spans"][0]["i1"] == len(rows) - 1
        base_pool = None if whole_slow else extract_pool(
            "src", 0, len(rows) - 1, plan["base_factor"])
        span_pools = {}
        for n, sp in enumerate(plan["spans"]):
            span_pools[n] = extract_pool(f"slerm{n}", sp["i0"], sp["i1"],
                                         sp["factor"])
        row_pool = [base_pool] * len(rows)
        for n, sp in enumerate(plan["spans"]):
            for k in range(sp["i0"], sp["i1"] + 1):
                row_pool[k] = span_pools[n]
        src_frames = (base_pool or span_pools[0])["frames"]

        def pool_idx(pool, take_s):
            return max(0, min(len(pool["frames"]) - 1,
                              round((take_s - pool["take_lo"])
                                    * pool["src_fps"])))

        # TIME MORPHING ONLY: no blend/fade/ghost ever. A framemap
        # discontinuity is a planner bug (gap not time-morphed);
        # report it loudly, render pure frames.
        deltas_t = [rows[i][1] - rows[i - 1][1] for i in range(1, len(rows))]
        # expected step from the framemap speed column: a time-morph
        # gap legitimately steps 2.4x natural mid-ramp; a jump cut
        # steps far beyond what its own speed column claims
        cuts = []
        for i in range(1, len(rows)):
            expected = max(rows[i][2], rows[i - 1][2]) / 100.0 / fps
            if abs(deltas_t[i - 1]) > expected + max(1.0 / take_info["fps"], 0.35 * expected):
                cuts.append(i)
        for c in cuts:
            print(f"WARNING framemap jump cut at song {rows[c][0]:.2f}s "
                  f"(take jump {deltas_t[c-1]:+.2f}s): gap was not "
                  f"time-morphed; replan with syl_warp/syllable_sync. "
                  f"Rendering pure frames, no fade.", file=sys.stderr)

        clamped = 0
        mapped = []  # (pool id, frame idx): pools are not comparable
        for i, (song_s, take_s, _speed) in enumerate(rows):
            pool = row_pool[i] or base_pool
            raw = round((take_s - pool["take_lo"]) * pool["src_fps"])
            if raw >= len(pool["frames"]):
                clamped += 1
            idx = pool_idx(pool, take_s)
            dst = out_dir / f"m_{i:06d}.jpg"
            try:
                os.link(pool["frames"][idx], dst)
            except OSError:
                os.symlink(pool["frames"][idx], dst)
            mapped.append((id(pool), idx))
        # POP REPAIR (2026-12-26: jump pop cuts rejected): an
        # in-take cut (generated take jumps framing mid-scene,
        # MV-22 S03 take 1.79s diff 56) crosses in one output
        # frame = pop. Detect isolated cut-sized spikes in the
        # mapped sequence, then time-morph through the cut:
        # re-extract the window with minterpolate scd=none
        # (motion-compensated morph frames across the cut, no
        # fade/blend) and remap window take_s with a smooth
        # slow-through-cut warp (identity at window edges,
        # 20% speed at the cut) so morph frames spread over
        # ~9 output frames instead of one jump.
        if args.interp == "auto" and len(rows) > 24:
            try:
                import statistics as _st
                r = subprocess.run(
                    ["ffmpeg", "-v", "error", "-framerate", f"{fps:.6f}",
                     "-i", str(out_dir / "m_%06d.jpg"),
                     "-vf", "scale=160:90,format=gray",
                     "-f", "rawvideo", "-"],
                    capture_output=True, stdin=subprocess.DEVNULL)
                npx = 160 * 90
                nf = len(r.stdout) // npx
                diffs = []
                if nf >= 2:
                    try:
                        import numpy as _np
                        a = _np.frombuffer(r.stdout[:nf * npx],
                                           dtype=_np.uint8)
                        a = a.reshape(nf, npx).astype(_np.int16)
                        diffs = [float(x) for x in
                                 _np.abs(_np.diff(a, axis=0)).mean(axis=1)]
                    except ImportError:
                        diffs = []
                pops = []
                for i, x in enumerate(diffs):
                    if x <= 20.0:
                        continue
                    lo_i, hi_i = max(0, i - 24), min(len(diffs), i + 25)
                    window = [diffs[j] for j in range(lo_i, hi_i)
                              if j != i]
                    local = _st.median(window) if window else 0.0
                    neigh = max(diffs[i - 1] if i > 0 else 0.0,
                                diffs[i + 1] if i + 1 < len(diffs) else 0.0)
                    if x > 6 * local and x > 2.5 * neigh:
                        pops.append(i)
                for pi, i in enumerate(pops):
                    half = max(4, round(0.09 * fps))
                    lo_r = max(0, i - half)
                    hi_r = min(len(rows) - 1, i + 1 + half)
                    if hi_r - lo_r < 4:
                        continue
                    pool = extract_pool(f"pop{pi}", lo_r, hi_r, 16,
                                        scd=False)
                    tc = (rows[i][1] + rows[i + 1][1]) / 2
                    t0, t1 = rows[lo_r][0], rows[hi_r][0]
                    for k in range(lo_r, hi_r + 1):
                        u = (rows[k][0] - t0) / (t1 - t0) if t1 > t0 else 0
                        sn = math.sin(math.pi * u)
                        take_s = rows[k][1] - 0.8 * (rows[k][1] - tc) * sn * sn
                        idx = pool_idx(pool, take_s)
                        dst = out_dir / f"m_{k:06d}.jpg"
                        dst.unlink(missing_ok=True)
                        try:
                            os.link(pool["frames"][idx], dst)
                        except OSError:
                            os.symlink(pool["frames"][idx], dst)
                        mapped[k] = (id(pool), idx)
                    print(f"pop repair: cut at song {rows[i][0]:.2f}s "
                          f"diff {diffs[i]:.0f} time-morphed over "
                          f"{hi_r - lo_r + 1} frames", file=sys.stderr)
            except Exception as e:  # repair must not kill render
                print(f"WARNING pop repair skipped: {e}", file=sys.stderr)
        if clamped:
            print(f"WARNING {clamped} framemap row(s) map past the take's "
                  f"last frame and will freeze on it", file=sys.stderr)
        repeats = sum(1 for a, b in zip(mapped, mapped[1:]) if a == b)

        out.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-v", "error", "-y",
               "-framerate", f"{fps:.6f}", "-i", str(out_dir / "m_%06d.jpg")]
        audio_seek = rows[0][0]
        if master_info["has_audio"]:
            if audio_seek > 0:
                cmd += ["-ss", f"{audio_seek:.6f}"]
            cmd += ["-i", str(master)]
        filters = []
        if not args.keep_size and (take_info["width"], take_info["height"]) != (
                master_info["width"], master_info["height"]):
            w = master_info["width"] // 2 * 2  # yuv420p needs even dims
            h = master_info["height"] // 2 * 2
            filters.append(f"scale={w}:{h}:force_original_aspect_ratio=decrease")
            filters.append(f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2")
        elif take_info["width"] % 2 or take_info["height"] % 2:
            filters.append("pad=ceil(iw/2)*2:ceil(ih/2)*2")
        if filters:
            cmd += ["-vf", ",".join(filters)]
        cmd += ["-map", "0:v:0"]
        if master_info["has_audio"]:
            cmd += ["-map", "1:a:0"]
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
                "-pix_fmt", "yuv420p"]
        if master_info["has_audio"]:
            cmd += ["-c:a", "aac", "-b:a", args.audio_bitrate]
        cmd += ["-shortest", "-movflags", "+faststart", str(out)]
        run(cmd, "encode retimed video")

        if len(rows) > 10 and len(set(mapped)) <= 2:
            print("WARNING mapped source frames are (near-)frozen: "
                  "check anchors column order (take_s,song_s)", file=sys.stderr)
        dur = len(rows) / fps
        print(f"retimed: {out}")
        print(f"frames: {len(rows)} at {fps:g} fps ({dur:.2f}s) | take {len(src_frames)} frames @ "
              f"{take_info['fps']:g} fps | audio: {'master' if master_info['has_audio'] else 'none'}")
        if args.interp == "off":
            interp_desc = "off (pure frames)"
        else:
            interp_desc = (f"minterpolate mci/aobmc base "
                           f"x{plan['base_factor']}"
                           + (f" + SLERM x{max(sp['factor'] for sp in plan['spans'])}"
                              f" in {len(plan['spans'])} slow span(s)"
                              if plan["spans"] else "")
                           + " (all segments)")
        print(f"interp: {interp_desc} | slowest speed {min_speed:g}%")
        print(f"mapped source frames: {len(set(mapped))} unique of "
              f"{len(mapped)} ({repeats} adjacent repeats)"
              + (f" | song start {rows[0][0]:.2f}s" if rows[0][0] > 0 else ""))
    finally:
        if args.keep_scratch:
            print(f"scratch kept: {scratch}", file=sys.stderr)
        elif scratch_preexisting:
            # caller-owned empty dir: remove only what we put in it
            for child in scratch.iterdir():
                shutil.rmtree(child, ignore_errors=True) if child.is_dir() \
                    else child.unlink(missing_ok=True)
        else:
            shutil.rmtree(scratch, ignore_errors=True)


if __name__ == "__main__":
    main()
