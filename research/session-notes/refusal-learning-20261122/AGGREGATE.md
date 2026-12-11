# Refusal-Learning Wave — AGGREGATE (2026-11-22)

**Inputs:** Angle A `01_ingest_and_prompt.md` (online: how working pipelines
ingest references + prompt likeness), Angle B `02_refusal_mechanics.md`
(online: screening mechanics), Angle C `03_telemetry.md` + `03_fires.csv`
(internal: all 135 fires across MV-29, the MV-29 likeness lab, MV-30, MV-31,
shared panel sheets, rebuilt from ledgers + per-fire handle JSONs).

**Grading key:** ESTABLISHED = measured on our own platform or documented by
vendors/multiple independent sources with no contradicting internal data ·
CANDIDATE = plausible, externally supported or internally suggested, named
test pending · REJECTED = contradicted by the telemetry or by documentation.
**Conflict rule (per the wave brief): where the online research and the
internal telemetry disagree, the telemetry wins** — it is our own measured
data on our own platform.

**Post-dataset reconciliation:** the telemetry dataset closed before MV-31
run 5 finished. Run 5 has since fired 4 more MV-31 video fires (S17 refused,
S19 refused, S20 LANDED, S25 LANDED), bringing MV-31 video to 8 landed /
26 itemized fires (the project ledger says 25 fired / 15 remaining of 40 —
the 1-fire difference is the unledgered S17 handle fire the telemetry
counted). Run-5 datapoints are folded into the grades below where they bite.

---

## Headline verdicts

1. **The refusal wall is likeness-input-specific, not project-wide.**
   MV-30/31 video fires whose input portrays a real person's likeness landed
   13/42 (31%); fires with no real-person likeness (wordless, no-face,
   original character) landed 4/4 — and the contrast survives the one
   within-window control (in MV-30's worst window, 7 consecutive likeness
   fires refused while 2 non-likeness fires in the same minutes landed
   first try). [ESTABLISHED — telemetry §3]
2. **A scene that refuses once in the MV-30/31 regime is, for that build
   day, done.** Repeat attempts land 1/19 (5%) — across action-peak changes
   (MV-30 S09/S10 t2, MV-31 S04 r2), text-load changes (MV-31 run 4), and
   still restages (MV-31 S05/S06 ×5). The sole success is MV-31 S15's
   compact flip. In MV-29's regime the same statistic is 9/10 — this is a
   property of the regime, not of scenes in general. Same-day refires of
   refused scenes are budget burn. [ESTABLISHED — telemetry §3]
3. **Frontal formation/chorus-line stills never land: 0/9** across both
   projects, both recipes, good windows and bad (rear line, front line,
   cart line, confetti line, bounce line, silhouette backs, chorus plan,
   chorus restage, ring line). Formation *video* landed twice (MV-30 S05,
   S11) — both times the line sat behind a solo hero and the fire was
   conditioned on an existing solo PASS still. The formation was never the
   input's subject. [ESTABLISHED — telemetry §2(5)]
4. **Text load is NOT the dominant variable.** The only controlled contrast
   (MV-31 run 4: six scenes fired on both text loads with identical refs)
   flipped exactly one scene (S15); five refused on both. The pooled
   heavy-vs-compact video gap is an attempt-order artifact (every compact
   video fire was a repeat attempt on an already-refused scene). At the
   still stage the direction favours compact (pooled 8/13 vs 4/12) but
   confounds text load with ref load (ref-4 attached vs not). Vehicle word
   count alone shows no independent effect (MV-29's 1,134-word S14 vehicle
   landed three times). [ESTABLISHED that text load is not dominant —
   telemetry §2(2); the still-stage compact edge stays CANDIDATE]
