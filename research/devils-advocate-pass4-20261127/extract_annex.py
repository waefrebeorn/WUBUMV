#!/usr/bin/env python3
"""DA4 F1: build per-show annex extracts from NEW_SLATE_PACKET_2026-11-25.md.

Verbatim pulls only — no text is rewritten. Items keep their inline
evidence tags ([ASR] / [frames] / [frames+inference]) from the F7 pass.
Part B assignment rule: an item goes to every show named in its text;
items under a single-show TRANSPLANT header default to that show.
Unassigned Part B items are logged to stdout for hand placement.
"""
import re
import sys
from pathlib import Path

PACKET = Path.home() / "workspace/wubutv-network/new-era/NEW_SLATE_PACKET_2026-11-25.md"
OUTDIR = Path.home() / "workspace/wubutv-network/new-era/annex-by-show"

SHOWS = {
    "THE BIG JAR": "THE_BIG_JAR.md",
    "SHE TOOK MY FACE": "SHE_TOOK_MY_FACE.md",
    "NO TALKING AT THE TABLE": "NO_TALKING_AT_THE_TABLE.md",
    "ONE MILLION PETALS": "ONE_MILLION_PETALS.md",
    "MY LANDLORD IS A BABY": "MY_LANDLORD_IS_A_BABY.md",
}
# name fragments that identify a show inside item text
FRAGMENTS = {
    "THE BIG JAR": ["THE BIG JAR", "BIG JAR"],
    "SHE TOOK MY FACE": ["SHE TOOK MY FACE"],
    "NO TALKING AT THE TABLE": ["NO TALKING"],
    "ONE MILLION PETALS": ["ONE MILLION PETALS", "PETALS"],
    "MY LANDLORD IS A BABY": ["MY LANDLORD IS A BABY", "LANDLORD"],
}


def shows_named(text):
    if "all five shows" in text.lower():
        return list(SHOWS)
    found = []
    for show, frags in FRAGMENTS.items():
        if any(f in text for f in frags):
            found.append(show)
    return found


def split_items(lines, item_re):
    """Split a block of lines into (preamble, [item_text, ...])."""
    preamble, items, cur = [], [], None
    for ln in lines:
        if item_re.match(ln):
            if cur is not None:
                items.append(cur)
            cur = [ln]
        elif cur is None:
            preamble.append(ln)
        else:
            cur.append(ln)
    if cur is not None:
        items.append(cur)
    return "\n".join(preamble).strip(), ["\n".join(i).strip() for i in items]


