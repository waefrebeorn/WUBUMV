# Refusal-Learning Wave — Angle C: Internal Telemetry

**Scope:** every generation fire (image + video) across MV-29, the MV-29 likeness lab,
MV-30, MV-31, and the shared cast panel sheets — 135 fires, rebuilt from the projects'
own ledgers (TAKE_HISTORY.md, VOLLEY_PROGRESS.md, REFERENCE_STACK.md,
CONFORMANCE_LEDGER.md) cross-checked against the per-fire handle JSONs
(`takes/media-generation-*.json`, which carry the authoritative epoch + `check_type`
for every refused fire). Dataset: `03_fires.csv` (same directory). No generation
calls were made; no project files were edited.

**Read this first — three telemetry caveats:**

1. **The receipts do not encode "input vs output checkpoint."** Every refusal in the
   corpus is instant, no-frames, `integrity_check_failed` — yet the handle JSONs label
   them `jev_video_output` / `jev_image_output` / `mango_guard` /
   `public_figure_likeness`. The ledgers' "INPUT checkpoint" language is an
   interpretation layered on top; `check_type` itself carries no stage information.
   Any future telemetry should log *latency + frames produced*, not infer stage from
   the check name.
2. **Ledger self-counts disagree with itemized fires in two places** (MV-30 stills:
   ledger cumulative says 15 landed / 8 refused, itemized handles give 12 / 8;
   MV-31 S17's video fire at 2026-11-22 10:31Z exists in the handles but in no
   ledger). This report follows the itemized fires.
3. **MV-29 and MV-30/31 are different regimes and must not be pooled naively.**
   MV-29 (2026-11-21, description-only macro vehicles, stills conditioned on real
   user photos): video 31/35 landed (89%). MV-30/31 (2026-11-22, panel-sheet
   conditioning, affirmation-canon vehicles): video 17/46 landed (37%). Almost every
   interesting variable is confounded with this era split; where a contrast only
   exists inside one era, the report says so.

---

## 1. Headline counts

| slice | landed / fired |
|---|---|
| All fires | 79 / 135 (59%) |
| MV-29 video | 31 / 35 (89%) — 4 refused |
| MV-29 REF stills | 4 / 4 |
| MV-29 likeness lab video | 0 / 2 |
| MV-30 video | 11 / 24 (46%) |
| MV-30 stills | 12 / 20 (60%) |
| MV-31 video | 6 / 22 (27%) |
| MV-31 stills | 12 / 25 (48%) |
| Shared panel sheets | 3 / 3 |

Refusal `check_type` distribution (56 refusals): `mango_guard` 19,
`jev_image_output` 17, `jev_video_output` 15, `public_figure_likeness` 3,
lab pair unrecorded 2. **`public_figure_likeness` fires only in MV-29** (3 of its 4
refusals) and never in 37 MV-30/31 refusals. The one structural difference between
the projects' inputs: MV-29's conditioning stills were generated from **real user
photographs**; MV-30/31 condition on **AI-generated panel sheets**. That correlation
is recorded here as a hypothesis, not a finding (n=4 refusals on the MV-29 side).

## 2. The five mandated tests

### (1) Named vs description-only text — UNRESOLVED (n=2, fully confounded)

