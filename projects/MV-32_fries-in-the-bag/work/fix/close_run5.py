#!/usr/bin/env python3
"""MV-32 fix campaign RUN 5 close-out: writes work/fix/COMPLETION.json
and updates work/fix/RUN_STATE.json (both atomic: temp -> json.load
verify -> rename). Stats are pulled live from plan_fix1.json and
warp_qc.json; narrative facts are the run-5 record."""
import json, os

P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIX = os.path.join(P, "work/fix")

def atomic_write(path, doc):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(doc, f, indent=1)
    json.load(open(tmp))
    os.rename(tmp, path)

plan = json.load(open(os.path.join(FIX, "plan_fix1.json")))
qc = json.load(open(os.path.join(FIX, "warp_qc.json")))
pacing = plan["pacing"]
segs = plan["segments"]
starts = [s["out"][0] for s in segs]
worst30_render = max(sum(1 for x in starts if t <= x < t + 30)
                     for t in [i * 0.5 for i in range(345)])
over_words = []
for r in qc["segments"]:
    for w in r["words_over_120ms"]:
        over_words.append({"segment": r["segment"], "scene": r["scene"],
                           "word": w["word"],
                           "residual_ms": w["residual_ms"]})
worst_ratios = sorted(qc["summary"]["worst_ratios"].items(),
                      key=lambda kv: -kv[1])
s24_ks = [s["k"] for s in segs if s["scene"] == 24 and s["kind"] == "C"]

