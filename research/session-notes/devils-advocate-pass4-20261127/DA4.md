# DEVIL'S-ADVOCATE PASS 4 — WuBu's own research machinery (2026-11-27)

Order: user Telegram msg 1251 — "devils advocate your own stuff and improve
every research loop, never wait or ask for my input." Method: disk audit of
the full loop — intake → registration → study waves → aggregations → annex
folds → consumption. Every finding cites the file and line/count it rests
on. Fixes name the file changed and the change; the parent applies them.

Headline: **the loop is honest at the source and faithful in the middle —
it leaks at the ends.** Studies don't overclaim (verified), aggregations
don't lose devices (verified, 5/5 samples). The damage is that nothing
consumes the output, later folds duplicate earlier ones unchecked, and
corrections never travel back to the files they correct.

---

## F1 — THE PACKET HAS NO CONSUMER (highest damage)

130+ transplant items sit in `new-era/NEW_SLATE_PACKET_2026-11-25.md`
(74,917 bytes; Part A alone = 67 items). Nothing downstream reads it:

- `grep -rl NEW_SLATE_PACKET` across `~/workspace/wubutv-network` hits
  only the five SUPERSEDED show bibles (which point at the packet as
  their replacement) and `THE_BIG_JAR_E1_PLAIN_STORY_DRAFT.md`.
- Zero hits in `~/workspace/custom-skills/` or `/opt/muse/skills/` — no
  skill routes a writer to the packet.
- `new-era/E3_PRODUCTION_BRIEF_TEMPLATE.md` — the document script
  production actually starts from — never mentions the packet or the
  annex (its only "slate" hit is an unrelated morph table row).
- The five new shows have **no bible files**: `new-era/shows/` holds
  only the superseded SHOW-1..SHOW-5. The packet is their only spec.
- The BIG JAR plain-story draft contains zero references to "annex"
  (grep: no hits) — it predates the folds, fairly, but it proves the
  default: writing happens from memory, not from the bank.
- The only consumption rule is a sentence inside the packet itself
  (annex header: "When writing any episode, read the show's bible
  section AND every annex item that names the show") — self-referential
  and unenforced. Would a script written tomorrow differ because Part E
  exists? Only if the parent remembers to grep 75 KB. That is not a
  mechanism.

**FIX (parent, no user input):**
1. `NEW_SLATE_PACKET_2026-11-25.md` — add a CONSUMPTION CHECKLIST block
   directly under the annex header: one line per show, to be copied into
   each script's header when written: "Annex items read for <SHOW>:
   A#… / B(sources)… / C… / D / E — used: …; rejected: …".
2. `new-era/E3_PRODUCTION_BRIEF_TEMPLATE.md` — add one step to the
   intake section: "Before drafting, extract the show's annex items
   from NEW_SLATE_PACKET_2026-11-25.md Parts A–E into the episode
   folder as ANNEX_EXTRACT.md; the script header must cite it."
3. Create the five per-show extracts once (`new-era/annex-by-show/
   THE_BIG_JAR.md` etc.) so "read every item" is a 10-minute read, not
   a five-part grep; each fold thereafter appends to the show file in
   the same pass it appends to the packet.

## F2 — LATER FOLDS NEVER DEDUPE AGAINST EARLIER PARTS

Part A's aggregation deduped *within itself* (cross-show merges,
"banked at X #n" cross-references — genuinely good). Parts B–E were
appended with no cross-check, so the same device is banked repeatedly
under new names, and the bank's size overstates its contents:

- **Value written on the body** — ≥7 items, ≥5 names: Part A FACE #4
  (foundation fake / forehead price), FACE #5 (tally under the makeup),
  BIG JAR #1 ("Paint the running count — the worn number"), BIG JAR
  #17 ("Wear the count", chest chalk); Part B wapiliwatatu (the
  forehead word, packet line 557); Part E BIG JAR ("the stamp that can
  upgrade"), FACE ("the re-stamp ceremony"), LANDLORD ("the baby reads
  foreheads"). Packet-wide: "forehead" ×8.
- **Failed tools stuck on the jar** — Part A BIG JAR #5 (clipcraft7)
  AND Part B wapiliwatatu BIG JAR item (1): same device, two sources,
  no cross-reference either way.
- **Costume token / identity constant** — Part A FACE #12 (mviews3's
  red scarf), Part C morepets2026 → BIG JAR (costume-token casting),
  Part C xaiworlds → FACE (costume-token identity): 3 folds of one
  device.
