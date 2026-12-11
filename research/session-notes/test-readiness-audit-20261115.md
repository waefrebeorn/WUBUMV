# Test-Readiness Audit — Slopcannon pipeline vs the incoming TEST track

Date: 2026-11-15 (~06:40 EST). Trigger: Telegram msg 433 — the user will send a
TEST MUSIC track and judge the build. Audit is READ-ONLY; nothing was fired,
generated, or probed. Verdicts ordered by severity for the test build at the end.

**Overall: READY WITH FIXES.** The pipeline core — stages, gates, tooling,
ledgers, WUBUMV sync — is sound and current. Every gap found is
documentation-level, fixable in minutes, and needs no generation or spend.
The one real risk: a fresh coordinator reading the docs literally can be
misled at three points (intake, plan gate, delivery wording). Fix those
before the test track lands and the build runs clean end-to-end.

---

## 1. Slopcannon skill (local) — READY, with 2 wording gaps + 1 cosmetic staleness

`~/workspace/custom-skills/slopcannon/SKILL.md` (889 lines, 74,643 B, updated
2026-11-15 09:30Z). Read in full.

Present and coherent:
- Eight stages in order, each gated; tempo-gospel master rule with the
  AAC/CRF-18 delivery law up front.
- WORD-SYNC (per-word anchors, phrase-level smooth warp, swing keyframes,
  bad-word montage rule, snapper/F0/mouth-openness error models,
  singer-cut discipline) — current.
- CONTINUITY METHOD incl. resume chaining and THE LOOPHOLE portal-chain
  section (2026-11-15).
- **G7 gate: PRESENT** (Stage 5) — full spec: faster-whisper large-v3-turbo
  int8, no VAD, word-set overlap vs SCENE-PLAN words, <0.5 REJECT, three
  hand-check override classes, wrong-segment fixture, honest scope limits.
- **Event doctrine: PRESENT** — Stage 3 EVENT column gate (distinct within
  the video, checked against USED_EVENTS, signature-tier spacing, vehicle
  leads with the event) + Stage 5 EVENT-READ TEST + the 2026-11-15 study
  event options (gag-transformation timing, cognitive-glitch/scale-violation
  class, THE SOFT THREAT, ONE COHERENT ELSEWHERE, dose note).
- **Taste rules: PRESENT** — banger test (frame 0 = peak image, START
  ALREADY TRANSFORMED, first cut ≤2.5 s, muted 3-second test), per-section
  energy arc, G6 counted rules + Rule-of-Six triage, head/tail trim law,
  picture-leads-the-beat, motion match at joints, vehicle LOOK BLOCK,
  pose-as-cut, post texture pass + grain-toggle test.
- Internal tensions self-resolve: the MV-2 v6 0.80–1.25 band vs the
  per-word warp law is adjudicated by the 55-rule fold ("this section
  governs"; band = generation criterion, warp law = assembly placement),
  matching MV-18/19/20 shipped practice.

GAP 1a (moderate — stall risk): Stage 3's gate still reads "the user
approves the plan by scene number before any render spend." That is
pre-autonomy wording and contradicts standing autonomy (user 2026-09-29;
reaffirmed inside this same document at Stage 4: volleys proceed
autonomously, never framed as waiting on the user). A coordinator that
follows Stage 3 literally parks the test build awaiting a plan approval
the user will never be asked for.
FIX: amend the Stage 3 gate to: plan written to the project record and
self-approved under standing authorization; the user sees the plan in the
delivery, not before spend. (Both copies — they are byte-identical, §2.)

GAP 1b (moderate — delivery-stage confusion): Stage 0 and Stage 6 both say
"no chat copy" (2026-11-05 rule), while Stage 7's CHAT SIZE RULE
(2026-11-06) mandates a ≤50 MB bitrate-capped delivery encode of the same
cut whenever the house master exceeds 50 MB — which every MV-15…MV-20
house master did, and all six shipped exactly such a copy. The 2026-11-05
rule meant "no 9:16 reframe / no separate chat version"; read literally
today it forbids the file delivery actually requires.
FIX: reword Stage 0/6 to "no 9:16 reframe, no separate chat version —
chat delivery is a size-capped encode of the same 16:9 cut per Stage 7."

Cosmetic: Stage 7 describes mv-kickstand-nag as nudging "only when a
project has waited over 6 hours on the user" — stale (the live ladder is
1/5/10/15/25-min rungs on 20-min thresholds and never waits on the user).
No build impact; fix in the same pass.

