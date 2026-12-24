#!/usr/bin/env python3
"""lint_cast.py — the home-cannon cast and plan lint.

Adapted for our markdown plans from the Slop Cannon kit's lint_cast.py
(three checks, credited there to a production loss of six-plus scenes
across two videos to cast leaks) and its validate-timed-plan script
(constants and the silent-mouth / visible-vocal patterns are the
Cannon's own, from the quickstart kit, read 2026-12-11).

Checks, per scene block in a plan file:
  1. CAST LIMIT line present, and every name in it is in the plan's
     declared cast list.
  2. No declared-cast name appears in the scene's prose unless it is
     in that scene's CAST LIMIT (a name in the prose is how an extra
     character gets rendered into the shot).
  3. Every non-singer visible in the scene carries a recognised
     closed-mouth form. Recognised forms ONLY (the one list,
     SAUCE/02 section 4): "mouth remains closed",
     "mouth remains closed and still", "mouths stay closed",
     "closed-mouth", "remains silent", "stays vocally silent".
     (The regex below also tolerates remain/stay/kept variants when
     reading old plans; write only the six forms above.)
     "with mouth closed" is NOT recognised and is flagged.
  4. A visible-vocal verb (sings / raps / whispers / lip-syncs /
     performs the line) attached to anyone but the scene's SINGER
     is flagged.

Plan format expected (our MV_PREPRO shape):
  ## CAST
  - NAME — description
  ## SCENE 3 — title
  SINGER: NAME            (or SINGER: NONE)
  CAST LIMIT: A, B
  <prose...>

Usage: python3 lint_cast.py PLAN.md [--json]
Exit code 0 = clean, 1 = findings.
"""
import json
import re
import sys

SILENT_MOUTH = re.compile(
    r"(mouths?\s+(remain|remains|stay|stays|kept)\s+(fully\s+)?closed"
    r"|closed-mouth"
    r"|remain(s)?\s+(vocally\s+)?silent"
    r"|stay(s)?\s+(vocally\s+)?silent)", re.I)
BAD_CLOSED = re.compile(r"with\s+mouth\s+closed", re.I)
VISIBLE_VOCAL = re.compile(
    r"\b(sings?|raps?|whispers?|lip-?syncs?|performs?\s+(the\s+)?(line|lyric|vocal))\b", re.I)


def parse_plan(text):
    cast = []
    m = re.search(r"^##\s+CAST\b(.*?)(?=^##\s+|\Z)", text, re.S | re.M)
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"\s*[-*]\s+([A-Z][A-Z0-9 ._'’-]{1,39})\s*[—–-]", line)
            if mm:
                cast.append(mm.group(1).strip())
    scenes = []
    for m in re.finditer(r"^##\s+SCENE\s+(\d+)\b[^\n]*\n(.*?)(?=^##\s+SCENE\s+\d+|\Z)",
                         text, re.S | re.M):
        body = m.group(2)
        singer = None
        sm = re.search(r"^SINGER:\s*(.+)$", body, re.M)
        if sm:
            singer = sm.group(1).strip()
        limit = None
        lm = re.search(r"^CAST LIMIT:\s*(.+)$", body, re.M)
        if lm:
            limit = [x.strip() for x in lm.group(1).split(",") if x.strip()]
        scenes.append({"n": int(m.group(1)), "singer": singer,
                       "limit": limit, "body": body})
    return cast, scenes


def lint(path):
    text = open(path, encoding="utf-8").read()
    cast, scenes = parse_plan(text)
    findings = []
    if not cast:
        findings.append({"scene": None, "check": "cast",
                         "msg": "no ## CAST list parsed — declare the cast first"})
    for sc in scenes:
        n = sc["n"]
        if sc["limit"] is None:
            findings.append({"scene": n, "check": "cast-limit",
                             "msg": "scene has no CAST LIMIT line"})
            limit = []
        else:
            limit = sc["limit"]
            for name in limit:
                if cast and name not in cast:
                    findings.append({"scene": n, "check": "cast-limit",
                                     "msg": f"CAST LIMIT names {name}, not in the cast list"})
        singer = sc["singer"]
        if singer and singer.upper() != "NONE" and singer not in limit and limit:
            findings.append({"scene": n, "check": "singer",
                             "msg": f"SINGER {singer} is not in the CAST LIMIT"})
        # check 2: names in prose but not allowed in this scene
        for name in cast:
            if name in limit or name == singer:
                continue
            if re.search(rf"\b{re.escape(name)}\b", sc["body"]):
                findings.append({"scene": n, "check": "cast-leak",
                                 "msg": f"{name} is named in the prose but not in the CAST LIMIT — the model may render them into the shot"})
        # check 3: closed-mouth forms for visible non-singers.
        # Work on the prose with the SINGER:/CAST LIMIT: header lines removed,
        # so they don't glue onto the first sentence.
        prose = re.sub(r"^(SINGER|CAST LIMIT):.*$", "", sc["body"], flags=re.M)
        if BAD_CLOSED.search(prose):
            findings.append({"scene": n, "check": "mouth-form",
                             "msg": "'with mouth closed' is not a recognised silent-mouth form"})
        for name in limit:
            if name == singer:
                continue
            for sent in re.split(r"(?<=[.!?])\s+", prose):
                vm = VISIBLE_VOCAL.search(sent)
                nm = re.search(rf"\b{re.escape(name)}\b", sent)
                # flag only when the name precedes the vocal verb (subject side)
                if vm and nm and nm.start() < vm.start():
                    findings.append({"scene": n, "check": "vocal-verb",
                                     "msg": f"{name} gets a vocal verb but is not the SINGER: \"{sent.strip()[:90]}\""})
        if singer and singer.upper() != "NONE" and len(limit) > 1:
            if not SILENT_MOUTH.search(sc["body"]):
                findings.append({"scene": n, "check": "mouth-form",
                                 "msg": "other characters are visible while someone sings, but no recognised closed-mouth form appears in the scene"})
    return findings


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    findings = lint(args[0])
    if "--json" in sys.argv:
        print(json.dumps(findings, indent=1))
    else:
        for f in findings:
            where = f"scene {f['scene']}" if f["scene"] else "plan"
            print(f"[{f['check']}] {where}: {f['msg']}")
        print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
