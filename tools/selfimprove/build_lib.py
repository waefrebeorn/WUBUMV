"""Shared prompt blocks + auto-fit + preflight. Imported by build_yolo_*.py builders.

Fixes applied (reflexion cycles 2,3,18,21,22):
- One canonical LOOK/LEG/TAIL/PORCH/NIGHT (no per-builder drift).
- auto-fit shrinks NON-LYRIC text to <=2490 chars instead of assert-crashing.
- preflight catches emu5-typo paths, missing plates, >12-word lines,
  stubborn tokens, and two-shot-with-solo-plate BEFORE any fire.
"""
import json, os, pathlib, re

# Project resolves at import: MV_PROJECT env var, else MV-36 (historical default).
# One copy of this toolset now drives any MV project instead of being copied per project.
P = pathlib.Path(os.environ.get("MV_PROJECT") or r"C:/Users/eman5/wubu/loremotion/projects/MV-36_on-my-way")
PS = str(P).replace("\\", "/")
PLATES = P / "work/plates"
CAP = 2490

LOOK = ("A Family Guy-style two-dimensional television cartoon, rounded adult facial "
 "construction, large simple white eyes, compact facial details, steady thick black "
 "contours, clean flat colors and very limited cel shadows, simplified contours and "
 "clearly bounded shapes filled with uniform color, no blended modeling. "
 "Cleveland Brown, a heavyset Black man with dark brown skin, short black curly afro "
 "hair, thick black mustache, plain pale yellow short-sleeved crew-neck t-shirt, "
 "dark green trousers, gold ring on his left hand. ")
LEG = ("He sings the whole line in one unbroken legato breath, words flowing into "
 "each other with no pauses and no lip closures between words, mouth staying open "
 "through the phrase, closing only at the very end. ")
TAIL = (" Clear open mouth shapes on every syllable, jaw dropping wide open on every "
 "vowel with dark mouth interior and pink tongue visible, lips parting between words, "
 "no still mouth while singing, mouth wide open on the first word, never pursed into "
 "an O. The only words he sings are the exact line given, word for word, no extra "
 "dialogue, no subtitles, no invented words. Subject motion: head nodding on every "
 "beat, shoulders swaying, each gesture different as the line grows, no motion repeats, "
 "no looping motion. His lips close the moment the line ends. One continuous "
 "shot, no camera cuts. Exactly 5 seconds, 16:9. One person only. No hat, no "
 "headwear, no beard, no sunglasses, no text, no logos, no watermarks, no extra limbs.")
PORCH = ("Daylight on the same porch, warm morning sun as key light, soft sky "
 "fill, green lawn and yellow shutters behind him. "
 "Waist-up three-quarter view, face large, mouth unobstructed, hands visible "
 "apart from his body. Camera: slow continuous push-in over the full 5 seconds. "
 "He is already singing mid-word on the very first frame, mouth wide open, jaw "
 "dropped, teeth showing, no silent establishing beat. ")
NIGHT = ("Night by the same window, cool blue moonlight as key light, warm yellow "
 "window light across his cheek, porch lantern glow at frame edge. "
 "Waist-up three-quarter view, face large, mouth unobstructed, hands visible apart "
 "from his body. Camera: slow continuous push-in over the full 5 seconds. "
 "He is already singing mid-word on the very first frame, mouth wide open, jaw "
 "dropped, teeth showing, no silent establishing beat. ")

# Per-project look blocks: point MV_LOOKS_JSON at a {name: look_block} file and
# make_prompt(block="<name>") uses it. MV-36 keeps porch/night; MV-37 ships
# era_red (baroque) / era_blue (modern) in its own work/looks37.json.
LOOKS = {"porch": PORCH, "night": NIGHT}
_LOOKS_PATH = os.environ.get("MV_LOOKS_JSON")
if _LOOKS_PATH and pathlib.Path(_LOOKS_PATH).exists():
    try:
        # a look may be a plain block string, or a dict {block, tail_patch, persona, style}
        LOOKS.update({k: v for k, v in json.loads(pathlib.Path(_LOOKS_PATH).read_text()).items()
                      if isinstance(v, (str, dict))})
    except Exception as exc:            # never break a build on a malformed look file
        print(f"WARN: MV_LOOKS_JSON ignored ({exc})")