- **Mirror as ledger** — Part A FACE #1, #7, #10 and PETALS #1, then
  Part E adds mirror bookend (BIG JAR) + mirror ledger (FACE) as if
  new. Packet-wide: "mirror" ×11.

Damage: a writer cannot tell independent confirmations from repeats,
and mutually exclusive variants (paint the count on the jar vs chalk it
on the chest vs stamp it on the forehead) sit side by side with no
ruling on which one the show actually uses.

**FIX:** one dedupe pass over `NEW_SLATE_PACKET_2026-11-25.md`: add a
DEVICE INDEX at the annex head mapping device families → canonical
item + variants (families already visible: WORN NUMBER, PRINTED LAW,
COUNTED ROWS, COSTUME TOKEN, MIRROR LEDGER, DIMINISHING RETURNS);
prefix each duplicated item in Parts B–E with "≈ DEVICE INDEX:
<family>" — annotate, never delete (provenance is the bank's value).
Add to the packet head: "Every fold checks the DEVICE INDEX before
appending; a device already indexed is appended as a variant line, not
a new item."

## F3 — CORRECTIONS NEVER PROPAGATE BACK TO THE CORRECTED FILE

- W3's completion study proved boss_bee_ is a **distributor** spanning
  ≥2 factories (Cantina + TrendStory.io). The file it corrects —
  `lilypads/boss_bee_-20261127/BACKLOG_STUDY_2026-11-27.md` line 31 —
  still reads "**Original factory account**" with no banner. Anyone
  reading the Tier 3 file alone (the normal case) gets the superseded
  claim.
- The packet contradicts itself the same way: the annex header (packet
  ~line 128) still says the five top-up studies "are being completed
  separately", and Part A's copied footer still says they "contribute
  nothing here" — while Part C, ~430 lines later, contains their
  transplants. Folds append; they never edit the claims they resolve.

**FIX:** (1) Prepend a two-line SUPERSEDED banner to
`boss_bee_-20261127/BACKLOG_STUDY_2026-11-27.md` pointing at
`COMPLETION_STUDY_2026-11-27.md` in the same folder. (2) Edit the two
stale sentences in `NEW_SLATE_PACKET_2026-11-25.md` (annex header +
Part A footer) to point at Part C. (3) Standing rule, added to the
packet head beside the F2 rule: "A correction edits the corrected file
(with a banner) as well as the correcting one; a fold that resolves a
'missing' note edits the note in the same commit."

## F4 — SAMPLING WAS REPORTED AS COVERAGE; NO DEBT LEDGER REGENERATES

The triage was honest: `BACKLOG_TRIAGE_2026-11-27.md` line 40 declares
"Rule for Tier 3: one post per creator first (the highest-signal one)".
The leak is downstream: completion reporting collapsed creator-coverage
into post-coverage ("all 29") until the user caught it himself (msg
1247) and ordered the completion waves. The only debt artifact,
`lilypads/UNSTUDIED_IDS.txt` (5 IDs), is a one-off snapshot and already
stale: 2126013383405097249 has since been studied (clipcraft7
addendum), the three boss_bee_ IDs were closed by W3, and
2126040159120658824 sits in W2's scope. When W1–W4 land, nothing
recomputes the debt — "zero owed" will again be an assertion, not a
measurement.

Quantified debt at wave launch (parent audit, 2026-11-27): 124
registered posts across all lilypad SOURCES.md files; Tier 1+2+3 full
reads covered ~74; ~50 registered posts had never been fully read.
Whole-folder debt is small (96 creator folders; the one long-standing
scaffold, adrienbodson-20261125, was in fact studied on 2026-11-27 —
see F6: the debt there is duplication, not absence).