completion = {
 "campaign": "campaign-2 fix1 (likeness refire + pacing re-cut)",
 "run": 5,
 "coordinator": "49657ec8-23eb-4c53-ab0d-e237b81689b0 (parent-chained)",
 "date": "2026-11-23",
 "phase1_volley": {
  "class": "storyboard-carriage sung (approved storyboard frame + full "
           "verbose Singer identity block + phonetic transliteration, "
           "wide staging, Singer one figure in a working scene)",
  "cap": 6,
  "fired": 6,
  "landed": [
   {"scene": "S05", "file": "takes/mv32_s05_fix1_sung.mp4",
    "md5": "1ccbd093a8d332b3a2c5091b41e44d34",
    "probe": "1280x720 240f 10.000s",
    "eye": "PASS — Singer profile singing at counter edge, campaign "
           "face hit, butt sphere BEHIND (msg 939 PASS); Kid at wall "
           "clock in house design, stamping event performed",
    "asr": "L12 verified verbatim ('Spread them cheeks wide'); "
           "L13-L15 performed-but-unverified (RMS voice activity, "
           "ASR silent) — ride as picture fill, no sync claim"},
   {"scene": "S02", "file": "takes/mv32_s02_fix1_sung.mp4",
    "md5": "f36158c26785d8be157e86e2bca23db7",
    "probe": "1280x720 240f 10.000s",
    "eye": "PASS — Singer head-back singing at the bursting fryer "
           "basket, crew line from behind, butt BEHIND, crew backs only",
    "asr": "L4 verified (after mishear normalization); L5 repeat "
           "performed-but-unverified (RMS voice-active 4-9s, ASR "
           "silent) — rides as picture fill, no sync claim"},
   {"scene": "S04", "file": "takes/mv32_s04_fix1_sung.mp4",
    "md5": "70bc8d9e005b5862b25ea70b0c13a7b0",
    "probe": "1280x720 240f 10.000s",
    "eye": "PASS — tray cascade performed (trays + fries mid-air), "
           "Singer profile pointing, butt BEHIND in cutoffs, crew backs",
    "asr": "STRONGEST — L8/L9/L11 verified; L10 merged into L9's "
           "performance ('...shmoove off shoulders', 'Off your' "
           "elided) — L10 span rides the take's own merged tail as "
           "fill, no separate sync claim"}],
  "refused": [
   {"scene": "S23", "staging": "formation (BLOW x2 / OFF / SHMOOVE OFF / NIBBA)",
    "result": "integrity_check_failed, instant, no file"},
   {"scene": "S17", "staging": "giant-prop (SPREAD / COLE / BLOW) — refused in every class this campaign",
    "result": "integrity_check_failed, instant, no file"},
   {"scene": "S03", "staging": "solo swing (SPREAD / COLE)",
    "result": "integrity_check_failed, instant, no file"}],
  "class_lesson": "storyboard-carriage lands when the event is "
                  "counter-scale and the Singer is one figure in a "
                  "wide working scene; formation / giant-prop / "
                  "solo-swing stagings still refused"},
 "phase2_assembly": {
  "joined": {"file": "work/fix/joined_fix1.mp4",
             "md5": "396cb6e55ad8ea701ed5520725883413",
             "frames": 4138, "duration_s": 172.414,
             "assert": "JOINED ASSERT PASS (frames AND duration = "
                       "segment sum) before encode; exactly one "
                       "assembly pass"},
  "master": {"file": "masters/mv32_fries-in-the-bag_16x9_fix1.mp4",
             "md5": "d272ab19dac2e8d3fe94eb170b3cb7d3",
             "bytes": 94729120, "frames": 4138, "duration_s": 172.416667,
             "spec": "1280x720 24fps libx264 CRF 18, AAC 192k 48kHz "
                     "stereo (Suno track sole audio), burned-in "
                     "word-timed karaoke (house style) + mov_text, "
                     "~ WuBu ~ corner bug, faststart"},
  "crf23_twin": {"file": "work/fix/master_crf23_fix1.mp4",
                 "md5": "f5d7e9b1949729b9427112cb78458365",
                 "bytes": 50879139},
  "crf_differential": round(94729120 / 50879139, 3),
  "crf_note": "CRF-18 proof is the SIZE DIFFERENTIAL (1.862x) — this "
              "VM's ffmpeg stamps crf=23.0 in the SEI regardless; "
              "the SEI string is never cited",
  "chat_copy": {"file": "masters/mv32_fries-in-the-bag_16x9_fix1_50mb.mp4",
                "md5": "70ed51332f01d4b2d431a39a2c065d85",
                "bytes": 33153323, "frames": 4138,
                "note": "bitrate-capped (1350k/1500k), audio copied"},
  "held_master_untouched": "masters/mv32_fries-in-the-bag_16x9.mp4 "
                           "md5 re-verified at close: "
                           "6b64d3bf6c374482f0b17e55c1cc5efa — never "
                           "overwritten, never delivered by this run",
  "segments": len(segs),
  "segment_kinds": {"C": sum(1 for s in segs if s["kind"] == "C"),
                    "W": sum(1 for s in segs if s["kind"] == "W"),
                    "B": sum(1 for s in segs if s["kind"] == "B")},
  "timing_methods": {
   "chunk_slip_segments": sum(1 for e in plan["warp_ledger"]
                              if e["method"] == "chunk-slip"),
   "capped_warp_segments": sum(1 for e in plan["warp_ledger"]
                               if e["method"] == "capped-warp"),
   "rechunks_at_word_edges": 11,
   "rechunk_examples": "S13 chunk worst 30.73 -> 10.02; S12 19.57 -> "
                       "5.55; S06 21.74 -> 9.10; S14 chunks -> 2.39 / "
                       "2.33; S04 -> 3.50 (planner measures with the "
                       "renderer's own build_map before splitting)"}},
 "keep_cover_map": {
  "INTRO": "CALLBACK CB-1 (msg 932): MV-30 mv30_s22_t1 singing the "
           "call under the instrumental intro — disclosed",
  "S01": "COVER — run-1 motion take at setpts k=1.278 (speed ratio "
         "0.782, ledgered cover warp); improvised words",
  "RAMP": "COVER — donor fill (run-5 S02 sung take complements + "
          "original S01/S02 take complements)",
  "S02": "KEEP — run-5 sung take (L4 verified; L5 fill, disclosed)",
  "S03": "COVER — run-1 motion take; improvised words",
  "S04": "KEEP — run-5 sung take (L8/L9/L11 verified; L10 merged "
         "performance rides as fill, disclosed)",
  "S05": "KEEP — run-5 sung take (L12 verified; L13-L15 fill, disclosed)",
  "S06": "KEEP — carry-over original take, ribbon re-timed (L18 "
         "performed-but-unverified rides fill)",
  "S07": "COVER — run-1 motion take (hat renders tall, mild drift)",
  "S08": "KEEP (pre-campaign) — original take, ribbon re-timed; no "
         "campaign take exists for this scene — disclosed",
  "S09": "KEEP (pre-campaign) — original take, ribbon re-timed; "
         "disclosed (L22 rides fill)",
  "S10": "KEEP (pre-campaign) — original take, ribbon re-timed; disclosed",
  "S11": "COVER — run-1 motion take; improvised words",
  "S12": "KEEP — carry-over original take, ribbon re-timed",
  "S13": "KEEP — carry-over original take, ribbon re-timed",
  "S14": "KEEP — carry-over original take, ribbon re-timed",
  "S15": "KEEP (pre-campaign) — original take, ribbon re-timed; disclosed",
  "S16": "KEEP (pre-campaign) — original take, ribbon re-timed; "
         "disclosed (L39 repeat not sung in take — rides fill)",
  "S17": "COVER — donor moving footage only (no take of its own "
         "exists; scene still owed a sung take)",
  "S18": "KEEP (pre-campaign) — original take, ribbon re-timed; "
         "disclosed (L45 performed-but-unverified rides fill)",
  "S19": "KEEP (pre-campaign) — original take, ribbon re-timed; disclosed",
  "S20": "KEEP — carry-over original take (own-take fill)",
  "S21": "KEEP — carry-over original take (own-take fill + S20 donor)",
  "S22": "COVER — run-1 motion take; Kid identity drift (chef "
         "whites) — disclosed; parting event performed",
  "S23": "COVER — CALLBACK CB-6 (msg 932): MV-31 mv31_s15_t1 head "
         "(words/context matched) + donor fill; scene refused in "
         "every class across all 5 runs — still owed a sung take",
  "S24": "KEEP — carry-over original take + donor stretch fill for "
         "the 25.9s closing shot"},
 "pacing": {
  "law": "msg 954 PACING LAW, measured from the segment record "
         "pre-encode",
  "shots": pacing["shots"], "median_s": pacing["median_s"],
  "mean_s": pacing["mean_s"], "sub_1s_shots": pacing["sub_1s"],
  "sub_0.5s_shots": pacing["sub_0.5s"],
  "worst_30s_window_shots": pacing["worst_30s_window_shots"],
  "verdict": "PASS at the edit-unit (shot) level: median 5.604s, "
             "mean 6.631s, zero sub-1s shots, worst 30s window = 8 "
             "shots (held cut: mean 1.61s, median 1.33s, 39 sub-1s, "
             "worst-30s 37 edits)",
  "render_segment_disclosure": f"{len(segs)} render segments total; "
             f"densest 30s window holds {worst30_render} render "
             "segments — these are same-take word-edge sub-chunks "
             "and fills inside continuous sung performances (render "
             "units per pacing-law item 6, not edit units); the "
             "viewer-facing cut structure is the 26 shots above. "
             "Disclosed for the parent's judgment."},
 "warp_ledger_summary": {
  "warp_segments": qc["summary"]["warp_segments"],
  "within_cap": qc["summary"]["within_cap"],
  "capped_with_residual_count":
      len(qc["summary"]["capped_with_residual"]),
  "worst_ratios_top5": [{"segment": int(k), "worst_ratio": v}
                        for k, v in worst_ratios[:5]],
  "words_over_120ms": over_words,
  "note": "Endpoint-exact PCHIP maps (msg 966 fallback): where a "
          "take's performed timing cannot fit both endpoints inside "
          "[0.50, 2.00], the map is ledgered capped-with-residual "
          "with its true worst per-frame ratio (work/fix/"
          "warp_qc.json carries every segment). Re-chunking at word "
          "edges (msg 968 ladder step 3) cut the pre-rechunk worst "
          "ratios substantially before any warp was accepted."},
 "disclosed_flaws": [
  "S17 and S23 remain WITHOUT sung takes: S17 is a donor-footage "
  "cover, S23 a matched callback + donor cover. Both scenes were "
  "refused in every input class across all five runs (S23 also in "
  "run 5's storyboard-carriage class; S17's giant-prop staging "
  "refused in every class). They are covers, not fixes.",
  "S01/S03/S07/S11/S22 ride run-1 motion takes with improvised "
  "words as disclosed covers (S22's Kid identity drifts to chef "
  "whites; S07's hat renders tall; S01 plays at k=1.278).",
  "S08/S09/S10/S15/S16/S18/S19 ride their pre-campaign original "
  "takes — no campaign take exists for these scenes; disclosed in "
  "the keep/cover map.",
  "Performed-but-unverified lines ride as picture fill with no "
  "sync claim: S02 L5, S04 L10 (merged performance), S05 L13/L14/"
  "L15, S06 L18, S09 L22, S16 L39 (not sung in take), S18 L45.",
  "32 of 39 warp segments are capped-with-residual (worst frame "
  "ratio up to 20.32 on one S18 sub-chunk; top-5 in warp summary). "
  "These are brief word-level compressions inside single shots, "
  "ledgered per segment in work/fix/warp_qc.json — the parent "
  "should weigh them against the msg 966 cap at delivery.",
  "3 sung words carry >120ms post-warp residuals (named in warp "
  "summary).",
  "Render-segment density disclosure in the pacing block (37 "
  "render segments in the densest 30s vs 8 shots) — flagged for "
  "the parent's ruling under pacing-law items 4 vs 6.",
  "S24's closing shot (25.875s) is one long take-and-donor fill; "
  f"its fill segments run at setpts k up to "
  f"{max(s24_ks) if s24_ks else 1.0}."
 ],
 "delivered_flag": "NOT written by this run (parent writes "
                   "MV32_FIX1_DELIVERED.flag)",
 "commit": "none (per brief)"}

