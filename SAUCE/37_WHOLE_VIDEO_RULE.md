# 37 — Whole-video rule: every scene, every time (2026-12-25)

User verdict: "it always falls apart after the first couple scenes
... you're only checking the first couple scenes. Whatever you're
fixing here you need to do throughout the entire video always, and
throughout the entire repository for all the videos and all the
projects."

Correct. Prior full-MV renders substituted 3–13 hand-picked fixed
singing scenes and left every other singing scene at master timing.
A proof clip of scene 3 says nothing about scene 21.

## The law

1. **No partial-scene shipping.** A "fixed" full MV means EVERY
   singing scene in the cutlist was run through forced alignment
   (`syllable_sync.py --aligner fa`, SAUCE/36) in that run — not a
   sample, not the first scenes, not last wave's clips.
2. **Every scene gets a verdict in one table**: PASS / REFUSED
   (reason) / INSTRUMENTAL / NO-MEDIA. Counts must add up to the
   cutlist scene count. A scene missing from the table is a bug,
   not a detail.
3. **Refused scenes keep master timing and are named.** They are
   not "fixed", not hidden, not dropped from the denominator.
   Fixing a refusal means a better take / vocal stem / planner
   fix — then rerun the WHOLE video, not just that scene.
4. **Contact sheets for every scene, viewed before delivery** —
   per-scene clip contacts plus one full-MV contact. Checking the
   first couple scenes is exactly the failure this rule exists for;
   check the last scenes too, that is where it fell apart.
5. **Mouth INCONCLUSIVE stays INCONCLUSIVE** per scene in the
   table. Forced-alignment anchors are exact against the audio by
   construction; measured lip-sync is claimed only where the mouth
   check actually supports it. Eye/ear verdict decides.
6. **Same tool for every project.** `tools/c11/fix_whole_mv.py`
   is the one path: parse cutlist → download master+takes from HF
   → FA every singing scene → all-scene table → assemble full MV.
   `--all projects` batches every MV with a CUTLIST. If a cutlist
   format does not parse, the tool fails loudly and takes a
   `--scenes-csv` override — fix the parser, never hand-pick scenes.

## Run it

```
python3 tools/c11/fix_whole_mv.py \
  --project projects/MV-22_i-love-spaghetti \
  --work ~/workspace/whole-mv/MV-22 \
  --out ~/workspace/your_files/MV-22_FULL_whole.mp4
# batch: --all projects --work ~/workspace/whole-mv
# --strict exits 4 if any singing scene refused / no-media
```

Outputs: `<work>/ALL_SCENES_TABLE.md`, per-scene logs/tables under
`<work>/SXX/`, clips + contacts under `<work>/clips/`, full MV +
full contact at `--out`.

## Why it fell apart late in videos (measured, SAUCE/35–36)

- Only early scenes were ever substituted; later singing scenes
  shipped at original master timing with original drift.
- Assembly rounding/seek drift accumulated toward the end
  (up to ~250ms) — fixed in assemble_mv.py, tested.
- Whisper silence-bleed anchors were worst on phrase-initial
  words deep in songs — replaced by forced alignment (SAUCE/36).

## Checklist before saying "fixed"

- [ ] Table scene count == cutlist scene count
- [ ] Every singing scene PASS or named REFUSED/NO-MEDIA with reason
- [ ] All contact sheets viewed, including final scenes
- [ ] Full MV duration == master, audio unbroken, 48fps
- [ ] INCONCLUSIVE mouth scenes not claimed as measured sync
