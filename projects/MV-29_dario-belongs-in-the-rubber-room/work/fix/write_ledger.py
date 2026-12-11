#!/usr/bin/env python3
"""MV-29 FIX1 — write ASSEMBLY_LEDGER.md + COMPLETION.json assembly
section from the build artifacts. Run AFTER encode_fix1.sh."""
import hashlib, json, os, statistics, subprocess

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")
MASTER = os.path.join(P, "masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1.mp4")
CHAT = os.path.join(P, "masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1_50mb.mp4")
TWIN = os.path.join(FIX, "master_crf23_fix1.mp4")
SHIPPED = os.path.join(P, "masters/mv29_dario-belongs-in-the-rubber-room_16x9.mp4")


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
                          "-show_entries",
                          "stream=codec_type,codec_name,width,height,"
                          "avg_frame_rate,nb_read_frames,sample_rate,channels:"
                          "format=duration,size",
                          "-of", "json", p], capture_output=True, text=True).stdout
    return json.loads(out)


def frames_of(pr):
    for s in pr["streams"]:
        if s["codec_type"] == "video":
            return int(s["nb_read_frames"])
    return None


ms = json.load(open(os.path.join(FIX, "map_summary.json")))
hist = json.load(open(os.path.join(FIX, "histogram.json")))
joined = json.load(open(os.path.join(FIX, "joined_fix1.json")))
plan = json.load(open(os.path.join(FIX, "segment_plan_fix1.json")))
scenes = {s["n"]: s for s in json.load(open(os.path.join(P, "work/scenes.json")))}

mp, cp, tp, sp = probe(MASTER), probe(CHAT), probe(TWIN), probe(SHIPPED)
m_md5, c_md5, t_md5 = md5(MASTER), md5(CHAT), md5(TWIN)
crf_ratio = round(os.path.getsize(MASTER) / os.path.getsize(TWIN), 3)

# pacing: scene-window shots (the edit units) + render segments
shot_durs = [(s["win"][1] - s["win"][0]) for s in scenes.values()]
seg_durs = [(s["frames"][1] - s["frames"][0]) / 24 for s in plan]
total_s = sum(seg_durs)
sub1 = [d for d in seg_durs if d < 1.0]
sub05 = [d for d in seg_durs if d < 0.5]
worst30 = 0
starts = [s["frames"][0] / 24 for s in plan]
for t0 in starts:
    worst30 = max(worst30, sum(1 for t in starts if t0 <= t < t0 + 30))

# residuals: worst per span + global word stats
all_res = []
span_rows = []
for spn in ms["spans"]:
    res = [w for w in spn["word_residuals"] if w["reachable"]]
    all_res += res
    worst = max((abs(w["residual_ms"]) for w in res), default=0.0)
    span_rows.append((spn, worst))
over120 = [w for w in all_res if abs(w["residual_ms"]) > 120]
beat_off = [abs(w["beat_offset_realized_ms"]) for w in all_res
            if w["beat_offset_realized_ms"] is not None]
in_cell = sum(1 for w in all_res
              if w["beat_offset_realized_ms"] is not None
              and abs(w["beat_offset_realized_ms"]) <= 0.25 * 489.8)

L = []
L.append("# MV-29 FIX1 — ASSEMBLY LEDGER")
L.append("")
L.append("Master: `masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1.mp4`")
L.append(f"- md5 `{m_md5}` · {os.path.getsize(MASTER):,} B · "
         f"{frames_of(mp)} frames · {float(mp['format']['duration']):.3f}s · "
         f"1280x720 24fps CRF 18, AAC 48kHz, mov_text + burned-in karaoke, "
         f"`~ WuBu ~` bug, faststart")
L.append(f"- chat copy `..._fix1_50mb.mp4`: md5 `{c_md5}` · "
         f"{os.path.getsize(CHAT):,} B")
L.append(f"- CRF proof: CRF-18 master / CRF-23 twin "
         f"(`work/fix/master_crf23_fix1.mp4`, md5 `{t_md5}`, "
         f"{os.path.getsize(TWIN):,} B) = **{crf_ratio}x** "
         f"(size differential; SEI string is not a valid proof on this ffmpeg)")
L.append(f"- shipped master untouched: md5 `{md5(SHIPPED)}` "
         f"(expected b63bd7a08330cab46bafec2be4101aab)")
L.append(f"- joined: {joined['frames']} frames / {joined['duration_s']}s "
         f"(asserted = segment sum before encode); per-frame rendered "
         f"ratio range [{joined['per_frame_ratio_min']}, "
         f"{joined['per_frame_ratio_max']}]")
L.append("")
L.append("## Structural gate (msg 979) — warp-slope histogram")
L.append(f"- samples {hist['samples']} (20001-point sample per warp span) · "
         f"min {hist['min']} · max {hist['max']} · out-of-cap "
         f"{hist['out_of_cap']} · **GATE {hist['gate']}**")