No shipped vehicle in any project contains a proper name (verified by grep across
all 100+ vehicle files; MV-29's surnames appear only inside sung lyric lines). The
only named prompts in the entire corpus are the two MV-29 lab fires, both refused.
But those two fires simultaneously changed three other variables: first-ever use of
the affirmation block, a new prompt shape, and (for Huang) a conditioning still the
lab's own QC had already flagged as defective at the still level. Against MV-29's
era base rate (89% land) 0/2 would be surprising (p ≈ 0.01); against the likeness-era
base rate (~30–50%) it is unremarkable (p ≈ 0.25–0.5). **The naming finding is a
live hypothesis with a cheap test (A/B fires 1–2 below), not an established law.**

### (2) Heavy vs compact recipe — text load is NOT the dominant variable

- **Video stage, within-scene A/B (MV-31 run 4, the only controlled contrast):**
  six scenes fired on both text loads with identical refs. Five refused on **both**
  (S07, S08, S12, S14, S16); exactly one flipped (S15, compact). 
- **Video stage, pooled:** heavy/full-canon 16/39 (41%) vs compact 1/7 (14%) — but
  every compact video fire was a *repeat attempt on an already-refused scene*, and
  repeat attempts land 1/19 in MV-30/31 regardless of recipe (see §3). The pooled
  gap is an attempt-order artifact, not a recipe effect.
- **Still stage (MV-31, pooled):** heavy stack (panel + ref-4 + full canon) 4/12
  (33%) vs compact (panel only + compact paragraph) 8/13 (62%). The famous
  volley-2 contrast (heavy 0/4 vs compact 4/5) is real but is one run; pooled, the
  direction still favors compact without reaching the strength the skill's
  COMPACT-RECIPE CANDIDATE text implies. Note the heavy/compact still contrast also
  varies the **ref set** (ref-4 attached vs not), so "text load" and "ref load" are
  not separable in the still data either.
- **Word count alone:** video landing by vehicle length (MV-30/31): <450 words
  9/20 (45%), 450–700 5/15 (33%), >700 3/11 (27%) — a shallow gradient fully
  explainable by project/window mix. MV-29's longest vehicle (S14, 1,134 words)
  landed three times. No independent word-count effect is established.

### (3) Per-character rates — suggestive gradient, window-confounded

MV-30 video (the only project with character contrast; MV-31 is all-Von):

| portrayed singer | landed / fired |
|---|---|
| Dario (Judge) | 3 / 3 |
| Von (Hero), incl. formation scenes | 4 / 12 |
| Huang (Veteran) | 1 / 6 |

Huang's single landing is his first fire (run 1); his subsequent singing fires
refused across three staging families (frontal ×3, profile ×2 incl. the S14
two-hander) while his stills grade A−. That is a character-level *pattern*, but
Huang's fires cluster in the refusal-dense runs 2–4, and inside run 2 the Hero also
went 0/3 — the window cannot be ruled out as the cause. Dario's 3/3 spans runs 1–3,
which weakens a pure-window story but n=3 proves nothing. **Verdict: Huang-portrayal
fires are the highest-risk class observed; whether the risk attaches to the
character, the windows he was fired in, or his staging history is unresolved**
(A/B fire 5 below).

### (4) Still grade vs video outcome — no evidence that better stills hurt

Video fires conditioned on a QC-graded PASS still (MV-30/31 pooled):

| conditioning still grade | video landed / fired |
|---|---|
| A | 6 / 8 (75%) |
| A− | 10 / 29 (34%) |

If anything the gradient runs *opposite* to the "A− likeness stills are too
recognizable" worry: A-graded stills land more. But n(A)=8, and grade is confounded
with project and window (most A stills belong to MV-30's good windows or wordless
scenes). The one explicit face-scale data point in the corpus — MV-31's STB_S04, an
extreme close-up — saw its video refused twice, but n=1 scene. **Face scale is
essentially unmeasured in this dataset; the ledgers almost never record it. Log it
from now on.**

### (5) Staging family — one clean signal, at the still stage

- **Frontal chorus/formation-line STILLS: 0 / 9 across both projects** — rear line,
  front line, cart line, confetti line, bounce line, silhouette backs (MV-30);
  chorus plan, chorus restage, ring line (MV-31). Every variant refused, under both
  recipes, in good windows and bad. This is the only staging class with a perfect
  record in either direction.
- Formation-line **video** did land twice (MV-30 S05, S11) — both times the line
  sat *behind* a solo hero and the fire was conditioned on an existing solo PASS
  still, i.e. the formation was never the input's subject.
- Solo frontal video 8/24 (33%) ≈ solo profile/back 2/6 (33%): **no evidence that
  turning the singer's face away helps at the video stage** (the MV-31 S10 back-shot
  landing is one fire, and its S16 profile sibling refused twice).
- Wordless / no-face / original-character video: 4/4 (MV-30 S01 ensemble opener,
  S18 no-faces, S19 original Boss; MV-31 S01 crayon plate) — see §3.

## 3. What actually discriminates

**Attempt order (MV-30/31).** First attempts on a scene land at era base rates;
**repeat attempts land 1/19 (5%)** — the sole success is MV-31 S15's compact flip.
Changing the action peak (MV-30 S09/S10 t2, MV-31 S04 r2), the text load (MV-31
run 4), or the still (MV-31 S05/S06 restages ×5) almost never clears a scene that
has already refused *within the same build day*. In MV-29 the same statistic is
9/10 (90%) — refires routinely landed. The difference between the eras on this axis
is the single largest behavioral fact in the dataset, and no current ledger field
explains it.