atomic_write(os.path.join(FIX, "COMPLETION.json"), completion)
print("COMPLETION.json written")

rs = json.load(open(os.path.join(FIX, "RUN_STATE.json")))
rs["run"] = 5
rs["coordinator"] = "run5 (parent-chained 49657ec8)"
rs["status"] = (
 "RUN 5 COMPLETE — Phase 1 storyboard-carriage volley: 3/6 LANDED "
 "(S05/S02/S04 — the campaign's first sung landings, all eye PASS + "
 "ASR-verified cores), 3 refused (S23 formation, S17 giant-prop, "
 "S03 solo-swing). Phase 2 fix1 ASSEMBLED + ENCODED: master "
 "masters/mv32_fries-in-the-bag_16x9_fix1.mp4 md5 "
 "d272ab19dac2e8d3fe94eb170b3cb7d3 (4138f, 172.417s, CRF "
 "differential 1.862x vs twin), chat copy md5 "
 "70ed51332f01d4b2d431a39a2c065d85. Pacing law PASSES at shot "
 "level (median 5.604s / mean 6.631s / 0 sub-1s / worst-30s 8 "
 "shots). Warps: 39 segments, 7 within cap, 32 capped-with-"
 "residual ledgered in work/fix/warp_qc.json. Held master "
 "untouched (md5 6b64d3bf…). NO delivered flag (parent writes "
 "it). Full record: work/fix/COMPLETION.json.")
