#!/usr/bin/env python3
"""MV-30 FIX2 — step A (msg 968): take-audio anchor audit.

For every WARP span in plan_v3_fix1.json, verify each plan take_word
against the take's OWN ASR record (campaign files on disk). Where a
plan take_word cannot be found in the take ASR (same normalized
token, |dStart| <= 0.06s), flag it. Then recompute the pairing from
the take ASR alone (difflib over normalized tokens, plan_build's
norm table + transliteration extensions) and report every anchor
that moves. Output: work/fix2/anchor_audit.json + stdout table.
Read-only w.r.t. the plan; the recompute is consumed by the map
builder only where it differs.
"""
import difflib, json, os, re

P = os.path.expanduser("~/workspace/wubutv-network/musicvideo/MV-30_coal-mine")
SWING = os.path.join(P, "work/swing")

NORM_EXTRA = {"woody": "booty", "shmooove": "smoov"}


def norm(w):
    w = re.sub(r"[^a-z0-9]", "", str(w).lower().strip())
    base = {"move": "smoov", "smooth": "smoov", "smoove": "smoov",
            "smoogers": "smoov", "shits": "shit", "all": "off",
            "coal": "cold", "wild": "wire", "why": "wire",
            "shoot": "super", "blood": "mind", "judged": "judge",
            "callin": "calling", "callan": "calling",
            "1": "one", "4": "pointfour"}.get(w, w)
    return NORM_EXTRA.get(base, base)


def words_of(obj):
    """Normalize an ASR record value to [(token, start, end)]."""
    out = []
    if isinstance(obj, list):
        for w in obj:
            if not isinstance(w, dict):
                continue
            tok = w.get("w") or w.get("word") or ""
            s = w.get("s", w.get("start"))
            e = w.get("e", w.get("end"))
            if s is not None:
                out.append((tok, float(s), float(e) if e is not None else None))
    return out


# ---- load every ASR source on disk, keyed by take stem ----
sources = {}
def load_source(path, keymap=None):
    try:
        d = json.load(open(path))
    except Exception:
        return
    if not isinstance(d, dict):
        return
    for k, v in d.items():
        stem = keymap(k) if keymap else k
        ws = words_of(v)
        if ws and stem not in sources:
            sources[stem] = (os.path.basename(path), ws)

for fn in ["asr_merged_959.json", "asr_fix_full.json",
           "asr_fix_full_backup_pre959.json", "asr_fix.json",
           "asr_959_batch1.json", "asr_959_batch2.json",
           "asr_959_batch3.json", "asr_959_batch4.json"]:
    load_source(os.path.join(P, "work/fix/qc", fn))
for fn in ["asr_takes.json", "asr_volley2.json", "asr_volley4.json",
           "asr_volley5.json", "asr_chunked.json"]:
    load_source(os.path.join(P, "work/qc", fn))
for fn in os.listdir(os.path.join(P, "work/qc")):
    if fn.startswith("asr_volley3_mv30_") and fn.endswith(".json"):
        stem = fn[len("asr_volley3_"):-len(".json")]
        load_source(os.path.join(P, "work/qc", fn), keymap=lambda k, s=stem: s)
load_source(os.path.join(P, "work/qc", "asr_mv30_s22_t1.json"),
            keymap=lambda k: "mv30_s22_t1")

plan = json.load(open(os.path.join(SWING, "plan_v3_fix1.json")))["plan"]
report = {"spans": []}
for idx, e in enumerate(plan):
    if e["kind"] != "WARP":
        continue
    stem = e["take"]
    src = sources.get(stem)
    rec = {"seg": idx, "scene": e["scene"], "take": stem,
           "asr_source": src[0] if src else None}
    if src is None:
        rec["status"] = "NO_ASR_RECORD"
        report["spans"].append(rec)
        print(f"seg{idx:03d} S{e['scene']:02d} {stem}: NO ASR RECORD FOUND")
        continue
    asr_words = src[1]
    asr_by_norm = {}
    for tok, s, en in asr_words:
        asr_by_norm.setdefault(norm(tok), []).append(s)
    bad = []
    for tw in e["take_words"]:
        cands = asr_by_norm.get(norm(tw["word"]), [])
        if not any(abs(tw["start"] - c) <= 0.06 for c in cands):
            bad.append({"word": tw["word"], "plan_start": tw["start"],
                        "asr_starts_for_token": cands})
    rec["n_pairs"] = len(e["take_words"])
    rec["n_unverified"] = len(bad)
    rec["unverified"] = bad
    # recompute pairing from take ASR alone (plan_build method)
    song_norm = [norm(w["word"]) for w in e["song_words"]]
    take_norm = [norm(t) for t, _, _ in asr_words]
    sm = difflib.SequenceMatcher(a=song_norm, b=take_norm, autojunk=False)
    pairs = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                pairs.append((i1 + k, j1 + k))
    moved = []
    if len(pairs) == len(e["song_words"]):
        for pi, (si, ti) in enumerate(pairs):
            old = e["take_words"][pi]["start"] if pi < len(e["take_words"]) else None
            new = asr_words[ti][1]
            if old is None or abs(new - old) > 0.05:
                moved.append({"word": e["song_words"][si]["word"],
                              "old_take_start": old, "new_take_start": new})
    rec["recomputed_pairs"] = len(pairs)
    rec["anchors_moved"] = moved
    rec["status"] = ("CLEAN" if not bad and not moved else
                     ("UNVERIFIED" if bad else "MOVED"))
    report["spans"].append(rec)
    print(f"seg{idx:03d} S{e['scene']:02d} {stem}: {rec['status']} "
          f"pairs={rec['n_pairs']} unverified={len(bad)} moved={len(moved)} "
          f"src={rec['asr_source']}")

json.dump(report, open(os.path.join(P, "work/fix2/anchor_audit.json"), "w"), indent=1)
print("AUDIT_DONE")
