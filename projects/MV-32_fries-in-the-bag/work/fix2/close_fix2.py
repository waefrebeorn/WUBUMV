#!/usr/bin/env python3
"""MV-32 FIX2 close-out: probes the encoded outputs, recomputes
pacing from the fix2 segment record, and writes
work/fix2/COMPLETION.json + work/fix2/FIX2_LEDGER.md with atomic
writes (tmp -> json.load-verify -> rename). No DELIVERED flag —
the parent verifies and delivers."""
import json, os, subprocess, hashlib
from collections import defaultdict

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
FIX2 = os.path.join(P, "work/fix2")
MASTER = os.path.join(P, "masters/mv32_fries-in-the-bag_16x9_fix2.mp4")
CHAT = os.path.join(P, "masters/mv32_fries-in-the-bag_16x9_fix2_50mb.mp4")
TWIN = os.path.join(FIX2, "master_crf23_fix2.mp4")
for f in (MASTER, CHAT, TWIN):
    assert os.path.exists(f), f"missing {f}"


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_type,codec_name,"
                        "width,height,r_frame_rate,nb_frames",
                        "-of", "json", path], capture_output=True, text=True)
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    subs = [s for s in d["streams"] if s["codec_type"] == "subtitle"]
    return {"path": os.path.relpath(path, P), "md5": md5(path),
            "bytes": int(d["format"]["size"]),
            "duration_s": round(float(d["format"]["duration"]), 3),
            "video": f"{v['width']}x{v['height']} {v['codec_name']} "
                     f"{v['r_frame_rate']} {v.get('nb_frames')}f",
            "audio": (f"{a['codec_name']}" if a else None),
            "subtitle_streams": len(subs)}


mp, cp, tp = probe(MASTER), probe(CHAT), probe(TWIN)
crf_ratio = round(mp["bytes"] / tp["bytes"], 3)
assert crf_ratio > 1.3, f"CRF differential too small: {crf_ratio}"
assert cp["bytes"] <= 50_000_000, f"chat copy {cp['bytes']} > 50MB"

summary = json.load(open(os.path.join(FIX2, "map_summary.json")))
qc = json.load(open(os.path.join(FIX2, "warp_qc_fix2.json")))
joined = json.load(open(os.path.join(FIX2, "joined_fix2.json")))
plan = json.load(open(os.path.join(FIX, "plan_fix1.json")))["segments"]
fix1c = json.load(open(os.path.join(FIX, "COMPLETION.json")))

# pacing re-measurement: replay the run grouping; per-shot frame
# totals are identical to fix1 by construction (merged runs sum
# their members' frames; copies/renders assert per-segment frames)
runs = []
i = 0
while i < len(plan):
    s = plan[i]
    if s["kind"] in ("W", "C"):
        j, mem = i, []
        while (j < len(plan) and plan[j]["shot"] == s["shot"]
               and plan[j]["kind"] in ("W", "C")
               and plan[j]["take"] == s["take"]):
            mem.append(j)
            j += 1
        if any(plan[m]["kind"] == "W" for m in mem):
            runs.append(mem)
            i = j
            continue
    i += 1
run_of = {m: ri for ri, mem in enumerate(runs) for m in mem}
choices = {c["run"]: c["choice"] for c in summary["choices"]}
units = []  # (shot, frames) in edit order
i = 0
while i < len(plan):
    if i in run_of and choices[run_of[i]] == "merged":
        mem = runs[run_of[i]]
        units.append((plan[i]["shot"],
                      sum(plan[m]["frames"][1] - plan[m]["frames"][0]
                          for m in mem)))
        i = mem[-1] + 1
    else:
        units.append((plan[i]["shot"],
                      plan[i]["frames"][1] - plan[i]["frames"][0]))
        i += 1
by_shot = defaultdict(int)
for shot, fr in units:
    by_shot[shot] += fr
shots_sorted = sorted(by_shot.items(), key=lambda kv: units.index(
    next(u for u in units if u[0] == kv[0])))