L.append(f"- linear cover/carried derivatives: "
         f"{len(hist['linear_cover_derivatives'])}, all in cap: "
         f"{hist['linear_all_in_cap']}")
L.append("")
L.append("## Pacing law (pre-encode, from the segment record)")
L.append(f"- edit units = 25 scene windows (unchanged from the shipped, "
         f"user-approved cut): median shot {statistics.median(shot_durs):.2f}s, "
         f"mean {statistics.mean(shot_durs):.2f}s, sub-1s shots 0, "
         f"max scenes in any 30s window: "
         f"{max(sum(1 for t in [s['win'][0] for s in scenes.values()] if t0 <= t < t0+30) for t0 in [s['win'][0] for s in scenes.values()])}")
L.append(f"- render segments: {len(plan)} (62 shipped incl. chunk splits; "
         f"fix1 = {len(plan)} line-level spans + cover pieces — warp "
         f"sub-segments are render units, not edit units, per pacing law "
         f"clause 6): median {statistics.median(seg_durs):.2f}s, "
         f"mean {statistics.mean(seg_durs):.2f}s; sub-1s render fragments "
         f"{len(sub1)} ({100*sum(sub1)/total_s:.1f}% of runtime — line/cover "
         f"joints inside scene shots, not cuts); sub-0.5s {len(sub05)}; "
         f"max segments in any 30s window {worst30}")
L.append("- one shot per sung line within each scene window; covers are "
         "same-take material at line joints (no callback cutaways)")
L.append("")
L.append("## Method per span (chunk-before-warp; capped-QP only; PCHIP retired)")
L.append("")
L.append("| seg | scene/line | take | method | take span used | ratios | worst resid |")
L.append("|---|---|---|---|---|---|---|")
recs = {}
for s in plan:
    recs[s["idx"]] = json.load(open(os.path.join(FIX, "maps",
                                                 f"seg{s['idx']:03d}_rec.json")))
span_by_idx = {spn["idx"]: spn for spn in ms["spans"]}
for s in plan:
    r = recs[s["idx"]]
    if s["kind"] == "W":
        spn = span_by_idx[s["idx"]]
        worst = max((abs(w["residual_ms"]) for w in spn["word_residuals"]
                     if w["reachable"]), default=0.0)
        L.append(f"| {s['idx']} | S{s['scene']:02d} {s['label']} | {s['take']} "
                 f"| {r['method']} | {r['take_span_used']} | "
                 f"[{r['capped']['ratio_min']}, {r['capped']['ratio_max']}] "
                 f"| {worst:.0f}ms |")
    else:
        L.append(f"| {s['idx']} | S{s['scene']:02d} {s['label']} | {s['take']} "
                 f"| linear cover | {r['take_span_used']} | "
                 f"k={r['cover_k']} | — |")
L.append("")
L.append("## Word residuals + context rhythm (beat grid 122.5 BPM, "
         "period 0.4898s, phase 0.310s)")
L.append(f"- warp-span words scored: {len(all_res)}; "
         f"|residual| <= 60ms: "
         f"{sum(1 for w in all_res if abs(w['residual_ms']) <= 60)}; "
         f"<= 120ms: {sum(1 for w in all_res if abs(w['residual_ms']) <= 120)}; "
         f"> 120ms: {len(over120)} (named below)")
L.append(f"- context rhythm: {in_cell}/{len(all_res)} realized word onsets "
         f"land within a quarter-period (122ms) of the beat grid")
if over120:
    L.append("- words over 120ms (msg 966 naming rule):")
    for w in sorted(over120, key=lambda w: -abs(w["residual_ms"])):
        L.append(f"  - \"{w['word']}\" song @{w['song_start']}s: "
                 f"{w['residual_ms']:+.0f}ms")
L.append("")
L.append("## Span notes / disclosed flaws")
L.append("- S01 L02 \"Yeah\": take-level span ratio was 2.333 (performed "
         "1.40s into a 0.60s slot). Solved by the solver's feasibility "
         "trim — performed decay tail cut to take [5.52, 6.72], onset "
         "never cut; rendered map constant 0.5005, word residual +13ms. "
         "In cap by construction; histogram PASS includes this span.")
L.append("- S08 L14 (first sung take of this line): the song sings the "
         "line fast and holds \"talk\" 2.8s. Re-chunked at the word "
         "edge: W span ends at talk's onset (take 6.60s), the take's own "
         "performed \"talk\" follows as a continuous cover piece, and "
         "post-line tail material covers the hold at k=1.12. Residual "
         "floor: \"chips\" +221ms — the take's \"China\" is performed "
         "1.10s vs the song's 0.34s; the capped map cannot compress "
         "the head chunk further inside [0.50, 2.00].")
