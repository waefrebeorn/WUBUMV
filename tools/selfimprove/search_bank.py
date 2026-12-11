"""search_bank.py — find a phrase already sung inside ANY banked take (FFME-first).

Failure it fixes: fresh fires for lines already present mid-take
(e.g. S15b's mid-take 'Hold him in my arms' found only after ~10 refires).
Usage: python search_bank.py "hold him in my arms"
Scans work/qc_v9/words/*.json; exact normalized substring first, then fuzzy
(per-word difflib >= 0.8). Prints take + take-time span for fragment banking.
"""
import difflib, json, pathlib, re, sys
P = pathlib.Path(r"C:/Users/eman5/wubu/loremotion/projects/MV-36_on-my-way")
WD = P / "work/qc_v9/words"

def norm(s): return re.sub(r"[^a-z0-9 ]", "", s.lower()).split()

def main():
    q = norm(" ".join(sys.argv[1:]))
    print("query:", " ".join(q))
    hits = []
    for f in sorted(WD.glob("*.json")):
        try: ws = json.loads(f.read_text()).get("words", [])
        except Exception: continue
        toks = [norm(w["word"])[0] if norm(w["word"]) else "" for w in ws]
        for i in range(len(toks) - len(q) + 1):
            seg = toks[i:i + len(q)]
            if seg == q:
                hits.append(("EXACT", f.stem, ws[i]["start"], ws[i + len(q) - 1]["end"]))
            elif all(difflib.SequenceMatcher(None, a, b).ratio() >= 0.8 for a, b in zip(seg, q)):
                hits.append(("fuzzy", f.stem, ws[i]["start"], ws[i + len(q) - 1]["end"]))
    for h in hits: print(h)
    print(f"{len(hits)} hits — bank a fragment before firing anything new" if hits else "no bank fragment: fresh fire justified")

if __name__ == "__main__": main()