def main():
    text = PACKET.read_text(encoding="utf-8")
    lines = text.splitlines()

    # locate part boundaries
    idx = {}
    for i, ln in enumerate(lines):
        if ln.startswith("## Annex Part A"):
            idx["A"] = i
        elif ln.startswith("## Annex Part B"):
            idx["B"] = i
        elif ln.startswith("## Annex Part C"):
            idx["C"] = i
        elif ln.startswith("## Annex Part D"):
            idx["D"] = i
        elif ln.startswith("## ANNEX PART E"):
            idx["E"] = i
        elif ln.startswith("## Annex Part F"):
            idx["F"] = i
        elif ln.startswith("## Annex Part G"):
            idx["G"] = i
        elif ln.startswith("## Annex Part H"):
            idx["H"] = i
        elif ln.startswith("## Annex Part I"):
            idx["I"] = i
    order = ["A", "B", "C", "D", "E", "F", "G", "H", "I"]
    bounds = {}
    for j, p in enumerate(order):
        start = idx[p] + 1
        end = idx[order[j + 1]] if j + 1 < len(order) else len(lines)
        bounds[p] = lines[start:end]

    per_show = {s: {p: [] for p in order} for s in SHOWS}
    unassigned = []

    # ---- Part A: whole per-show sections
    a_text = bounds["A"]
    sections, cur_name, cur = [], None, []
    for ln in a_text:
        if ln.startswith("## "):
            if cur_name is not None:
                sections.append((cur_name, cur))
            cur_name, cur = ln[3:].strip(), []
        else:
            cur.append(ln)
    if cur_name is not None:
        sections.append((cur_name, cur))
    for name, body in sections:
        body_text = "\n".join(body).strip()
        if not body_text:
            continue
        if name.startswith("Cross-show"):
            for s in SHOWS:
                per_show[s]["A"].append(body_text)
        elif name.startswith("Craft-only"):
            continue
        else:
            for s in SHOWS:
                if name.startswith(s):
                    per_show[s]["A"].append(body_text)

    # ---- Part B: per-source sections, items assigned by named shows
    b_text = bounds["B"]
    sources, cur_name, cur = [], None, []
    for ln in b_text:
        if ln.startswith("## Source:"):
            if cur_name is not None:
                sources.append((cur_name, cur))
            cur_name, cur = ln[len("## Source:"):].strip(), []
        else:
            cur.append(ln)
    if cur_name is not None:
        sources.append((cur_name, cur))
    item_re = re.compile(r"^(- \*\*|\d+\.\s)")
    for src, body in sources:
        header_default = []
        for ln in body:
            if ln.startswith("## TRANSPLANT"):
                header_default = shows_named(ln)
        _, items = split_items(body, item_re)
        for it in items:
            targets = shows_named(it) or header_default
            if not targets:
                unassigned.append((src, it[:90]))
                continue
            for s in targets:
                per_show[s]["B"].append(f"*(source: {src})*\n\n{it}")

    # ---- Part C: bullets headed by show name
    c_text = bounds["C"]
    _, c_items = split_items(c_text, re.compile(r"^- "))
    for it in c_items:
        head = it[:120]
        if "ALL FIVE SHOWS" in head:
            targets = list(SHOWS)
        else:
            targets = shows_named(head) or shows_named(it)
        for s in targets:
            per_show[s]["C"].append(it)

    # ---- Part D: per-show ### sections; intro + limits go to every file
    d_text = bounds["D"]
    d_intro = []
    d_sections, cur_name, cur = [], None, []
    for ln in d_text:
        if ln.startswith("### "):
            if cur_name is not None:
                d_sections.append((cur_name, cur))
            cur_name, cur = ln[4:].strip(), []
        elif cur_name is None:
            d_intro.append(ln)
        else:
            cur.append(ln)
    if cur_name is not None:
        d_sections.append((cur_name, cur))
    intro_text = "\n".join(d_intro).strip()
    for s in SHOWS:
        if intro_text:
            per_show[s]["D"].append(intro_text)
    for name, body in d_sections:
        body_text = "\n".join(body).strip()
        for s in SHOWS:
            if name.startswith(s):
                per_show[s]["D"].append(body_text)

    # ---- Part E: bullets headed by show name
    e_text = bounds["E"]
    e_intro = []
    _, e_items = split_items(e_text, re.compile(r"^- "))
    for ln in e_text:
        if ln.startswith("Source:"):
            e_intro.append(ln)
    for it in e_items:
        targets = shows_named(it[:200])
        for s in targets:
            per_show[s]["E"].append(it)
    for s in SHOWS:
        if e_intro:
            per_show[s]["E"].insert(0, "\n".join(e_intro).strip())

    # ---- Parts F/G/H/I: per-show ### sections, numbered items; the part
    # preamble (sources + already-banked line) goes to every show file,
    # and a "Cross-show" section goes to every show.
    for p in ["F", "G", "H", "I"]:
        p_text = bounds[p]
        preamble = []
        sections, cur_name, cur = [], None, []
        for ln in p_text:
            if ln.startswith("### "):
                if cur_name is not None:
                    sections.append((cur_name, cur))
                cur_name, cur = ln[4:].strip(), []
            elif cur_name is None:
                preamble.append(ln)
            else:
                cur.append(ln)
        if cur_name is not None:
            sections.append((cur_name, cur))
        pre_text = "\n".join(preamble).strip()
        pre_given = set()
        for name, body in sections:
            _, items = split_items(body, re.compile(r"^\d+\.\s"))
            if name.startswith("Cross-show"):
                targets = list(SHOWS)
            else:
                targets = [s for s in SHOWS if name.startswith(s)]
            for s in targets:
                if pre_text and s not in pre_given:
                    per_show[s][p].append(pre_text)
                    pre_given.add(s)
                per_show[s][p].extend(items)

    OUTDIR.mkdir(parents=True, exist_ok=True)
    part_titles = {
        "A": "Annex Part A — Tier 2 + Tier 3 transplants (by show)",
        "B": "Annex Part B — Tier 1 transplants (by source)",
        "C": "Annex Part C — Tier 3 top-up transplants",
        "D": "Annex Part D — clipcraft7 addendum (post 2126013383405097249)",
        "E": "Annex Part E — completion wave W3 (boss_bee_) transplants",
        "F": "Annex Part F — completion wave W1 transplants",
        "G": "Annex Part G — completion wave W2 transplants",
        "H": "Annex Part H — completion wave W4 transplants",
        "I": "Annex Part I — writing loop Lane 1: new angles of writing",
    }
    for show, fname in SHOWS.items():
        out = [
            f"# ANNEX EXTRACT — {show}",
            "",
            "Generated 2026-11-27 (DA4 F1) from `new-era/NEW_SLATE_PACKET_2026-11-25.md`.",
            "Every item below is a verbatim pull of the annex items that name this",
            "show, tagged with its annex part; trailing [ASR] / [frames] /",
            "[frames+inference] tags are the item's evidence level (DA4 F7).",
            "Refresh by re-running `research_notes/devils-advocate-pass4-20261127/extract_annex.py`",
            "after any new fold. The script header for this show's episodes cites",
            "the items consumed from this file (packet CONSUMPTION CHECKLIST).",
            "",
        ]
        for p in order:
            if not per_show[show][p]:
                continue
            out.append(f"## From {part_titles[p]}")
            out.append("")
            out.append("\n\n".join(per_show[show][p]))
            out.append("")
        (OUTDIR / fname).write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
        counts = {p: len(per_show[show][p]) for p in order}
        print(f"{fname}: {counts}")

    if unassigned:
        print("\nUNASSIGNED Part B items (hand-place):")
        for src, head in unassigned:
            print(f"  [{src}] {head!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
