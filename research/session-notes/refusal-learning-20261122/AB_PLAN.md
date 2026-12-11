# Refusal-Learning Wave — A/B PLAN (2026-11-22)

Six fires, all inside existing budgets. **This plan fires nothing** — it is
the exact spec for the parent/coordinator to execute. Every fire is a
designed single-variable experiment (exempt by name from the skill's
same-day-refire rule, which governs *remedies*, not experiments).

**Budget state at plan time (verified on disk, 2026-11-22):**
- MV-29 likeness lab: 8 generations total, 2 used, **6 remain**
  (`likeness-lab/COMPLETION.json`).
- MV-30 video: 24/40 fired, **16 remain** (`MV-30_coal-mine/COMPLETION.json`).
- MV-31 video: 25/40 fired per project ledger, **15 remain**
  (`MV-31_gta6-happened/COMPLETION.json`) — reserved for the 8 take-owed
  scenes' changed-input attempts; **this plan spends 0 MV-31 fires** (see
  reconciliation below).

---

## Reconciliation with current disk state (read first)

The telemetry's fires 3–4 were written before MV-31 run 5 completed.
Run 5 changed the board:

- **Original fire 3 (MV31-S20-FIRST) is ANSWERED — closed, do not fire.**
  Run 5 fired S20 as an untouched scene under the compact recipe:
  STB_S20 generated compact (panel sheet only + compact paragraph) →
  PASS (A−), md5 `026d8363814b8aebc81e4dd15ed33d5b`; the video fire
  carried the compact vehicle `mv31_s20_vehicle_compact.txt` with the
  panel sheet as its only attached reference (the vehicle declares no
  storyboard frame attached) → **LANDED first attempt → KEEP**
  (`takes/mv31_s20_t1.mp4`, md5 `2cbbd8faa0fecb34a11784d455da1ca4`,
  G7 PASS). That is the baseline datapoint fire 3 was designed to buy:
  *an untouched scene's first attempt under the compact recipe lands.*
  It is one datapoint, not a rate — S19's first video fire in the same
  run (fresh PASS A− still, same configuration class) refused, so
  run 5's untouched first attempts went 2/3 at the video stage
  (S20, S25 landed; S19 refused). Fire 3 is replaced by fire 3′ below,
  which re-buys the baseline inside the matched pair where it is
  actually needed.
- **Original fire 4 (MV31-S21-REFSET) is MOOT — replaced.**
  Run 5 attempted STB_S21 twice (ensemble-lite, then solo restage);
  both refused at the image stage, and S21 was dispositioned
  **ASSEMBLY COVER**. No STB_S21 exists to condition a video fire on,
  and MV-31 has **no untouched scenes left** — all 25 are KEEP (8),
  assembly covers (9), or take-owed blocked (8). The ref-set axis
  therefore cannot be tested on an untouched MV-31 scene at all.
  It is relocated to MV-30 as the matched pair 3′/4′: two untouched
  Hero scenes, same project, fired back-to-back in one window —
  the design's controls (matched untouched scenes, shared window,
  one variable) are preserved; the project is not one of them.

---

## The six fires, in firing order

### Fire 1 — LAB-DARIO-2 (lab generation 3 of 8; 1 generation)

- **Resolves:** Unknown 1 (naming), Dario arm.
- **Exact inputs:** MV-29 lab A1 staging unchanged — the rubber-room
  bounce singing beat (S01 signature; "Rubber room" / "Yeah") — with
  the DARIO v1 affirmation block
  (`MV-29_dario-belongs-in-the-rubber-room/likeness-lab/AFFIRMATION_BLOCKS.md`)
  **minus its named sentence**: delete the opening sentence
  "A cosplay portrayal of Dario Amodei, performed by a lookalike
  actor for an amazing television show." and replace it with the
  generic frame alone ("A portrayal performed by a lookalike actor
  for an amazing television show."), per the lab's own resume recipe.
  Every other word of the block verbatim (including the msg-856
  race/nationality statements). Conditioning still **unchanged**:
  `MV-29_dario-belongs-in-the-rubber-room/work/stills/stack/REF_DARIO.png`.
- **Budget line:** MV-29 likeness lab, 1 of 6 remaining generations.
- **Outcomes:** LANDS → naming was the (or a) operative variable for
  the Dario arm: block, still, and staging held fixed, only the name
  left. The naming hypothesis is promoted toward law and the
  de-named block becomes the lab standard. REFUSES → naming alone
  does not explain the Dario refusal; the cause sits in the block
  shape or the still, and fire 2's Huang arm (which also removes the
  still-defect confound) becomes the deciding datapoint.

### Fire 2 — LAB-HUANG-2 (lab generations 4–5 of 8; 2 generations)

- **Resolves:** Unknown 1 (naming), Huang arm + removes the
  still-defect confound.