First-second standard: the phrase "first second" appears nowhere in the
skill, but the operative MV rule is present and stricter (frame 0 = peak
image, first cut ≤2.5 s, muted 3-s test, start-already-transformed).
No gap for the test build; the msg-432 first-second doctrine is a
station-writing workstream, not an MV-skill omission.

## 2. WUBUMV copy of the skill — READY (in sync, committed, pushed)

`~/workspace/wubumv/skills/slopcannon/SKILL.md` is **byte-identical** to the
local copy (diff empty; both 74,643 B). `references/` (11 files) identical,
`skill.yaml` identical, and both companion skills (visual-mv-forms,
video-api-mastery) identical across the two trees. The sync is committed
(b4e46b1 "Incorporate 2026-11-15 study liftables into workflows", on top of
205aae4 research mirror and 4d3ab86 panels research) and pushed —
local HEAD == origin/main, working tree clean except the known untracked
`SKILL.md.bak-2026-11-13-g7` (left alone, per standing note).

## 3. Event library + USED_EVENTS ledger — READY (current through MV-20)

`~/workspace/wubumv/studio/event-library/` holds all five files
(EVENT_LIBRARY.md 577 lines / 64 events, USED_EVENTS.md 414 lines,
WINNERS_CANON.md, WORKFLOW.md, PROPOSED_SKILL_RULE.md). USED_EVENTS carries
blocks for MV-18 (line 253), MV-19 (line 304) and MV-20 (line 367 — 34
shipped events, room-transformation family, plus FAILED/restaged notes).
The Stage 3 ledger check has everything it needs for MV-21.

## 4. Intake path — GAP (highest severity for a fresh coordinator)

There is **no single standing intake checklist for MV-21**, and the doc
Stage 0 points to is the wrong era:

- `references/intake.md` is station-era text. It asks "which job the track
  is for… anthem, serial bed, channel sting or pips motif" and registers
  the track as "a MUSIC_TAG source with a bed id" — neither concept exists
  in the MV pipeline; no MV stage consumes a bed id. It names only
  `track.mp3` (actual MV-16…20 practice: keep the delivered Suno file as
  `track.mp4` AND extract `track.mp3`), and it omits the required measured
  steps entirely: audio analysis first, performed word-grid extraction,
  AUDIO_ANALYSIS.md, REFERENCE_STACK.md, PROGRESS seeding, INTAKE_LOG row
  format for an MV.
- The good standing steps exist only inside
  `musicvideo/intake/MV16-20_INTAKE_QUEUE.md` ("Standing intake steps",
  5 items: measured tempo/energy first; performed grid via large-v3-turbo;
  one 16:9 / AAC / CRF 18 / chat ≤50 MB; event gate + USED_EVENTS;
  research→improvement→SLERM between builds) — a spent batch doc a fresh
  coordinator has no reason to open.
- The full project template itself is proven on disk (MV-20 root carries
  track.mp4 + track.mp3 + lyrics.txt + AUDIO_ANALYSIS.md +
  LYRIC_TIMELINE.md + SCENE_PLAN.md + REFERENCE_STACK.md + MV20_PROGRESS.md
  + the standard ledgers), and the skill's "project record" section lists
  the required files — so the shape is known; only the step-by-step is
  missing/stale.

FIX: rewrite `references/intake.md` (both copies) as the MV-21 checklist:
queue-doc's 5 standing steps + project-record file list + Stage 0's rights
question + track.mp4/track.mp3 handling + INTAKE_LOG row; delete the
job/bed/MUSIC_TAG language outright.

## 5. Tooling on disk — READY, one minor note

- `g7_check.py`: present at exactly the path Stage 5 cites
  (`musicvideo/detection-research/g7_wrong_lyric/g7_check.py`, 10,039 B,
  parses clean; fixture + validation results alongside).