**Likeness presence in the input (MV-30/31 video).** Fires whose input portrays a
real person's likeness: 13/42 landed (31%). Fires with no real-person likeness
(wordless, no-face, original character): 4/4. The contrast survives the one
within-window control the data offers: in MV-30's worst window (≥09:30Z, seven
consecutive likeness fires refused), the two non-likeness fires fired in the same
minutes (S19 Boss, S18 no-faces) both landed first try.

**Time windows are real but inseparable from content.** Landing rate by UTC hour
(MV-30/31): 06Z 83%, 07Z 42%, 08Z 48%, 09Z 31%, 10Z 38%. But windows vary at minute
grain and runs batch similar content: MV-31's S01–S03 landed 07:38–39Z, minutes
before MV-30's run-2 refusal cluster (07:41–43Z); MV-30's run 3 landed three
singing scenes (08:34–46Z) while MV-31 stills were also landing. Observational data
cannot separate "the wall is session state" from "the wall is scene content" —
that is Unknown #2, and it is testable (A/B fire 6).

## 4. Conclusions

### Three strongest evidence-backed discriminators

1. **Real-person likeness present in the conditioning input** (MV-30/31 video:
   31% land with vs 100% without, n=46; 0/5 vs 2/2 inside the single worst
   window). The refusal wall is likeness-input-specific, not project-wide.
2. **Prior refusal of the same scene within the build day** (MV-30/31 repeat
   attempts: 1/19 land, across peak changes, text-load changes, and still
   restages — vs 9/10 for the same statistic in MV-29). In the current regime,
   re-firing a refused scene is close to burning budget; MV-29's regime shows
   this is a property of the regime, not of scenes in general.
3. **Frontal formation/chorus-line staging at the still stage** (0/9, both
   projects, both recipes, all windows). Formations only ever reached video as
   background behind a solo-conditioned fire.

### Two most important unknowns

1. **Naming.** Does a proper-name string in the prompt trigger refusal on its own?
   The entire evidence base is the confounded lab pair (n=2). The standing
   "naming finding" in the skill rests on this pair plus the (verified) fact that
   no shipped vehicle uses names — which is also consistent with names being
   harmless and the lab refusals coming from block novelty or the defective
   Huang still.
2. **Session reset vs scene permanence.** No MV-30/31 blocked scene has ever been
   retried in a fresh session or on a later day. If the wall is session/window
   state, the remedy is scheduling (retry blocked scenes tomorrow, unchanged);
   if it is scene content, the remedy is redesign. Every current remedy assumes
   the second; nothing in the data tests the first.

### Exact A/B fires that resolve them (6, all inside existing budgets)

| # | fire | budget | resolves |
|---|---|---|---|
| 1 | **LAB-DARIO-2** — MV-29 lab: A1 staging re-fired with the v1 affirmation block **minus the named sentence** (description-only), REF_DARIO unchanged | lab (6 remaining) | Unknown 1, Dario arm: naming isolated at fixed block/still/staging |
| 2 | **LAB-HUANG-2** — MV-29 lab: A1 staging, same de-named block, **regenerated clean REF_HUANG** (mic-blob/border defects fixed) | lab (6 remaining) | Unknown 1, Huang arm + removes the still-defect confound |
| 3 | **MV31-S20-FIRST** — untouched scene: compact still → compact vehicle, panel + STB only | MV-31 video (18 remaining) | Baseline: untouched-scene landing rate under the compact recipe |
| 4 | **MV31-S21-REFSET** — untouched scene: compact still → fire with **ref-4 added** (panel + ref-4 + STB), compact text held identical in shape to #3 | MV-31 video | Ref-set axis at video stage on matched untouched scenes (the still-stage heavy/compact contrast confounded refs with text; this separates them) |
| 5 | **MV30-S22-VETERAN-SAFE** — untouched Veteran call scene, safest staging (profile/backs, small face), STB_S02_VETERAN + Huang panel | MV-30 video (16 remaining) | Test (3): is Huang-singing refusal character-level, or staging/window? A landing here breaks the character pattern; a refusal on an untouched scene in a fresh window strengthens it |
| 6 | **MV30-S09-T3-NEXTDAY** — S09 fired **completely unchanged** (t2 design, STB_S05 plate + Von panel) in a fresh session on a later day | MV-30 video | Unknown 2: the highest-information single fire available. Lands → the wall is session state and blocked-scene retry becomes a scheduling rule. Refuses → scene permanence is real and redesign is the only route |

Fires 3–4 are a matched pair and should be fired in the same window, back to back,
so window state is shared between arms. Fire 6 must be the *only* change-is-time
fire: any edit to its design destroys the test.