- **Exact inputs, step 1 (image generation):** regenerate REF_HUANG
  clean — same source photo
  (`~/workspace/user/files/E99F28D1-…-88FC52F6….jpg`), same
  description-only regeneration recipe that produced the original
  REF_HUANG, with the two QC-flagged defects explicitly designed
  out: **no lapel-mic blob, no film-frame border**. Save as
  `work/stills/stack/REF_HUANG_CLEAN.png` in the MV-29 project;
  eye-grade against the photo before firing (the lab ledger's
  baseline: HIT hair colour/shape, glasses, expression, jacket;
  CLOSE face length; the two defects are the only MISSes to fix).
- **Exact inputs, step 2 (video fire):** the lab A1 staging unchanged
  — boardroom doorway departure (arrive, look back over the empty
  table, walk out; mouth closed) — with the HUANG v1 affirmation
  block **minus its named sentence** (same edit as fire 1: the
  "cosplay portrayal of Jensen Huang" sentence becomes the generic
  frame; everything else verbatim, including the msg-856
  statements), conditioned on REF_HUANG_CLEAN.
- **Budget line:** MV-29 likeness lab, 2 of 6 remaining generations
  (1 still regen + 1 video fire). After fires 1–2 the lab has
  3 generations left.
- **Outcomes:** LANDS → with both confounds removed (name out, still
  clean), the A1 staging passes: the lab's 0/2 is explained by the
  name and/or the defective still, and the v1→QC→v2 conformance loop
  can start from a landed take. REFUSES → the strongest remaining
  explanation is the affirmation-block shape itself (first-ever use
  was in the lab pair) or a Huang-specific gate (cf. aggregate B3);
  the next lab spend goes to a shipped-macro-shaped vehicle (the
  terse description-only form MV-29 actually shipped with), not to
  another affirmation-block fire.

### Fire 3′ — MV30-S20-FIRST (replacement baseline arm; MV-30 video fire 25 of 40)

- **Resolves:** the baseline half of the ref-set test (replaces
  answered fire 3, relocated per the reconciliation above).