# token -> prescribed variable change (do NOT blind-reroll these)
STUBBORN = {
 "stool": "ASR hears 'stew' (4x). Bank-search first (s13_stool sang it exact); respell spoken copy 'stool'->'stool.' with beat, or FFME fragment.",
 "done did": "Model normalizes to didn't. Name the accent + '(never didn't, never don't)' + keep dialect words in <d> tag.",
 "done said": "Model normalizes to didn't say. Same accent-naming fix; AC/AA proved it holds.",
 "prayin": "Respell spoken copy 'pray-in'' (sheet keeps 'prayin''); shortest-clause split; mic-hand business only, no present-gesture.",
 "seth": "ASR once returned Japanese. Keep 'Seth' phrase-initial in a short clause; merged-phrase delivery worked (p04).",
}

def _tail(patch):
    out = TAIL
    for a, b in (patch or {}).items():
        out = out.replace(a, b)
    return out


def _look(block):
    """A look entry is either a block string, or a dict with:
       block       — the staging/look text
       tail_patch  — {old: new} fixes applied to TAIL (contradictions like wig vs 'no hat')
       persona     — the subject phrase used mid-prompt (default 'Cleveland (S1)')
    """
    e = LOOKS.get(block, PORCH)
    if isinstance(e, dict):
        return (e.get("block", PORCH), dict(e.get("tail_patch") or {}),
                e.get("persona", "Cleveland (S1)"), e.get("style", LOOK))
    return e, {}, "Cleveland (S1)", LOOK


def make_prompt(line, block="porch", fin="4.4", staging="", accent=None):
    blk, patch, persona, style = _look(block)
    if accent is None:
        accent = ("a warm male voice in a thick Southern American accent, drawling vowels")
    def build(stg, acc, leg):
        return (style + blk + leg +
         f"He sings at a relaxed natural pace, finishing by {fin} seconds, then holds a "
         f"relaxed pose with lips closed. From 0.0 to {fin} seconds he sings clearly and "
         f"articulately, mouth opening and closing on the words '{line}' {persona}, "
         f"{acc}, grips a stage microphone in his right hand at chest height, clear of "
         f"his lips, and sings exactly these words and no others: "
         f"<d>[English] {line}</d>" + _tail(patch) + ((" Staging: " + stg) if stg else ""))
    p = build(staging, accent, LEG)
    if len(p) > CAP: p = build("", accent, LEG)                 # drop staging first
    if len(p) > CAP: p = build("", "a warm Southern-drawl male voice", LEG)  # shorten accent
    if len(p) > CAP: p = build("", "a warm Southern-drawl male voice", "")   # drop LEGATO last
    return p

def make_job(name, line, block="porch", plate="NEUTRAL_p01_39.png", fin="4.4", staging="", accent=None):
    return {"name": name, "prompt": make_prompt(line, block, fin, staging, accent),
            "ref": f"{PS}/work/plates/{plate}"}

def preflight(jobs):
    """Returns (errors, warnings). Lyric text is never altered by auto-fit."""
    errs, warns = [], []
    seen = set()
    for j in jobs:
        n = j["name"]
        if n in seen: errs.append(f"{n}: duplicate name in volley")
        seen.add(n)
        if len(j["prompt"]) > CAP: errs.append(f"{n}: prompt {len(j['prompt'])} > {CAP}")
        ref = j.get("ref", "")
        if ref and not pathlib.Path(ref).exists(): errs.append(f"{n}: plate missing {ref}")
        if re.search(r"/emu5/|\\\\emu5\\\\|C:/Users/[^/]+/wubu", ref) and "eman5" not in ref:
            errs.append(f"{n}: suspicious user path in ref: {ref}")
        m = re.search(r"<d>\[English\] (.*?)</d>", j["prompt"], re.S)
        line = m.group(1) if m else ""
        nw = len(line.split())
        if nw > 12: warns.append(f"{n}: {nw} words in 5s slot (split to <=12-word clauses)")
        low = line.lower()
        for tok, fix in STUBBORN.items():
            if tok in low: warns.append(f"{n}: stubborn token '{tok}' -> {fix}")
        if re.search(r"\b(boy|rallo|hold him|pick.*up)\b", low) and not re.search(r"TWO_|_held|seated", ref):
            warns.append(f"{n}: two-shot staging in text but solo plate ({pathlib.Path(ref).name}) — second character must be IN the plate")
        if "duration" in j: warns.append(f"{n}: explicit duration field (proven-shape jobs omit it)")
    return errs, warns

if __name__ == "__main__":
    import sys
    jobs = [json.loads(pathlib.Path(a).read_text()) for a in sys.argv[1:]]
    jobs = [j for grp in jobs for j in (grp if isinstance(grp, list) else [grp])]
    e, w = preflight(jobs)
    for x in w: print("WARN", x)
    for x in e: print("ERR", x)
    print(f"preflight: {len(jobs)} jobs, {len(e)} errors, {len(w)} warnings")
    raise SystemExit(2 if e else 0)