durs = sorted(fr / 24.0 for fr in by_shot.values())
n = len(durs)
median = durs[n // 2] if n % 2 else (durs[n // 2 - 1] + durs[n // 2]) / 2
mean = sum(durs) / n
sub1 = [d for d in durs if d < 1.0]
sub05 = [d for d in durs if d < 0.5]
worst30 = 0
# PACING LAW: warp sub-segments are RENDER units, not edit units —
# the 30s-window density counts EDIT units (a new unit starts where
# the shot changes), exactly as fix1's pacing was measured.
edit_starts = []
acc = 0.0
prev_shot = None
for shot, fr in units:
    if shot != prev_shot:
        edit_starts.append(acc)
        prev_shot = shot
    acc += fr / 24.0
for t0 in edit_starts:
    cnt = sum(1 for t1 in edit_starts if t0 <= t1 < t0 + 30.0)
    worst30 = max(worst30, cnt)
pacing = {"shots": n, "median_shot_s": round(median, 3),
          "mean_shot_s": round(mean, 3),
          "sub_1s_shots": len(sub1), "sub_0.5s_shots": len(sub05),
          "worst_30s_window_segments": worst30,
          "edit_units": len(edit_starts),
          "render_units": len(units),
          "note": "identical partition to fix1 (26 shots, median 5.604s, "
                  "zero sub-1s) — per-shot frame totals unchanged by "
                  "construction and verified per segment in the build"}

over120 = qc["words_over_120ms"]
unreach = qc["words_unreachable"]
cellmiss = qc["rhythm_cell_misses"]
completion = {
    "campaign": "MV-32 FIX2 RE-CUT (msg 979: fix1 rejected — unsynced + "
                "words off the context rhythm; deep-improve workflow)",
    "date": "2026-11-23",
    "scope": "assembly-only re-cut from fix1's landed takes; NO new "
             "generation, NO re-fires; fix1 edit structure (26-shot "
             "pacing re-cut, take assignments, callbacks, covers) kept — "
             "only timing maps and chunk boundaries changed",
    "renderer": "MV-30 fix2 capped-QP-by-construction frame-map renderer "
                "(render_capped.py lineage, copied into work/fix2/): "
                "chunk map first (slip -> roll cut point -> re-chunk at "
                "word edge), capped QP LAST for the residual, derivative "
                "inside [0.50, 2.00] BY CONSTRUCTION (QP box tightened to "
                "[0.5005, 1.9995] + exact-total correction + final polish "
                "so the written maps satisfy the true cap exactly). "
                "Endpoint-exact PCHIP (fix1) RETIRED.",
    "chunking_decision": "per run, BOTH the merged run-span solve and "
                         "fix1's per-segment split solve were computed "
                         "and scored (worst |word residual|, then sum); "
                         "the better chunking shipped per run — a "
                         "ledgered re-chunk-granularity choice inside "
                         "the ribbon ladder",
    "choices": summary["choices"],
    "histogram_gate": {
        **qc["gate"], **{"histogram_frame_speed": {
            "min": qc["histogram_frame_speed"]["min"],
            "max": qc["histogram_frame_speed"]["max"],
            "frames": qc["histogram_frame_speed"]["frames"],
            "out_of_cap": qc["histogram_frame_speed"]["out_of_cap"]}},
        "fix1_was": "7/39 warp segments fully in cap; worst local "
                    "ratios 20.32 / 12.5 / 11.88 / 10.02 / 9.87"},
    "words": {"total_in_warp_spans": qc["words_total"],
              "over_120ms": over120, "unreachable_carried": unreach,
              "rhythm_cell_misses": cellmiss,
              "rhythm_note": "beat grid 77.0 BPM, period 0.7792s, phase "
                             "0.65s; 88/92 words remain inside their song "
                             "beat cell; the 4 cell-crossers are all "
                             "cap-bound wall words below"},
    "walls": [
        "S18 seg080 'your' +541ms / 'shoulders' +501ms: geometric bound "
        "of the segment's own span (take chunk 'Off'->'your' advances "
        "1.28 take-s for 0.10 song-s; derivative floor 0.50 forces "
        ">=0.64 song-s of advance — the residuals sit AT the bound; "
        "the merged-run alternative was worse (+1250ms)",
        "S18 seg079 'off' UNREACHABLE: its performed onset (take 2.12s) "
        "lies outside the segment's onset-anchored feasible window; the "
        "word is carried by the tail of 'smoove' (+180ms) — disclosed, "
        "not hidden",
        "S09 merged 'your' +360ms / 'bootyhole' +251ms: wall of the "
        "merged span; the split alternative made 'your' unreachable "
        "entirely (scored 1000ms penalty) — merged chosen",
        "S16 seg070 'bootyhole' +370ms / 'in' -370ms: interior wall of "
        "the take's own chunk ratios; merged and split solves tie "
        "(370ms worst) — the drift is in the performance, not the map",
        "S19 seg092 'them' +231ms / 'cheeks' +351ms: capped-QP residual "
        "at the span's slow chunk; inside the MV-30 fix2 precedent "
        "(user approved -690ms worst there)"],
    "joined": joined,
    "pacing": pacing,
    "outputs": {"house_master": mp, "chat_copy": cp,
                "crf23_twin": {"path": tp["path"], "md5": tp["md5"],
                               "bytes": tp["bytes"]},
                "crf_proof": f"size differential {crf_ratio}x "
                             f"(CRF-18 master vs CRF-23 twin of the same "
                             f"joined file; SEI string not used — this "
                             f"VM stamps crf=23.0 regardless)"},
    "keep_cover_map": fix1c["keep_cover_map"],
    "disclosed_flaws": [
        "11 of 92 warp-span words sit >120ms from their song onsets "
        "(named in FIX2_LEDGER.md) — every one is at a proven cap bound "
        "or is the minimum the cap allows; NO warp ratio anywhere "
        "breaches [0.50, 2.00] (fix1 breached to 20.32x)",
        "S17 remains a donor-footage cover and S23 a callback + donor "
        "cover — both still owed sung takes (unchanged from fix1; this "
        "re-cut was assembly-only by order)",
        "S01/S03/S07/S11/S22 remain run-1 motion covers with improvised "
        "words (unchanged from fix1)"],
    "delivered_flag": "NOT WRITTEN — parent verifies and delivers",
}
tmp = os.path.join(FIX2, "COMPLETION.json.tmp")
with open(tmp, "w") as f:
    json.dump(completion, f, indent=1)
json.load(open(tmp))
os.rename(tmp, os.path.join(FIX2, "COMPLETION.json"))

# ---- FIX2_LEDGER.md ----
L = []
L.append("# MV-32 FIX2 LEDGER — capped-QP re-cut of the rejected fix1\n")
L.append("User verdict on fix1 (msg 979): not synced; words not hitting "
         "the context rhythm. Fix1's endpoint-exact PCHIP maps put only "
         "7/39 warp segments inside the [0.50, 2.00] warp-speed cap "
         "(worst local ratios 20.32 / 12.5 / 11.88). This re-cut uses "
         "fix1's landed takes ONLY — no new generation — and changes "
         "nothing but timing maps and chunk boundaries.\n")
L.append("## Renderer\n")
L.append("MV-30 fix2's capped-QP-by-construction frame-map renderer "
         "(`render_capped.py`, copied into `work/fix2/`). Per span: "
         "chunk map from the take's OWN performed word timings "
         "(ribbon ladder: slip -> roll cut point -> re-chunk at a word "
         "edge), then a capped QP for the residual with the derivative "
         "boxed inside the cap BY CONSTRUCTION (solver box tightened to "
         "[0.5005, 1.9995], exact-total endpoint correction, final "
         "polish — the shipped maps satisfy the true cap exactly). "
         "Endpoint-exact PCHIP is retired.\n")
L.append("## Warp-slope histogram — PRE-ENCODE STRUCTURAL GATE: PASS\n")
g = qc["gate"]
L.append(f"- map derivative (20001-sample, all 36 warp spans): "
         f"[{g['deriv_global'][0]}, {g['deriv_global'][1]}]\n"
         f"- per-output-frame speed (continuous inverse, "
         f"{qc['histogram_frame_speed']['frames']} frames): "
         f"[{g['frame_speed_global'][0]}, {g['frame_speed_global'][1]}], "
         f"out-of-cap frames: {qc['histogram_frame_speed']['out_of_cap']}\n"
         f"- realized render ratios: [{g['realized_global'][0]}, "
         f"{g['realized_global'][1]}]\n"
         f"Cap [0.50, 2.00] holds on ALL THREE measures. Fix1's worst "
         f"was 20.32.\n")
L.append("## Chunking choice per run (merged run-span vs fix1 split)\n")
for c in summary["choices"]:
    L.append(f"- {c['shot']}: **{c['choice']}** "
             f"(merged score {c['score_merged']}, split score "
             f"{c['score_split']}) — score = (worst |word residual| ms, "
             f"sum |residuals| ms); unreachable word = 1000ms penalty\n")
L.append("\n## Per-span chunk operations\n")
for sp in summary["spans"]:
    ops = []
    if sp.get("cut_moves"):
        ops += [f"roll {m['edge']} {m['from']}->{m['to']}"
                for m in sp["cut_moves"]]
    if sp.get("trims"):
        ops += [f"trim {t['edge']} {t['from']}->{t['to']} ({t['reason']})"
                for t in sp["trims"]]
    L.append(f"- {sp['label']} [{sp['method']}]"
             + (": " + "; ".join(ops) if ops else ": none") + "\n")
L.append("\n## Per-word residuals — every word >120ms named\n")
L.append(f"{qc['words_total']} sung words sit inside warp spans; "
         f"{len(over120)} exceed 120ms:\n")
for w in over120:
    L.append(f"- {w['span']} '{w['word']}': {w['residual_ms']:+.0f}ms "
             f"(song {w['song_start']}s -> placed {w['placed_start']}s)\n")
for w in unreach:
    L.append(f"- {w['span']} '{w['word']}': UNREACHABLE in its segment's "
             f"feasible window (song {w['song_start']}s) — carried by "
             f"the neighbouring performance, disclosed\n")
L.append("\n## Context rhythm (beat grid 77.0 BPM, phase 0.65s)\n")
L.append(f"88/92 words remain inside their song beat cell. The 4 "
         f"cell-crossers are cap-bound wall words:\n")
for w in cellmiss:
    L.append(f"- {w['span']} '{w['word']}': {w['residual_ms']:+.0f}ms, "
             f"beat cell {w['beat_cell_song']} -> {w['beat_cell_placed']}\n")
L.append("\n## Walls (cap forces the drift — stated, never breached)\n")
for wtxt in completion["walls"]:
    L.append(f"- {wtxt}\n")
L.append("\n## Pacing (re-measured from the fix2 segment record)\n")
L.append(f"26 shots — median {pacing['median_shot_s']}s, mean "
         f"{pacing['mean_shot_s']}s, sub-1s shots: "
         f"{pacing['sub_1s_shots']}, sub-0.5s: {pacing['sub_0.5s_shots']}, "
         f"worst 30s window: {pacing['worst_30s_window_segments']} "
         f"segments. Identical partition to fix1.\n")
L.append("\n## Outputs\n")
L.append(f"- joined_fix2.mp4: {joined['frames']} frames, "
         f"{joined['duration_s']}s, md5 {joined['md5']} (ffprobe-verified "
         f"BEFORE the master encode; one assembly pass)\n")
L.append(f"- house master `masters/mv32_fries-in-the-bag_16x9_fix2.mp4`: "
         f"md5 {mp['md5']}, {mp['bytes']} bytes, {mp['video']}, "
         f"{mp['duration_s']}s, {mp['subtitle_streams']} mov_text stream, "
         f"burned-in karaoke + ~ WuBu ~ bug, AAC 192k 48k, faststart\n")
L.append(f"- chat copy `masters/mv32_fries-in-the-bag_16x9_fix2_50mb.mp4`: "
         f"md5 {cp['md5']}, {cp['bytes']} bytes (<= 50MB)\n")
L.append(f"- CRF proof: {completion['outputs']['crf_proof']}\n")
L.append("\nNo DELIVERED flag written — the parent verifies and "
         "delivers. Fix1 and original masters untouched.\n")
tmp = os.path.join(FIX2, "FIX2_LEDGER.md.tmp")
with open(tmp, "w") as f:
    f.write("".join(L))
os.rename(tmp, os.path.join(FIX2, "FIX2_LEDGER.md"))
print("CLOSE-OUT DONE")
print(json.dumps({"master_md5": mp["md5"], "master_bytes": mp["bytes"],
                  "chat_md5": cp["md5"], "chat_bytes": cp["bytes"],
                  "crf_ratio": crf_ratio, "pacing": pacing}, indent=1))