- C11 tools: built ELF x86-64 executables on disk under
  `detection-research/` (c11_mir, c11_tsm, c11_flow, c11_voice, c11_sep,
  c11_casa, c11_vibrato…), sources mirrored in `~/workspace/wubumv/tools/`
  (c11_mir, c11_sep, c11_tsm, c11_flow, c11_superflux, c11_voice,
  c11_vibrato, c11_casa, mdx_stemact, tempo-energy, lyrics…).
- Minor: **dadaspec has no canonical home.** Byte-identical copies
  (md5 4a3eecae68c7208892e36ff19b034e9d) sit in MV-11/12/13 `analysis/`
  only; MV-16…20 projects carry none, and no skill names a path for it.
  A coordinator can lift it from MV-13 today, but the fix is trivial:
  copy `dadaspec.py` to a canonical tools path and name it in the
  intake/analysis step.

## 6. Generation budget — READY as far as disk can say (no probe made)

- Last fires on record: **MV-20, 2026-11-14 — 39 video + 2 image, zero
  429s, zero refusals**, recorded independently in both the MV-20
  GATE_LOG.md ("zero 429s, zero refusals") and the USED_EVENTS MV-20
  block. MV-19's build likewise completed 2026-11-14.
- Last known 429 state: MV-18's park on 2026-11-13
  (`video_daily_budget_exhausted`), cleared 2026-11-14 by the
  user-ordered probe; every build after it fired clean.
- Caveat, stated plainly: disk cannot prove today's budget. Per standing
  rule the API was NOT probed; the test build's first volley is the
  probe, and a 429 there is a hard stop, not a pipeline defect.

## 7. Incorporation state of the banked forms — 2 IN, 2 PARTIAL, 2 GAP

| Form | Slopcannon | visual-mv-forms | Research report |
|---|---|---|---|
| THE LOOPHOLE | ✅ Continuity: portal-chain transitions + universal-joint heads/tails | ✅ named form + decision-table rows | kurupuri0 |
| gag-transformation | ✅ Stage 3 event option (a) + Stage 5 transformation timing read | ✅ THE GAG-TRANSFORMATION | kurupuri0 |
| THE KEYHOLE | ❌ not named | ✅ named form + decision-table row (bumper/dread row) | surreailist |
| THE FOG SEAM | ❌ not named | ✅ named form + decision-table row | surreailist |
| THE LIQUID WALL | ❌ | ❌ | taketo-muroi only |
| THE VERIFICATION FREEZE | ❌ | ❌ | taketo-muroi only |

Also incorporated beyond the asked list: START ALREADY TRANSFORMED,
cognitive-glitch/scale-violation event class, THE SOFT THREAT, ONE
COHERENT ELSEWHERE (all Slopcannon Stage 3, commit b4e46b1).

FIX: fold THE LIQUID WALL (peak-frame recipe) and THE VERIFICATION FREEZE
into visual-mv-forms as named forms and add one Stage 3 event-option line
in Slopcannon naming all four surreailist/Muroi forms, so a plan can cite
them without leaving the skill set. (The parent's msg-433 follow-up —
distilling all banked research into build-ready playbooks — was already
being launched in parallel with this audit; as of audit time these two
forms are not yet in any doc a test-build coordinator would read.)

---

## Severity order for the test build

1. **§4 Intake** — the first thing a fresh coordinator reads (Stage 0 →
   references/intake.md) is station-era and omits the measured steps.
2. **§1a Stage 3 user-approval gate** — literal reading stalls the build
   before spend; contradicts standing autonomy inside the same document.
3. **§7 LIQUID WALL / VERIFICATION FREEZE (+ KEYHOLE / FOG SEAM naming)**
   — the newest banked forms aren't in the skill docs yet, so the test
   build can't be judged against the full new standard.
4. **§1b "No chat copy"** — Stage 0/6 wording vs Stage 7's mandatory
   ≤50 MB delivery encode; Stage 7 wins in practice, but the wording
   invites a delivery-stage refusal.
5. **§5 dadaspec canonical home** — minor; identical copies exist to lift.
6. **§1 cosmetic kickstand staleness** — no build impact.

Everything else audited (§2 sync, §3 ledgers, §5 tooling core, §6 budget
record, G7, event doctrine, taste rules) is READY as-is.
