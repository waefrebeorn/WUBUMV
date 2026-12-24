#!/usr/bin/env python3
"""Lint scene plans/prompts for jump-cut risk and blandness (SAUCE/33).

Smoke check, not a judge. Usage: lint_prompt.py [--strict] FILE...
Exit 0 clean, 1 warnings (only with --strict), 2 usage/IO error.
"""
import re
import sys

EVENT_VERBS = set("""blow blows lift lifts fall falls drop drops grab grabs
throw throws catch catches glue glues open opens close closes slam slams
run runs jump jumps dance dances point points wave waves nod nods turn
turns look looks stare stares laugh laughs cry cries sing sings shout
shouts whisper... kick kicks hit hits break breaks spill spills pour
pours drink drinks eat eats ride rides drive drives chase chases hide
hides reveal reveals swap swaps trade trades build builds dig digs
climb climbs slide slides spin spins shake shakes freeze freezes melt
melts grow grows shrink shrinks appear appears vanish vanishes enter
enters exit exits arrive arrives leave leaves hand hands pass passes
take takes give gives show shows read reads write writes ring rings
knock knocks push pushes pull pulls drag drags carry carries lift""".split())
GENERIC = ["cinematic", "epic", "beautiful", "stunning", "masterpiece",
           "8k", "ultra detailed", "breathtaking", "amazing", "gorgeous"]
CAMERA_MOVES = ["push-in", "push in", "dolly", "pan", "zoom", "tracking",
                "orbit", "crane", "handheld", "drift"]
REASON_WORDS = ["because", "so that", "to reveal", "to follow", "as he",
                "as she", "when", "locked off", "static"]
BANNED_EDIT = ["fade", "dissolve", "crossfade", "jump cut", "jump-cut",
               "freeze frame", "hold the frame"]
MOUTH_STILL = ["whisper", "mumble", "hushed", "softly", "under breath",
               "gentle singing"]
FRAMING = ["close-up", "close up", "medium", "wide", "insert", "reaction",
           "two-shot", "over-the-shoulder", "aerial", "pov"]
DIRECTION = ["frame-left", "frame-right", "camera-left", "camera-right",
             "left-to-right", "right-to-left", "eyeline", "looks at",
             "gaze", "toward camera", "to camera"]


def scenes(text):
    parts = re.split(r"(?im)^(?=#{1,3}\s|scene\s*\d+|s\d+\b)", text)
    out = [p.strip() for p in parts if p.strip()]
    return out or ([text.strip()] if text.strip() else [])


def lint(text):
    warns = []
    blocks = scenes(text)
    prev_framing = None
    for i, b in enumerate(blocks, 1):
        low = b.lower()
        words = set(re.findall(r"[a-z']+", low))
        if not (words & EVENT_VERBS):
            warns.append(f"scene {i}: no event verb — bland risk (33 §4)")
        gen = [g for g in GENERIC if g in low]
        if len(gen) >= 2:
            warns.append(f"scene {i}: generic stack {gen} — facts, not adjectives")
        moves = [m for m in CAMERA_MOVES if m in low]
        if moves and not any(r in low for r in REASON_WORDS):
            warns.append(f"scene {i}: camera move {moves} with no reason")
        for bad in BANNED_EDIT:
            # allow teaching mentions: "never fade", "no fade"
            for m in re.finditer(re.escape(bad), low):
                ctx = low[max(0, m.start() - 12):m.start()]
                if not re.search(r"(never|no|not|ban)\W*$", ctx):
                    warns.append(f"scene {i}: banned edit '{bad}' — time-morph only")
                    break
        if "sing" in low:
            still = [s for s in MOUTH_STILL if s in low]
            if still:
                warns.append(f"scene {i}: mouth-stilling words {still} in singing scene")
        framing = {f for f in FRAMING if f in low}
        if prev_framing and framing and framing == prev_framing:
            warns.append(f"scene {i}: same framing as previous {sorted(framing)} "
                         "— jump-cut risk, add coverage or change size/angle")
        if framing:
            prev_framing = framing
        if i > 1 and not any(d in low for d in DIRECTION):
            warns.append(f"scene {i}: no eyeline/screen-direction stated for the cut in")
    return warns


def main(argv):
    strict = "--strict" in argv
    files = [a for a in argv[1:] if not a.startswith("--")]
    if not files:
        print(__doc__)
        return 2
    all_warns = []
    for f in files:
        try:
            text = sys.stdin.read() if f == "-" else open(f, encoding="utf-8", errors="replace").read()
        except OSError as e:
            print(f"lint_prompt: {e}", file=sys.stderr)
            return 2
        for w in lint(text):
            all_warns.append(f"{f}: {w}")
    for w in all_warns:
        print(w)
    print(f"lint_prompt: {len(all_warns)} warning(s)")
    return 1 if (strict and all_warns) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