**FIX:** add `debt_scan` to `~/workspace/tools/lilypad-intake/
lilypad_intake.py` (or a sibling script): walk every
`lilypads/*/SOURCES.md`, extract status IDs, grep all study files
(BACKLOG_STUDY*, COMPLETION_STUDY*, BACKLOG_STUDY_ADDENDUM*, report.md)
for each ID, and write `lilypads/STUDY_DEBT.md` — owed IDs per creator
plus a total. Add one line to every future wave brief: "Final step:
run debt_scan; the wave is not complete while STUDY_DEBT.md lists an
owed ID in its scope." The wave-completion claim becomes a file with a
number in it.

## F5 — CONVERSION HAS NO OWNER, NO QUEUE, AND RISING COST

The slate landed 2026-11-25. Since then the loop has read 100+ posts
(Tier 1: 25, Tier 2: 20, Tier 3: 29, top-up: 5, addendum: 1, completion
waves: ~50 in flight) and produced: **1 plain story** (THE BIG JAR,
draft file dated Nov 26), **0 scripts**, and **0 plain stories for the
other four shows**. The user's BIG JAR verdict legitimately gates that
one show's script — it gates nothing else. No work order has ever
named a plain story for SHE TOOK MY FACE, NO TALKING AT THE TABLE, ONE
MILLION PETALS or MY LANDLORD IS A BABY. Meanwhile every fold raises
the cost of the unwritten scripts: a BIG JAR writer now owes ~33 annex
items (18 in Part A, ~8 across Part B, 4 in Part C, Part D, 2 in Part
E) in three different organizations. The loop keeps ordering input
because input is always orderable; conversion is in nobody's brief.

**FIX:** (1) Add a CONVERSION QUEUE table to the head of
`NEW_SLATE_PACKET_2026-11-25.md`: five rows (one per show) — next
artifact, state, blocker. Standing rule in the same block: "No new
study wave is ordered while a conversion row has sat at 'not started'
for >48h without a named blocker." (2) When W1–W4 land, the next four
work orders are the four missing plain stories (parent-written, per
the msg-748 authorship rule) — not another wave. (3) F1's per-show
extracts are the conversion input; building them counts as conversion
work, not study work.

## F6 — SPLIT FOLDERS + DOUBLE LEDGER ENTRIES PER CREATOR

Intake dedupes by name-match against the master ledger
(`wubutv-network/musicvideo/visual-forms/SOURCES.md`), but folder
scaffolding is date-stamped and unconditional, so one creator
accumulates parallel records:

- **Adrien Bodson**: folders `adrienbodson-20261125` (scaffold still
  headed "INTAKE — NOT YET STUDIED") and `adrienbodson-20261127` (the
  completed study); ledger entries #107 (queued form) and #144
  (studied form) in visual-forms/SOURCES.md (lines 461 and 609). The
  study was done — the records just never merged.
- Same pattern: thecontentlab01 ×3 folders (20261119 / 20261122 /
  20261125 — Tier 1 aggregated the -20261122 folder while -20261125
  also registers posts), clipcraft7 ×3 (incl. a separate
  clipcraft7-aggregation folder), aesthetic_misss under two spellings
  (aestheticmisss-20261118, aesthetic_misss-20261125), boss_bee_ as
  bossbee-20261118 + boss_bee_-20261127 + bossbee-fakebody-20261124.
- The boss_bee_ split is the direct cause of F3's error: the 2026-11-18
  text-operator profile and the 2026-11-27 videos were read in
  isolation, and W3's brief had to order the reconciliation by hand.

**FIX:** (1) `~/workspace/tools/lilypad-intake/lilypad_intake.py`:
before scaffolding, glob `lilypads/` for an existing folder matching
the creator slug (underscore-normalized); reuse it and append a dated
section instead of creating a new dated folder. (2) In
visual-forms/SOURCES.md, merge Bodson #107 into #144 (retitle #107
"→ see #144"). (3) One-time: add a "CANONICAL FOLDER: <path>" pointer
line to the SOURCES.md of each non-canonical folder in the five split
cases above.

## F7 — EVIDENCE CAVEATS ARE STRIPPED AT AGGREGATION

Every sampled study carries an honesty section — clipcraft7's "Limits
of this pass" (ASR corroboration for 1/19 posts at write time; two
reads explicitly inference-flagged), eatsimple_x's "Honest scope",
W3's "Evidence index". Neither aggregation file carries per-item
evidence levels, and the packet carries none. Consequence: Part A FACE
#3 and #7 state Sweet Revenge mechanics flatly, though the source
study flags the Parts 3–5 ending as inference from caption fragments
("Her / Wife / Now"). A writer cannot tell an ASR-verified device from
a frame-inferred one — and under the refusal-learning doctrine,
evidence class is exactly what decides how hard to lean on a device.