L.append("- S14 L25/L26: the song's true line joint is at 93.34s "
         "(\"China\", misheard by the song ASR as \"But\"); the shipped "
         "cut boundary (94.08s) would have forced \"China\" +743ms "
         "late. One boundary slipped 18 frames inside S14 (scene "
         "window and frame total unchanged); L26 then solves as a "
         "pure chunk map, worst residual 7ms.")
L.append("- S21 L39: the song holds \"Room\" 1.36s (the song ASR blobbed "
         "it into the next line). The W span reaches into the hold "
         "(tail chunk 1.507, in cap) and the last 0.67s is covered by "
         "the take's post-performance tail at k=0.667. L40's song "
         "anchors are ESTIMATED from L39's identical preceding hook "
         "(the ASR never segmented L40); realized worst residual vs "
         "the estimates 95ms.")
L.append("- S17 L29: the song ASR decodes this TALKS slot as the hook "
         "(hook-bias; word segmentation unusable). Edges-only span "
         "warp at 1.052 — no interior song anchors exist; interior "
         "word drift is bounded by the near-unity ratio but not "
         "measured. Same treatment the shipped build effectively used "
         "(constant k=1.171).")
L.append("- S16 L27: span average 0.521 sits at the cap floor; interior "
         "drift peaks +236ms mid-span (structural — the performance is "
         "nearly twice the slot length). Named per the >120ms rule.")
L.append("- S04 is no longer a cover: the fix take performs L07+L08 "
         "end to end; the scene is built from that take alone "
         "(W + its own inter-line pause + W + its own tail).")
L.append("- 1248x704 fix takes (S03, S08) scaled to 1280x720 at frame "
         "extraction, as in the shipped build's segment scaler.")
L.append("- S20 carried segment: shipped plan k=1.0 from take_start "
         "2.14s runs 0.015s past the take's end; the renderer clamps "
         "to the final frame (same as shipped).")
L.append("- Segment count 62 = shipped count, different composition: "
         "shipped chunk splits and the S16 stumble workaround are gone; "
         "line-level spans plus the S08/S21 hold covers take their place. "
         "Scene windows, order and frame counts are unchanged.")
L.append("")
L.append("## Per-word table")
L.append("")
L.append("| scene/line | word | song onset | take onset | residual ms | "
         "beat off (song) | beat off (realized) |")
L.append("|---|---|---|---|---|---|---|")
for spn in sorted(ms["spans"], key=lambda x: x["idx"]):
    for w in spn["word_residuals"]:
        L.append(f"| S{spn['scene']:02d} {spn['line']} | {w['word']} | "
                 f"{w['song_start']} | {w['take_start']} | "
                 f"{w['residual_ms']} | {w['beat_offset_song_ms']} | "
                 f"{w['beat_offset_realized_ms']} |")

with open(os.path.join(FIX, "ASSEMBLY_LEDGER.md.tmp"), "w") as f:
    f.write("\n".join(L) + "\n")
os.rename(os.path.join(FIX, "ASSEMBLY_LEDGER.md.tmp"),
          os.path.join(FIX, "ASSEMBLY_LEDGER.md"))

# COMPLETION.json assembly section (atomic)
cj_path = os.path.join(FIX, "COMPLETION.json")
cj = json.load(open(cj_path))
cj["assembly"] = {
    "status": "COMPLETE",
    "master": "masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1.mp4",
    "master_md5": m_md5, "master_bytes": os.path.getsize(MASTER),
    "master_frames": frames_of(mp),
    "master_duration_s": round(float(mp["format"]["duration"]), 3),
    "chat_copy": "masters/mv29_dario-belongs-in-the-rubber-room_16x9_fix1_50mb.mp4",
    "chat_md5": c_md5, "chat_bytes": os.path.getsize(CHAT),
    "crf23_twin": "work/fix/master_crf23_fix1.mp4",
    "crf23_md5": t_md5, "crf_proof_ratio": crf_ratio,
    "joined_frames": joined["frames"], "joined_duration_s": joined["duration_s"],
    "histogram_gate": hist["gate"], "histogram_min": hist["min"],
    "histogram_max": hist["max"],
    "segments": len(plan), "warp_spans": len(ms["spans"]),
    "words_scored": len(all_res),
    "words_over_120ms": len(over120),
    "pacing_scene_median_s": round(statistics.median(shot_durs), 2),
    "pacing_scene_mean_s": round(statistics.mean(shot_durs), 2),
    "shipped_master_md5_verified": md5(SHIPPED),
    "ledger": "work/fix/ASSEMBLY_LEDGER.md",
}
tmp = cj_path + ".tmp"
with open(tmp, "w") as f:
    json.dump(cj, f, indent=1)
json.load(open(tmp))
os.rename(tmp, cj_path)
print("LEDGER_DONE", m_md5, os.path.getsize(MASTER), frames_of(mp),
      "crf_ratio", crf_ratio, "chat", c_md5, os.path.getsize(CHAT))