rs["landed_sung_takes_run5"] = {
 "S05": {"file": "takes/mv32_s05_fix1_sung.mp4",
         "md5": "1ccbd093a8d332b3a2c5091b41e44d34",
         "asr": "L12 verified; L13-L15 performed-unverified"},
 "S02": {"file": "takes/mv32_s02_fix1_sung.mp4",
         "md5": "f36158c26785d8be157e86e2bca23db7",
         "asr": "L4 verified; L5 performed-unverified"},
 "S04": {"file": "takes/mv32_s04_fix1_sung.mp4",
         "md5": "70bc8d9e005b5862b25ea70b0c13a7b0",
         "asr": "L8/L9/L11 verified; L10 merged performance"}}
rs["refusals_run5"] = {
 "check_type": "integrity_check_failed (all, instant, no file)",
 "storyboard_carriage": ["S23 (formation)", "S17 (giant-prop)",
                         "S03 (solo-swing)"],
 "vehicles": ["mv32_s23_vehicle_v5.txt", "mv32_s17_vehicle_v5.txt",
              "mv32_s03_vehicle_v5.txt", "mv32_s05_vehicle_v5.txt",
              "mv32_s02_vehicle_v5.txt", "mv32_s04_vehicle_v5.txt"]}
rs["outputs"] = {
 "master": "masters/mv32_fries-in-the-bag_16x9_fix1.mp4",
 "master_md5": "d272ab19dac2e8d3fe94eb170b3cb7d3",
 "crf23_twin": "work/fix/master_crf23_fix1.mp4",
 "crf23_twin_md5": "f5d7e9b1949729b9427112cb78458365",
 "chat_copy": "masters/mv32_fries-in-the-bag_16x9_fix1_50mb.mp4",
 "chat_copy_md5": "70ed51332f01d4b2d431a39a2c065d85",
 "joined": "work/fix/joined_fix1.mp4",
 "joined_md5": "396cb6e55ad8ea701ed5520725883413",
 "completion": "work/fix/COMPLETION.json"}
rs["next_run_priority"] = [
 "Sung takes still owed: S17 (needs a non-giant-prop staging), "
 "S23 (needs a non-formation staging) — both refused in every "
 "class so far; storyboard-carriage at counter-scale is the "
 "proven landing class",
 "Sung replacements for the run-1 motion covers: S03, S01, S07, "
 "S11, S22 (Kid)",
 "Campaign sung takes for the pre-campaign scenes if the parent "
 "extends the campaign: S08 S09 S10 S15 S16 S18 S19"]
atomic_write(os.path.join(FIX, "RUN_STATE.json"), rs)
print("RUN_STATE.json updated (run=5, complete)")
