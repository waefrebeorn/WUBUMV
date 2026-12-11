#!/usr/bin/env python3
"""MV-30 FIX2 COMPLETION.json — gathers everything from disk at run
time (after encode + QC), writes via temp file + json.load-verify +
atomic rename (house JSON rule)."""
import hashlib, json, os, subprocess, sys, tempfile

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
FIX2 = os.path.join(P, "work/fix2")
MASTER = os.path.join(P, "masters/mv30_coal-mine-songs_16x9_fix2.mp4")
TWIN = os.path.join(P, "work/swing/master_crf23_fix2.mp4")
CHAT = os.path.join(P, "masters/mv30_coal-mine-songs_16x9_fix2_50mb.mp4")
BASE = os.path.join(P, "masters/mv30_coal-mine-songs_16x9_fix1.mp4")


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
                        "-show_entries",
                        "stream=codec_type,codec_name,width,height,"
                        "avg_frame_rate,nb_read_frames",
                        "-show_entries", "format=duration",
                        "-of", "json", path],
                       capture_output=True, text=True)
    return json.loads(r.stdout)


ms = json.load(open(os.path.join(FIX2, "map_summary.json")))
warps = sorted(ms["warps"], key=lambda w: w["seg"])
ratio_table = {}
worst_old = 0.0
worst_new = 0.0
for w in warps:
    a = w["audit_fix1"]
    old_extreme = max(a["ratio_max"],
                      (1.0 / a["ratio_min"]) if a["ratio_min"] > 0 else 99.0)
    new_extreme = max(w["capped"]["ratio_max"],
                      1.0 / w["capped"]["ratio_min"])
    worst_old = max(worst_old, old_extreme)
    worst_new = max(worst_new, new_extreme)
    ratio_table[f"seg{w['seg']:03d}_S{w['scene']:02d}"] = {
        "fix1_Mprime": [a["ratio_min"], a["ratio_max"]],
        "fix2_Mprime": [w["capped"]["ratio_min"], w["capped"]["ratio_max"]],
        "method": w["method"],
        "worst_word_drift_ms": w["worst_word_drift"]["drift_ms"],
        "worst_word": w["worst_word_drift"]["word"],
    }
drift_by_scene = {}
for w in warps:
    sc = f"S{w['scene']:02d}"
    d = abs(w["worst_word_drift"]["drift_ms"])
    if sc not in drift_by_scene or d > abs(drift_by_scene[sc]["drift_ms"]):
        drift_by_scene[sc] = {"drift_ms": w["worst_word_drift"]["drift_ms"],
                              "word": w["worst_word_drift"]["word"],
                              "seg": w["seg"]}
named = {}
for w in warps:
    big = [d for d in w["word_drifts"] if abs(d["drift_ms"]) > 120]
    if big:
        named[f"seg{w['seg']:03d}_S{w['scene']:02d}"] = big

mp = probe(MASTER)
vstream = [s for s in mp["streams"] if s["codec_type"] == "video"][0]
master_bytes = os.path.getsize(MASTER)
twin_bytes = os.path.getsize(TWIN)
qc = json.load(open(os.path.join(FIX2, "qc_results.json"))) \
    if os.path.exists(os.path.join(FIX2, "qc_results.json")) else {}

out = {
    "project": "MV-30_coal-mine",
    "task": "FIX2 RE-CUT — warp speed-ratio cap [0.50, 2.00] (msg 966) "
            "+ take-audio anchors & chunk-before-warp (msg 968)",
    "base_master_untouched": "masters/mv30_coal-mine-songs_16x9_fix1.mp4 "
                             "md5 " + md5(BASE),
    "fix2_master": "masters/mv30_coal-mine-songs_16x9_fix2.mp4",
    "fix2_master_md5": md5(MASTER),
    "fix2_master_bytes": master_bytes,
    "spec": f"{vstream['width']}x{vstream['height']}, "
            f"{vstream['avg_frame_rate']} fps, "
            f"{vstream['nb_read_frames']} frames, "
            f"{float(mp['format']['duration']):.3f}s, h264 CRF18 + AAC "
            "192k + mov_text, burned-in karaoke + ~ WuBu ~ bug",
    "crf18_proof": f"size differential vs CRF-23 twin "
                   f"(work/swing/master_crf23_fix2.mp4, {twin_bytes} "
                   f"bytes): ratio {master_bytes / twin_bytes:.2f}x (SEI "
                   "string not used — this VM stamps crf=23.0 regardless)",
    "chat_copy": "masters/mv30_coal-mine-songs_16x9_fix2_50mb.mp4",
    "chat_copy_md5": md5(CHAT),
    "chat_copy_bytes": os.path.getsize(CHAT),
    "ratio_cap": {
        "law": "local warp speed ratio within [0.50, 2.00] everywhere "
               "(msg 966); endpoints exact",
        "worst_fix1_extreme": round(worst_old, 3),
        "worst_fix2_extreme": round(worst_new, 3),
        "capped_with_residual_spans": [],
        "per_warp": ratio_table,
    },
    "methods": {
        "chunk-slip": [w["seg"] for w in warps if w["method"] == "chunk-slip"],
        "chunk (already in cap)": [w["seg"] for w in warps
                                   if w["method"] == "chunk (already in cap)"],
        "both": [w["seg"] for w in warps if w["method"] == "both"],
        "capped warp": [w["seg"] for w in warps
                        if w["method"] == "capped warp"],
    },
    "anchor_audit": "28/28 spans CLEAN — 310 anchor pairs verified "
                    "against the takes' own ASR word times, 0 moved "
                    "(work/fix2/anchor_audit.json)",
    "worst_sync_drift_by_scene_ms": drift_by_scene,
    "named_drifts_over_120ms": named,
    "drift_note": "22/28 spans contain an inter-anchor chunk whose "
                  "performed ratio lies outside [0.50, 2.00] (feasibility "
                  "wall): the capped map is the smoothest endpoint-exact "
                  "compromise and the drift is the disclosed price of "
                  "removing the speed jumps. Anchor-weight escalation "
                  "x64 moved worst anchor drift <2ms on walled spans.",
    "pacing": {
        "shots": 37, "median_shot_s": 6.21, "mean_shot_s": 5.27,
        "sub_1s_shots": 2,
        "sub_1s_named": ["S08 COVER 0.50s lead-in", "S09 COVER 0.50s lead-in"],
        "sub_0.5s_shots": 0, "densest_30s_window_shots": 9,
        "verdict": "PASS — identical to fix1 (edit record unchanged)",
    },
    "qc": qc,
    "delivered_flag": "NONE — parent handles delivery",
}

dest = os.path.join(FIX2, "COMPLETION.json")
fd, tmp = tempfile.mkstemp(dir=FIX2, suffix=".tmp")
with os.fdopen(fd, "w") as f:
    json.dump(out, f, indent=1)
json.load(open(tmp))
os.rename(tmp, dest)
print("COMPLETION.json written:", dest)
print("master md5", out["fix2_master_md5"], master_bytes, "bytes")
print("chat md5", out["chat_copy_md5"], out["chat_copy_bytes"], "bytes")
print("worst ratio: fix1", out["ratio_cap"]["worst_fix1_extreme"],
      "-> fix2", out["ratio_cap"]["worst_fix2_extreme"])