5. **The naming finding is DEMOTED from standing law to hypothesis.**
   The entire internal evidence base is the MV-29 lab pair (n=2), and it is
   fully confounded: those fires simultaneously introduced the affirmation
   block, a new prompt shape, and (for Huang) a conditioning still the
   lab's own QC had already flagged as defective. Against MV-29's era base
   rate 0/2 is surprising; against the likeness-era base rate it is
   unremarkable. The *practice* (no proper names in visual prompt text)
   stays — it is externally documented as an independent text-side
   tripwire and costs nothing — but the *causal claim* ("naming caused
   the lab refusals") is unproven until A/B fires LAB-DARIO-2 /
   LAB-HUANG-2 land. [DEMOTED — telemetry §2(1); practice retained on
   Angle A §2.5 / Angle B §1.3 external documentation]
6. **Every refusal in our corpus is instant, no-frames,
   `integrity_check_failed` — and the receipts do not encode which
   checkpoint fired.** Handle JSONs label identical-looking refusals
   `jev_video_output` / `jev_image_output` / `mango_guard` /
   `public_figure_likeness`; `check_type` carries no stage information.
   All "INPUT checkpoint" language in our ledgers is interpretation.
   From now on telemetry logs latency + frames produced + face scale —
   the behavioral signals that actually discriminate. [ESTABLISHED —
   telemetry caveat 1; consistent with Angle B's finding that
   `integrity_check_failed` appears in no public vendor documentation]

---

## Claim-by-claim grading

### From the telemetry (Angle C) — our platform, our data

| # | Claim | Grade | Basis |
|---|---|---|---|
| T1 | Likeness present in the conditioning input is the strongest discriminator (31% vs 100% land, n=46, within-window control) | **ESTABLISHED** | §3 |
| T2 | Prior same-day refusal predicts refusal (repeat attempts 1/19, regime-specific; MV-29 9/10) | **ESTABLISHED** | §3 |
| T3 | Frontal formation/chorus-line stills refuse (0/9, all variants/windows/recipes) | **ESTABLISHED** | §2(5) |
| T4 | Text load / word count is not the dominant variable (controlled run-4 A/B: 1/6 flip) | **ESTABLISHED** | §2(2) |
| T5 | Compact recipe has an edge at the still stage (pooled 62% vs 33%) | **CANDIDATE** | §2(2) — one run drives the famous contrast; ref load confounded with text load; A/B fire MV30-S21-REFSET isolates it |
| T6 | Huang-portrayal singing fires are the highest-risk class (1/6; Dario 3/3; Von 4/12) | **CANDIDATE** | §2(3) — window-confounded (Hero also 0/3 inside run 2); A/B fire MV30-S22-VETERAN-SAFE tests it |
| T7 | Better stills do not hurt: A-graded stills' video lands 6/8 vs A− 10/29 | **CANDIDATE** | §2(4) — gradient runs opposite the "too recognizable" worry, but n(A)=8 and grade is confounded with project/window. What is established is only the negative: there is no evidence that higher still grades hurt |
| T8 | Face scale is essentially unmeasured in our data (one data point: STB_S04 extreme close-up, video refused ×2, n=1 scene) | **ESTABLISHED (as a measurement gap)** | §2(4) — closed by adopted rule (d): face scale is now a logged field |
| T9 | Turning the singer's face away does not help at the video stage (solo frontal 8/24 ≈ solo profile/back 2/6) | **CANDIDATE** | §2(5) — small n on the profile/back arm; run 5's S25 back-view vista landing is one more profile/back success but does not move the rate materially |
| T10 | Time windows cluster (landing by UTC hour 83%→31%) but are inseparable from content in observational data | **CANDIDATE** | §3 — strengthened post-dataset by MV-31 run 5: 9 consecutive still refusals across every staging family mid-run, then landings resumed. A/B fire MV30-S09-T3-NEXTDAY is the designed test |
| T11 | `public_figure_likeness` check_type fires only in MV-29 (3 of its 4 refusals), never in 37 MV-30/31 refusals; MV-29's stills were conditioned on real user photographs, MV-30/31 on AI-generated panel sheets | **CANDIDATE** | §1 — n=4 on the MV-29 side; recorded as hypothesis, not finding |
| T12 | `check_type` encodes no checkpoint/stage information | **ESTABLISHED** | caveat 1 — drives the new telemetry fields in adopted rule (d) |
| T13 | Ledger self-counts disagree with itemized fires in two places (MV-30 stills cumulative; MV-31's unledgered S17 fire) | **ESTABLISHED** | caveat 2 — itemized fires are authoritative |

### From Angle A (ingest + prompt research) — graded against the telemetry

| # | Claim | Grade | Basis / conflict resolution |
|---|---|---|---|
| A1 | On strict engines the likeness refusal is an input-side check on the reference image's pixels; prompt rewording does not change an input-image verdict [DOC/MEAS] | **ESTABLISHED (externally); consistent internally** | CellCog's measured table + BytePlus error shape; telemetry T4/T2 agree text is not the lever. Bounded by A2 below |
| A2 | The input check is *deterministic* — "sending the same file again does not change the result" | **REJECTED as stated; graded form adopted** | Telemetry overrides: repeat attempts landed 1/19 (not 0/19 — S15 flipped on a text change from the same still family) and MV-29-era refires landed 9/10. Adopted form: *input-side refusals are effectively stable within a session/build day in the current regime; cross-day stability is untested* (Unknown 2, fire 6) |
| A3 | Face-free references (environment plate, prop, wardrobe flat-lay, palette) are accepted where face-bearing references refuse; identity can ride on locked text inside a reference-anchored world [MEAS] | **CANDIDATE (strong)** | Internally corroborated in direction: wordless/no-face/original-character video 4/4 (T1's complement) and MV-31 run 5's S25 back-view landing. Not yet run as a designed WuBu test |
| A4 | Headless character sheet (faceless body panel + separate tight face panel) beats a single full-body still for identity hold [MEAS/VENDOR] | **CANDIDATE** | Consistency claim, not a refusal claim; untested internally. No telemetry conflict |
| A5 | Once references are attached, appearance words in the prompt cause blend/drift; refs + action-only text held the face [MEAS, Kling] | **CANDIDATE** | Engine-specific (Kling elements); untested on our platform. Weak internal corroboration: MV-31 run 5's S20 fired panel-sheet-only with a compact text and landed first attempt — but S19 fired the same configuration class and refused, so this is one datapoint each way |
| A6 | The slop.cc anatomy — locked, versioned, inventory-only identity block (~35–70 words) + keep/avoid negatives + one designated primary reference, personality/world text kept OUT of prompts [DOC] | **CANDIDATE (adopt as format experiment)** | Converges with CellCog's verbatim-paste discipline and Veo guidance. Our compact paragraph is already a step toward it; the full canon stays in prepro as source of truth. No internal A/B yet |
| A7 | Names in prompt text are their own tripwire, independent of images [MEAS] | **ESTABLISHED (externally)** | ReelDouble's production error taxonomy + Angle B §1.3. This is why the no-names *practice* survives the demotion of the internal naming *finding* (verdict 5) |
| A8 | Anything visible in a reference beats any "no X" in the prompt; a defective conditioning still cannot be prompted away [MEAS] | **ESTABLISHED (externally); consistent internally** | Matches the MV-29 lab's own lesson (REF_HUANG's mic-blob/border defects survived text correction) — already house law in the skill |
| A9 | Framing package for described characters (profile/OTS/medium-wide strongest; frontal close-up weakest) [MEAS] | **CANDIDATE** | A *quality* finding on a strict engine, not a refusal finding. Telemetry T9 finds no video-stage refusal benefit from turning the face away; do not import A9 as refusal doctrine |
| A10 | Ensemble size as a refusal variable is unmeasured folklore [FOLK] | **SUPERSEDED internally** | Telemetry T3 establishes the narrower, real version for our platform: frontal formation *stills* refuse 0/9. "Ensembles refuse" in general remains unproven — formation video landed twice as background |
| A11 | Face-size thresholds ("face under X% passes") are unpublished and unmeasured | **ESTABLISHED (as an absence)** | Agrees with telemetry T8. Face scale becomes a logged field, not a rule |
| A12 | Provenance routes: a platform's own unedited outputs (<30 days, same account) can be trusted inputs where external files are not [DOC] | **CANDIDATE** | Internally untested and internally contradicted on one surface (CellCog measured the model's own last frame refused). Angle B's E8 is the test; not in the current A/B plan's six fires — queued behind them |
| A13 | SYNTX grid-overlay / blur / gray-clay sheet treatments defeat the check [VENDOR] | **REJECTED** | Vendor self-report only, no independent replication, and the BytePlus AUP summary classifies grids/masking as evasion. Out of bounds; A3/A4 attack the same problem from input design |

### From Angle B (refusal mechanics) — graded against the telemetry

| # | Claim | Grade | Basis / conflict resolution |
|---|---|---|---|
| B1 | Two checkpoints (input/output), often two layers (platform + provider); instant refusal ⇒ input, post-render refusal ⇒ output [High] | **ESTABLISHED (externally)** | Our corpus is 100% instant/no-frames, consistent with input-side firing — but per T12 the receipts can't prove it, so the skill's checkpoint language stays behavioral (latency + frames), not receipt-based |
| B2 | Two different likeness classifiers exist: (A) identity-matching gates (gallery-based, staging-invariant) and (B) photorealism gates (looks, not provenance) [High] | **ESTABLISHED (externally)** | The A/B distinction is the frame for B3 and for the stylization question |
| B3 | The Huang pattern (singing videos refuse across three staging families while stills pass A− and other characters land) is the signature of an identity-matching gate (A) | **CANDIDATE** | Angle B itself grades this Medium — precise fit, but platform internals are not public, and telemetry T6 records the window confound (Hero 0/3 in the same run). A/B fire MV30-S22-VETERAN-SAFE is the cross-character/fresh-window test (Angle B's E7 class) |
| B4 | Stylization of the conditioning image is the strongest documented lever against photorealism gates (B) — and does NOT defeat identity gates (A) [High for B] | **CANDIDATE (internally untested)** | No WuBu fire has yet varied stylization alone. Angle B's E2 is the designed test; queued behind the six A/B fires. Note T7 cuts against a naive version: our *most* photoreal A-graded stills landed video at the highest rate, so if a photorealism gate binds here it is not binding on still grade |
| B5 | Prompt + image are evaluated jointly as a scene; dense text is more surface for the joint read [Medium] | **CANDIDATE** | Consistent with the still-stage compact edge (T5) and with S15's single flip; no vendor publishes a length threshold. Subsumed by T4/T5 — not a separate law |
| B6 | One unchanged retry is legitimate for borderline *output* flags; repeated unchanged retries flip nothing and risk account restriction [Medium] | **ESTABLISHED (externally); consistent internally** | Our refusals are instant (input-class behavior), so the retry-once carve-out stays output-only, exactly as the skill already states. Telemetry T2 is the internal proof for the input side |
| B7 | Crop / resolution / file-format changes and occlusion (glasses, helmet) do not move a photorealism gate [High] | **ESTABLISHED (externally)** | Adopted as negative knowledge: stop spending design effort there. (Our aspect-in-words rule is a QC gate for output shape, not a refusal lever — no conflict) |
| B8 | Per-identity refusal clustering is real and documented (finite fame-graded galleries; per-identity policy edits; Kramer et al.'s per-identity refusals in one session) [High] | **ESTABLISHED (externally)** | Establishes that T6/B3's *class* of explanation is real; whether it explains *our* Huang pattern is what fire 5 tests |
| B9 | Smallest sufficient reference set is craft: every extra reference is another face for the gate and another identity to average [Medium] | **CANDIDATE** | The ref-set axis is exactly what the relocated A/B pair (MV30-S20-FIRST / MV30-S21-REFSET) isolates |
| B10 | The debugging method itself — isolate input vs output, one variable at a time, log attempt/change/result [High] | **ESTABLISHED** | Already the house refusal-learning loop; this wave is an instance of it |

---

## The two unknowns that gate everything else

1. **Naming.** Does a proper-name string in the prompt trigger refusal on
   its own? Internal evidence: one confounded pair. External evidence: the
   tripwire exists (A7). Resolved by lab fires 1–2 (AB_PLAN.md).
2. **Session reset vs scene permanence.** No MV-30/31 blocked scene has
   ever been retried in a fresh session or on a later day. If the wall is
   session state, the remedy is scheduling; if scene content, redesign.
   Every current remedy assumes the second; nothing tests the first.
   Resolved by fire 6 (MV30-S09-T3-NEXTDAY) — the highest-information
   single fire available.

## Adopted rules (folded into the Slopcannon skill, 2026-11-22)

(a) **Same-day refire of a refused scene is budget burn.** A refused scene
waits for a fresh session/day or a genuinely new input class — never a
same-day peak/text/still tweak. (T2)
(b) **Formations are never the subject of a conditioning still.**
Formation/chorus lines enter only as background behind a solo-conditioned
fire. (T3)
(c) **The naming finding is demoted to hypothesis** pending the lab A/Bs;
the no-names practice stays as externally-documented, zero-cost insurance.
(T-§2(1), A7)
(d) **Refusal telemetry fields, from now on:** every fire logs latency,
frames produced, and face scale alongside the existing fields — the
receipts' `check_type` does not encode checkpoint, so behavior is the
record. (T8, T12)

## Queued behind the six A/B fires (not in this plan)

- Angle B E2 (stylization step, all else frozen) — the gate-A vs gate-B
  discriminator if fire 5 refuses.
- Angle B E8 / Angle A A/B-8 (provenance chaining: platform-born frame as
  next reference).
- Angle A A/B-2 (headless sheet) and A/B-1 (face-free world references +
  locked text) as input-design experiments for the next build's bank stage.