**FIX:** one-line change to the aggregation format (both
TIER*_TRANSPLANTS_AGGREGATED files' successors and every wave brief):
each transplant item carries a trailing evidence tag copied from the
source study's limits section — [ASR] / [frames] / [frames+inference].
Retro-tag Parts A–E in the same pass as the F2 dedupe; the tags ride
along into the F1 per-show extracts.

## F8 — NO REVISIT CADENCE FOR FACTORIES THAT SHIP DAILY

Creators are studied once; the rotation (`visual-forms/
LILYPAD_ROTATION.md`) advances to *new* creators by hop chain. The
only refresh in the whole corpus — clipcraft7, 2026-11-18 →
2026-11-27 — happened because the user personally sent 19 more posts
(followers 156,661 → 171,678 in the interval; Sweet Revenge ran to
Part 7). Left to itself, the loop's picture of its most important
factory would still be nine days stale. The completion waves close
the *backlog*; nothing watches the *front edge*.

**FIX:** the F4 debt scan gains a STALE section in STUDY_DEBT.md:
creators whose last study is >7 days old and who ship serials (flag
set manually per creator in their SOURCES.md: `serial: yes`) are
listed as refresh-owed; the rotation's next-run instructions in
LILYPAD_ROTATION.md gain one line: "Before starting a new hop, clear
any refresh-owed serial factory with a one-post delta study."

---

## HEALTHY — WHAT THE AUDIT COULD NOT BREAK

Devil's advocate cuts both ways; these were tested and held:

- **Aggregation fidelity is excellent.** 5/5 sampled studies lost zero
  transplant items between study and aggregation: zombieonearth_
  4/4, mviews3 3/3, eatsimple_x 6/6, clipcraft7 10/10, wapiliwatatu
  verbatim (study TRANSPLANT == packet Part B text, word for word).
  The leak is not where anyone would guess.
- **Study honesty at the source.** Sampled claims verified against
  evidence files: clipcraft7's quoted line "A little foundation, a
  million on my forehead and I'm ready" exists verbatim in
  `clipcraft7-20261127/work/asr/2125833369996967941.json`; W3's
  grievance-jab figure (1,198,280 views) matches
  `_w3_work/fx_1818223507110547762.json` exactly, as does "The Bigger
  cake" at 174,980; fatosgngr35's "wordless" rests on two concordant
  ASR passes, documented in the study; mviews3's study states "1 of 3
  queued" on its face instead of implying full coverage.
- **Repost honesty.** Studies flag aggregator/repost status rather
  than laundering it (clipcraft7's three source brands, wapiliwatatu
  = MemeBomba reposts, W3's distributor correction, munnaqpj's
  narration–visual divorce reported as a negative finding).
- **The triage declared its sampling in writing**
  (BACKLOG_TRIAGE_2026-11-27.md line 40) — the F4 failure was in
  completion reporting, not in the plan.
- **Wave formats are foldable.** Headers and honesty-section names
  differ across waves (Limits of this pass / Honest scope / Evidence
  index), but every study carries a greppable `## TRANSPLANT` naming
  slate shows — five folds were built from them, and W3's completion
  study is fully self-documenting (coverage table + evidence index).
  The format risk is real but second-order; F7's tag is the fix that
  matters.
- **The verdict quarantine held.** The annex marks BIG JAR items as
  post-verdict ammunition, and the E1 plain-story draft (Nov 26) is
  byte-untouched by every fold.
- **The duplicate backlog addendum drifted in form, not content:**
  `BACKLOG_ADDENDUM_2026-11-27_late.md` holds 4 status IDs, all 4
  already in BACKLOG_2026-11-27.md. Merge it away on the next backlog
  edit before that stops being true.

---

*Pass 4 scope note: W1/W2/W4 completion studies were still in flight
during this audit; their folds are not yet in the packet and were
judged by brief shape and by W3's landed study. If their folds repeat
the F2/F7 patterns, that is confirmation, not new damage.*
