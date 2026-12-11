"""coverage.py + audit_failures.py (combined): line coverage from banked ASR,
and the failure taxonomy from TAKE_MAP_V9.md.

coverage: every FA line (SONG_WORDS_fa.json 'line' groups) matched against
words of takes logged KEEP/BANK in the map. Prints covered/open lines.
audit: REJECT-reason tally + systematic-defect flags (same token+axis >=3).
Run: python reflexion_tools.py [coverage|audit|both]
"""
import json, pathlib, re, sys, collections, difflib
P = pathlib.Path(r"C:/Users/eman5/wubu/loremotion/projects/MV-36_on-my-way")
W = P / "work"; QC = W / "qc_v9"
MAP = QC / "TAKE_MAP_V9.md"
TOKENS = ["stool", "prayin", "done did", "done said", "regret", "litany", "thirty", "seth", "virginia", "hold him", "loop", "pucker"]

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower()).split()

def covered_takes():
    out = []
    for line in MAP.read_text(errors="ignore").splitlines():
        if re.search(r"\bKEEP\b|\bBANK\b", line):
            m = re.search(r"(mv36_v3_\w+|mv36_v2_\w+|mv36_v9\w*)", line)
            if m: out.append(m.group(1))
    return sorted(set(out))

def coverage():
    fa = json.loads((W / "SONG_WORDS_fa.json").read_text()); ws = fa["words"]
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
    t = MAP.read_text(errors="ignore")
    c = collections.Counter(m.group(1).lower() for m in re.finditer(r"REJECT \(([^)]+)\)", t, re.I))
    print("REJECT reasons:", c.most_common())
    print("mentions: loop", len(re.findall(r"loop", t, re.I)), "freeze", len(re.findall(r"freeze", t, re.I)),
          "captcha", len(re.findall(r"captcha", t, re.I)))
    for tok in TOKENS:
        n = len(re.findall(re.escape(tok), t, re.I))
        rej = sum(1 for ln in t.splitlines() if tok in ln.lower() and "REJECT" in ln)
        if rej >= 3: print(f"SYSTEMATIC: '{tok}' in {rej} REJECT lines ({n} mentions) — change variable, stop rerolling")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    if mode in ("coverage", "both"): coverage()
    if mode in ("audit", "both"): audit()