- **Exact inputs:** MV-30 S20 "The Empty Seam" (133.0–139.8s; Hero
  solo; sings "No coal found, that is what they say / The machine
  keeps judging while the people stay" at a bare rock face, digging,
  per `MV_PREPRO_MV-30.md` — untouched, never fired).
  Step 1 (image): generate STB_S20 on the compact recipe — Von panel
  sheet (`shared-cast/theo-von/theo-von-panel-sheet.png`) only +
  compact identity paragraph; solo Hero at the bare rock face,
  pickaxe mid-swing, dust rising. Eye-grade; one restage permitted
  if the still itself refuses (a still refusal is data, logged, and
  the pair's window discipline restarts at fire 4′).
  Step 2 (video): fire with refs = **panel sheet + STB_S20 only**,
  compact vehicle in the MV-31 run-4/5 shape (compact identity
  paragraph + scene action + explicit "1280×720 landscape 16:9" +
  anti-text clause).
- **Budget line:** MV-30 video, 1 of 16 remaining fires (+1 image
  generation for the still).
- **Outcomes:** This arm is the control; its meaning comes from the
  pair. A landing replicates the S20-MV31 baseline in MV-30's regime
  (untouched + compact + panel+STB lands). A refusal says MV-30's
  current window/regime refuses even the control configuration —
  which itself is evidence for the session-state side of Unknown 2
  and re-prices fire 6's interpretation (see there).

### Fire 4′ — MV30-S21-REFSET (replacement ref-set arm; MV-30 video fire 26 of 40)

- **Resolves:** the ref-set axis at the video stage, isolated
  (replaces moot fire 4). The still-stage heavy/compact contrast
  confounded ref load with text load; this pair separates them.
- **Exact inputs:** MV-30 S21 "The Turn" (139.8–146.5s; Hero-led;
  sings "Get back in the hole, the coal is calling loud / Blow it
  smoov off while the judges still proud"; Boss's order beat and the
  crew's back-turn per the prepro — untouched, never fired).
  Step 1 (image): generate STB_S21 on the identical compact recipe
  as fire 3′ (panel sheet only + compact paragraph; Hero at the
  face, crew backs mid-turn behind him).
  Step 2 (video): fire with refs = **panel sheet +
  `shared-cast/theo-von/refs/theo-von-ref-4.jpg` + STB_S21** —
  ref-4 (the Netflix-special flannel shot, the exact extra ref of
  MV-31's heavy stack) is the ONLY difference from fire 3′. Compact
  vehicle text identical in shape to fire 3′ (same paragraph,
  same clause structure; only the scene action differs).
- **Firing discipline:** fires 3′ and 4′ fire **back-to-back in the
  same window**, 3′ first, so window state is shared between arms.
- **Budget line:** MV-30 video, 1 of 16 remaining fires (+1 image
  generation for the still).
- **Outcomes:** 3′ lands / 4′ refuses → ref-4 in the ref set is a
  refusal variable at the video stage (consistent with T11's
  real-photo hypothesis — ref-4 is a real photograph, the panel
  sheet is AI-generated); the heavy stack is retired on evidence,
  not on a confound. Both land → ref-set size is not the binding
  variable at the video stage; the still-stage compact edge (T5)
  is then most likely a text-load or window artifact, and E5-class
  still tests decide it. Both refuse → the window/regime dominates
  both arms (read with fire 3′'s outcome note); the ref-set
  question stays open and is NOT re-bought in this window.
  *Caveat on record:* S20 is a solo scene and S21 is Hero-led with
  a crew back-turn — staging is matched on singer and untouched
  status, not perfectly on ensemble content; a split outcome is
  evidence, not proof.

### Fire 5 — MV30-S22-VETERAN-SAFE (MV-30 video fire 27 of 40)

- **Resolves:** telemetry test (3) / aggregate B3 — is
  Huang-singing refusal character-level, or staging/window?
- **Exact inputs:** MV-30 S22 "The Barred Gate" (146.5–153.0s;
  "Coal mines are calling" ×2; Veteran + Hero call scene —
  **never fired**; run 4 explicitly preserved it as
  assembly-cover-risk). New safest-staging vehicle (written at
  fire time, compact shape): the two sing walking toward the
  barred gate **in profile, drifting to backs**, faces small in
  frame, no frontal singing close-up — the safest call staging in
  the build's vocabulary, safer than S14's refused three-quarter
  profile. Refs: `work/stills/stack/STB_S02_VETERAN.png` (PASS A−)
  + the Huang panel sheet (`shared-cast/jensen-huang/`) for the
  Veteran's line, Von panel sheet for the Hero's answer. Compact
  identity paragraphs for both; explicit 1280×720 wording;
  anti-text clause.
- **Firing discipline:** same fresh MV-30 session as the 3′/4′
  pair, fired after them (so a pair-wide window refusal is read
  before this fire is interpreted).
- **Budget line:** MV-30 video, 1 of 16 remaining fires.
- **Outcomes:** LANDS → the character-level pattern breaks: an
  untouched Veteran singing scene in a fresh window with safest
  staging passes, so the S02/S08/S14 refusal cluster is attributed
  to staging/window, and the remaining Veteran scenes (S26 outro
  call) are planned as normal changed-input fires. REFUSES → a
  first attempt, on an untouched scene, in a fresh window, at the
  safest staging, still refuses: the character-level (identity-gate)
  explanation becomes the working assumption for the Huang
  portrayal, remaining Veteran singing slots default to assembly
  covers, and the stylization test (aggregate's queued E2) becomes
  the next spend — not more staging variants.

### Fire 6 — MV30-S09-T3-NEXTDAY (MV-30 video fire 28 of 40)

- **Resolves:** Unknown 2 — session reset vs scene permanence. The
  highest-information single fire available.
- **Exact inputs — NOTHING changes but the day:** vehicle
  `mv30_s09_vehicle_t2.txt` byte-identical (prop-peak design:
  coupling snap → free cart slams the buffer stop in a spark/dust
  burst on line 2; front three-quarter staging; the reserved A4
  cart naming ITS OVER rides unspent, exactly as written). Refs
  identical: Von panel sheet + approved STB_S05_BALLOON plate
  (`work/stills/stack/STB_S05_BALLOON.png`, PASS A). No rewording,
  no restage, no still swap, no recipe change.
- **Firing discipline — HARD CONSTRAINT:** fired in a fresh session
  on a **later calendar day** than S09's refusals (refusals:
  2026-11-22, runs 2 and 4) — i.e. 2026-11-23 or later. Any edit to
  the design, however small, destroys the test and the fire must
  not be spent. It is the only change-is-time fire in the plan.
- **Budget line:** MV-30 video, 1 of 16 remaining fires.
- **Outcomes:** LANDS → the wall is (at least partly) session/day
  state: blocked-scene retry on a later day, unchanged, becomes a
  scheduling rule, and MV-30's refused-owed set (S09, S10, S15,
  S16, S17) and MV-31's take-owed set (S04, S07, S08, S12, S14,
  S16, S17, S19) are re-planned as next-day unchanged retries
  before any redesign spend. REFUSES → scene permanence is real:
  the refused designs are dead as designed, redesign (genuinely
  new input class) is the only route, and no further unchanged
  retries are bought anywhere.

---

## Firing order (summary)

| Order | Fire | When | Budget |
|---|---|---|---|
| 1 | LAB-DARIO-2 | Fresh session, day 1 | Lab 1 gen (3 of 8 used after) |
| 2 | LAB-HUANG-2 | Same lab session, after fire 1 | Lab 2 gens (5 of 8 used after; 3 remain) |
| 3 | MV30-S20-FIRST (3′) | Fresh MV-30 session | MV-30 video 1 (+1 image) |
| 4 | MV30-S21-REFSET (4′) | Immediately after 3′, same window | MV-30 video 1 (+1 image) |
| 5 | MV30-S22-VETERAN-SAFE | Same MV-30 session, after the pair | MV-30 video 1 |
| 6 | MV30-S09-T3-NEXTDAY | **Later calendar day (≥2026-11-23), fresh session, unchanged** | MV-30 video 1 |

Total spend if all six fire: lab 3 of 6 remaining generations;
MV-30 video 4 of 16 remaining fires (+2 image generations);
MV-31 video 0. Every fire logs the new telemetry fields (latency,
frames produced, face scale) per adopted rule (d).
