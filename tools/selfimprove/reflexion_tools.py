"""coverage.py + audit_failures.py + timesink.py (combined self-improvement audit).

coverage: every FA line (SONG_WORDS_fa.json 'line' groups) matched against
words of takes logged KEEP/BANK in the take map. Prints covered/open lines.
audit: REJECT-reason tally + systematic-defect flags (same token+axis >=3).
timesink: measures RE-DERIVATION — script/plan/master families that exist as
    v2/v3/v4/wip chains instead of one canonical entrypoint. This is the
    recurring wall-clock sink Reflexion-25 exists to stop.

Run: python reflexion_tools.py [coverage|audit|timesink|both]
Env: MV_PROJECT (default MV-36), MV_QC (default qc_v9), MV_TAKE_MAP (default
     <QC>/TAKE_MAP_V9.md). One copy now serves any MV project.
"""
import collections, json, os, pathlib, re, sys, difflib
P = pathlib.Path(os.environ.get("MV_PROJECT") or r"C:/Users/eman5/wubu/loremotion/projects/MV-36_on-my-way")
W = P / "work"; QC = W / (os.environ.get("MV_QC") or "qc_v9")
MAP = pathlib.Path(os.environ.get("MV_TAKE_MAP") or (QC / "TAKE_MAP_V9.md"))
TOKENS = ["stool", "prayin", "done did", "done said", "regret", "litany", "thirty", "seth", "virginia", "hold him", "loop", "pucker"]

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower()).split()

def covered_takes():
    if not MAP.exists():
        print(f"[map missing] {MAP} — coverage/audit need the take map; run timesink instead")
        return []
    out = []
    for line in MAP.read_text(errors="ignore").splitlines():
        if re.search(r"\bKEEP\b|\bBANK\b", line):
            m = re.search(r"(mv\d+_\w+|mv\d+v\w*)", line)
            if m: out.append(m.group(1))
    return sorted(set(out))

def coverage():
    fa_path = W / "SONG_WORDS_fa.json"
    if not fa_path.exists():
        print(f"[missing] {fa_path}"); return []
    fa = json.loads(fa_path.read_text()); ws = fa["words"]
    lines = {}
    for w in ws: lines.setdefault(w["line"], []).append(w)
    take_words = {}
    for n in covered_takes():
        f = QC / "words" / f"{n}.json"
        if f.exists():
            take_words[n] = [norm(x["word"])[0] if norm(x["word"]) else "" for x in json.loads(f.read_text()).get("words", [])]
    covered, openl = {}, []
    for li, g in sorted(lines.items()):
        lt = [norm(x["word"])[0] if norm(x["word"]) else "" for x in g]
        lt = [t for t in lt if t]
        found = None
        if len(lt) >= 2:
            for n, toks in take_words.items():
                for i in range(len(toks) - len(lt) + 1):
                    seg = toks[i:i + len(lt)]
                    if seg == lt or sum(difflib.SequenceMatcher(None, a, b).ratio() >= 0.8 for a, b in zip(seg, lt)) >= max(2, int(len(lt) * 0.85)):
                        found = n; break
                if found: break
        (covered.setdefault(found, []).append(li) if found else openl.append(li))
    print(f"FA lines: {len(lines)}  covered(by ASR-match): {sum(len(v) for v in covered.values())}  open: {len(openl)}")
    for n, ls in sorted(covered.items()): print(f"  {n}: L{ls}")
    print("OPEN:", openl)
    return openl

def audit():
    if not MAP.exists():
        print(f"[map missing] {MAP} — nothing to audit"); return
    t = MAP.read_text(errors="ignore")
    c = collections.Counter(m.group(1).lower() for m in re.finditer(r"REJECT \(([^)]+)\)", t, re.I))
    print("REJECT reasons:", c.most_common())
    print("mentions: loop", len(re.findall(r"loop", t, re.I)), "freeze", len(re.findall(r"freeze", t, re.I)),
          "captcha", len(re.findall(r"captcha", t, re.I)))
    for tok in TOKENS:
        n = len(re.findall(re.escape(tok), t, re.I))
        rej = sum(1 for ln in t.splitlines() if tok in ln.lower() and "REJECT" in ln)
        if rej >= 3: print(f"SYSTEMATIC: '{tok}' in {rej} REJECT lines ({n} mentions) — change variable, stop rerolling")

# --- timesink: measure re-derivation churn -------------------------------------
# Names collapse to a family by stripping iteration markers (v2, _v3_wip, 2, final,
# fix, bak, old, new, test, copy). One family = one intended entrypoint.
ITER = re.compile(r"(_?v\d+)?(_?wip\d*)?(_?bak\d*)?(_?old)?(_?new)?(_?final\d*)?(_?fix(ed)?\d*)?(_?test\d*)?(_?copy\d*)?(\(\d+\))?$")

def family(stem):
    s = stem.lower()
    s = re.sub(r"\((\d+)\)$", "", s)          # "name (1)" duplicate downloads
    s = re.sub(r"(?<=[a-z])[0-9]{1,2}$", "", s)  # cap2..cap13, plan_v2 handled below
    s = re.sub(r"_v\d+.*$", "", s)             # _v3_wip / _v2
    s = re.sub(r"_(wip|bak|old|new|final|fixed|fix|test|copy)\d*$", "", s)
    s = re.sub(r"_(tiny|small|draft)$", "", s)
    return s

def timesink():
    work_ext = (".py", ".mjs", ".ps1", ".bat")
    scripts = [f for f in W.glob("*") if f.suffix.lower() in work_ext]
    planlike = [f for f in W.glob("*.json") if re.search(r"(plan|cutsheet|batch|segments)", f.name, re.I)]
    fam = collections.defaultdict(list)
    for f in scripts: fam[family(f.stem)].append(f.name)
    chains = {k: sorted(v) for k, v in fam.items() if len(v) > 1}
    planfam = collections.defaultdict(list)
    for f in planlike: planfam[family(f.stem)].append(f.name)
    planchains = {k: sorted(v) for k, v in planfam.items() if len(v) > 1}
    masters = [f for f in P.glob("*.mp4") if re.match(r"(MASTER|DELIVERY|FINAL)", f.name, re.I)]
    takes = list((P / "takes").glob("*.mp4")) if (P / "takes").exists() else []

    churn = sum(len(v) - 1 for v in chains.values()) + sum(len(v) - 1 for v in planchains.values())
    print(f"project: {P.name}")
    print(f"work scripts: {len(scripts)}  plan/cutsheet/batch json: {len(planlike)}  takes: {len(takes)}  roots masters: {len(masters)}")
    print(f"RE-DERIVATION CHURN: {churn} superseded siblings "
          f"({len(chains)} script families, {len(planchains)} artifact families)")
    for k, v in sorted(chains.items(), key=lambda kv: -len(kv[1]))[:12]:
        print(f"  script family '{k}' x{len(v)}: {', '.join(v)}")
    for k, v in sorted(planchains.items(), key=lambda kv: -len(kv[1]))[:12]:
        print(f"  artifact family '{k}' x{len(v)}: {', '.join(v)}")
    if masters:
        print(f"  master/delivery variants x{len(masters)}: {', '.join(sorted(m.name for m in masters))}")
    hit = len(chains) + len(planchains)
    print(f"VERDICT: {'FIX — collapse to one canonical tool per family' if hit else 'clean — one entrypoint per job'}")
    return churn

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    if mode in ("coverage", "both"): coverage()
    if mode in ("audit", "both"): audit()
    if mode in ("timesink", "both"): timesink()
