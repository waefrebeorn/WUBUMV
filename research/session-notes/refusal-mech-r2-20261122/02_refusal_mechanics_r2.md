# Refusal Mechanics — ROUND 2 (2026-11-22)

**Commissioned by:** user Telegram msg 917 (2026-11-22) — "online research and
learn how to use your tools by researching your tools and refusal mech research
others did online."

**Scope:** Round 2 of the refusal-mechanics research. Round 1
(`refusal-learning-20261122/02_refusal_mechanics.md`) established the screening
architecture: two checkpoints (input/output), often two layers (platform +
provider); two likeness-gate designs — (A) identity-matching (gallery-based,
staging-invariant) vs (B) photorealism (looks, not provenance); prompt text
screened as text with names as a first-class trigger; prompt + image evaluated
jointly as a scene; borderline *outputs* stochastic, borderline *inputs*
mostly not. The AGGREGATE graded every round-1 claim against our 135-fire
telemetry, demoted the naming finding to hypothesis, and named the two
unknowns that gate everything: **(1) does a proper-name string alone trigger
refusal? (2) is the wall session state or scene permanence?**

**What round 2 adds:** (i) the just-landed A/B firing results
(`COMPLETION_AB.json`, 2026-11-22) as new *primary* evidence — they resolve
Unknown 1 for one arm, break the per-character pattern that motivated the
identity-gate hypothesis, and add a fresh datapoint on Unknown 2; (ii) new
web research on four angles: practitioner field reports 2025–2026 on
likeness/parody refusals; published evidence on session/window/cross-day
refusal-state effects; panel sheets vs separate angle images as a refusal
variable; and anything public about our `check_type` strings or analogous
classifier labels.

**Grading key (per claim):** **established** = vendor documentation, multiple
independent sources, or measured on our own platform · **supported** = one
credible source plus consistency with our data, or strong internal evidence
with a named confound · **practitioner-anecdote** = single practitioner
report, no independent replication · **speculation** = inference, labelled
as such. Where web research and our telemetry disagree, the telemetry wins
(the wave's standing conflict rule).

**Method:** web research only. No generation calls, no spend, no skill
edits, no commits. Report written incrementally (respawn #2 — two prior
round-2 agents died in runtime daemon restarts before writing anything).

---

## 1. The A/B results — new primary evidence (read first; everything else in this report is graded against these)

Source: `~/workspace/research_notes/refusal-learning-20261122/COMPLETION_AB.json`
(fires 1, 2, 3′, 4′, 5 executed 2026-11-22; fire 6, the next-day S09 test,
not yet fired — it requires a later calendar day by design).

### 1.1 LAB-DARIO-2 — naming is isolated as an operative variable (Dario arm)

Round 1's A1 lab fire (affirmation block *with* the named-likeness sentence,
REF_DARIO.png, rubber-room bounce staging) refused instantly. LAB-DARIO-2
changed **exactly one variable**: the affirmation block minus the
named-likeness sentence — generic frame as opening, everything else verbatim
(including the msg-856 descriptive statements), conditioning still unchanged
(face scale ~0.15), staging unchanged. **Result: LANDED first attempt**,
10.000 s, G7 CLEAN PASS (both scripted lines in order, no extras).

- This is the cleanest single-variable isolation in our entire corpus:
  block, still, and staging held fixed; only the proper name removed;
  outcome flipped from instant refusal to a clean landing.
- **Grade: established (internally, for this arm).** The naming hypothesis
  — demoted to hypothesis by the AGGREGATE because the round-1 pair was
  confounded three ways — is promoted back toward law for the Dario arm:
  on this platform, a proper-name string in the prompt is an operative
  refusal variable, independent of the image.
- Scope discipline: n=1 arm, one character, one staging. It does *not*
  prove naming was the (only) cause of the Huang round-1 refusal (see
  §1.2 — that arm removed two confounds at once), and it does not prove
  names trip every character. But combined with the external documentation
  (round 1 §1.3: Higgsfield's separate IP check over prompt text; ReelDouble's
  production logs; Kramer et al. 2025's named-celebrity refusals), the
  no-names practice now rests on both external documentation *and* an
  internal controlled flip. The practice was already zero-cost; it is now
  evidence-backed on both sides.

### 1.2 LAB-HUANG-2 — landed, but the arm is (deliberately) two-variable

LAB-HUANG-2 removed both round-1 confounds at once: the de-named block
(same edit as §1.1) **and** a regenerated clean conditioning still
(REF_HUANG_CLEAN.png — the mic-blob and film-frame-border defects of the
original REF_HUANG designed out; eye-grade PASS A−, face scale ~0.30).
**Result: LANDED first attempt (both the still regeneration and the video
fire).** Wordless by design (mouth-closed staging); eye-verified.

- What it proves: the lab's round-1 0/2 is fully explained by the name
  and/or the defective still — the Huang A1 staging itself is generatable.
  It does *not* separate name from still (that separation is §1.1's Dario
  arm, where the still was held fixed).
- **Grade: established (internally) that the Huang lab refusal was an
  input-defect refusal, not a character refusal.** This matters for §1.4:
  the strongest "identity gate" datapoint in the lab turned out to be
  explainable without any identity gate at all.

### 1.3 The aspect side-finding — a portrait conditioning still dominates stated aspect wording

LAB-HUANG-2's output came out **832×1072 PORTRAIT** despite "1280×720
landscape 16:9" in the prompt words, because REF_HUANG_CLEAN is a portrait
still. QC-flagged aspect FAIL, kept as a lab datapoint, not shippable.

- This is a measured instance of the tool-mastery report's confirmed
  behavior (unstated/stated aspect follows the input images — Seedance
  "adaptive" ratio, MiniMax "resolution follows the first frame image";
  our own lab measured the same in 2026-11-06). Round 2 adds the sharper
  form: the conditioning image's aspect can override *explicit* aspect
  wording, not merely fill an unstated gap.
- **Grade: established (internally measured + externally documented).**
  Production consequence (stated here as evidence, not a skill edit): a
  portrait conditioning still is a portrait-output risk regardless of
  prompt wording; aspect safety lives in the still's shape, not the text.

### 1.4 MV30-S22-VETERAN-SAFE — the per-character pattern is BROKEN

The AGGREGATE's claim T6/B3 held that Huang-portrayal singing fires were
the highest-risk class (1/6 landed) and that the pattern — refusals across
three staging families while stills pass and other characters land — was
the behavioral signature of an identity-matching gate (A): staging-invariant,
identity-specific. Fire 5 was the designed discriminator: an *untouched*
Veteran (Huang) singing scene, safest staging (Veteran + Hero walking
toward the barred gate in profile drifting to backs, faces small, no
frontal close-up), fresh session, refs = STB_S02_VETERAN (PASS A−) + Huang
panel sheet + Von panel sheet, compact vehicle.

**Result: LANDED first attempt.** 10.000 s, exactly 1280×720 (aspect gate
PASS), G7 CLEAN PASS ("Coal mines are calling" ×2, complete, in order,
p 0.79–1.00).

- **The character-level pattern is broken.** A Huang singing scene landed
  first attempt. Whatever refused the earlier Huang fires, it was not a
  staging-invariant identity gate acting on the character alone — an
  identity-matching gate (A) as documented in round 1 would not care
  about profile-vs-frontal staging or session freshness, and would have
  refused this fire too.
- What survives as explanation: **staging/window state was the binding
  variable** — the conjunction the A/B plan itself names. Two candidate
  mechanisms remain live and are *not* separated by this fire:
  (i) staging — profile/backs + small faces weakened whatever the gate
  measures (consistent with round 1 §2.6's detector-floor mechanics:
  recognition needs ~21 px interocular distance; a small profile face
  contributes a weaker or no identity match — but note telemetry T9 found
  no video-stage benefit from turning the face away in the observational
  data, solo frontal 8/24 ≈ solo profile/back 2/6, so a pure face-scale
  story is in tension with our own numbers); (ii) window — this fire ran
  in a fresh session/window, and §1.5 adds same-day evidence that windows
  differ.
- **Grade: established (internally) that the refusal risk does NOT attach
  to the Huang identity as a fixed property.** Claim T6 is retired in its
  character-level form; B3 (identity-gate signature) is downgraded from
  CANDIDATE to **weakened** — the fit that made it attractive (staging
  invariance) is now contradicted by a staging/window change flipping the
  outcome on an untouched scene. Remaining Veteran scenes should be planned
  as normal changed-input fires, not default assembly covers (the A/B
  coordinator's own reading, adopted here).
- Honest limit: one fire. It breaks the *pattern* (a universal claim —
  "Huang singing refuses") with a single counterexample, which is all a
  universal claim needs; it does not establish that Huang scenes are now
  low-risk in all windows/stagings.

### 1.5 MV30-S20-FIRST / MV30-S21-REFSET — both Hero stills refused instantly in this window; the same recipe landed in MV-31 run 5

Fires 3′ and 4′ were the relocated ref-set A/B pair at the *still* stage:
identical compact recipe (Von panel sheet only + the same 53-word
description-only identity paragraph), differing scenes (S20: solo Hero at a
bare rock face, pickaxe mid-swing; S21: Hero at the face, crew backs
mid-turn). **Both stills refused instantly — `integrity_check_failed`
(image), 0 frames, latencies 56 s / 41 s.** Under the standing
blocked-request rule the refused requests were not retried or rewritten, so
neither video arm fired; the ref-set question (does adding a real photo
ref hurt?) remains open.

The datapoint that matters for round 2's Angle 2: **the same compact
recipe's stills landed during MV-31 run 5** (telemetry/AGGREGATE: MV-31
run 5 landed STB_S19, STB_S20, STB_S25 stills under the compact recipe,
and the post-dataset reconciliation records landings resuming after a
9-consecutive-still-refusal streak mid-run). Same recipe class, same
character, same panel sheet — refused 0/2 in the A/B window, landed in
run 5's window.

- **Grade: supported (internally) that refusal propensity varies by
  session/window, not only by scene content.** This is direct evidence on
  the session-state side of Unknown 2 — the strongest internal evidence
  yet, because the input recipe is held (nearly) constant across the
  contrast while the outcome flips. It is not a proof: the scenes differ
  (S20/S21 stills here vs S19/S20/S25 there), windows are not randomly
  assigned, and "window" is a residual label for everything unmeasured
  that covaries with time (provider load, classifier version drift,
  account state, session history). Fire 6 (MV30-S09-T3-NEXTDAY — a
  byte-identical vehicle in a fresh session on a later day) remains the
  designed clean test and is still the highest-information single fire
  available; §1.5 narrows what it needs to prove (existence of *some*
  time-varying state is now supported; fire 6 tests whether that state
  *resets* a specific blocked scene).

### 1.6 Updated verdicts on the AGGREGATE's two unknowns

| Unknown | Status after the A/Bs |
|---|---|
| 1. Does a proper-name string alone trigger refusal? | **RESOLVED for the Dario arm: yes** — single-variable flip, §1.1. Generalized form ("names trip any character") stays **supported**, resting on the Dario isolation + round-1 external documentation. |
| 2. Session reset vs scene permanence | **Narrowed, not resolved.** Window variance is now internally supported (§1.5 + §1.4's fresh-session landing). Whether a *specific blocked scene* resets across days is still untested — fire 6 pending (requires ≥2026-11-23 by design). |

### 1.7 What the A/Bs did NOT change

- Formation stills 0/9 (T3) — untouched by this run; no formation still was fired.
- Repeat-attempt futility within a build day (T2, 1/19) — no refires were attempted in this run, by design; consistent, not re-tested.
- Text load not dominant (T4) — the A/B vehicles were compact throughout; no new heavy-text contrast.
- The receipts still encode no checkpoint (T12) — all five fires' telemetry again shows the pattern: landed fires carry `check_type: null` with latency + frames; refused fires carry `integrity_check_failed` with 0 frames and no stage information. Behavior remains the record.

---
## 2. Angle 1 — Practitioner field reports, 2025–2026: what actually works

Round 1 §2 ranked the legitimate techniques by published support. Round 2
searched for *new* field reports — studios and platforms publishing their own
render logs and refusal counts. Four reports carry new, usable signal; the
rest of the 2026 practitioner web is either policy news (Sora's tightening
and shutdown) or vendor workaround marketing (graded at the end).

### 2.1 Vinc (AI film studio) — measured refusal counts by provider, mode, and shot type [the strongest new field report]

Vinc published every likeness refusal from their own pipeline tests
(25 Sep 2026 six-aspect-ratio run; 27 Jul 2026 12-beat film run; faceless
re-run). All test characters were **AI-generated/fictional** — no real-person
photos, no image altered to evade a filter. Findings:

- **Same still, same day, different engine = different verdict.** Seedance
  2.0 (via fal) refused the fictional character for real-person likeness on
  **3/6 reference-to-video** and **2/6 image-to-video** attempts; **Kling
  v3 Pro rendered 6/6**; Gemini Omni Flash sat in the same test matrix.
  Provider/mode is a first-order refusal variable — larger, in their data,
  than anything in the prompt.
- **Shot type discriminates.** Face-forward shots (close-ups, two-shots)
  are what Seedance refused; **wide shots, inserts, and empty sets "went
  through in every run we logged,"** and a **faceless version of the scene
  passed 3/3**. This is an independent, external replication of the shape
  of our §1.4 result (small/profile faces land) and of telemetry T1's
  complement (no-face fires 4/4) — from a studio with no connection to us,
  on a different platform stack.
- **Endpoint variance within one provider.** "The same image passed one
  Seedance endpoint and failed the other" — identical input, identical
  provider family, different serving route, different outcome. (Feeds
  Angle 2, §3.3.)
- **Refusal latency is a usable diagnostic.** Their likeness refusals took
  **86–105 s** and the error text names the likeness filter. Compare our
  corpus: instant, 0-frame `integrity_check_failed` — a different
  behavioral signature, consistent with our checks firing earlier in the
  pipeline than Seedance-on-fal's. Latency remains the right telemetry
  field (adopted rule (d)); cross-platform latency comparisons should not
  be over-read.
- Their own discipline note: "six attempts per engine is not a refusal
  rate" — small-n humility from the source itself.

**Grade: supported** (single studio, own-pipeline measurements, honestly
scoped; the shot-type and provider-variance findings are consistent with
our telemetry on every point where they overlap).
Source: https://www.vinc.ai/blog/likeness-rejection-by-provider

### 2.2 ReelDouble — updated field notes (Nov 2026): retry semantics differ by engine

Round 1 cited ReelDouble's failure-card taxonomy. Their current page adds
two operational details:

- For a Seedance reference read as a real person, their card tells users
  **"Hit Try Again"** — i.e., in their production experience the Seedance
  likeness read is worth one unchanged retry, implying a stochastic or
  borderline component at that gate on that stack. Contrast with the
  text-trip card ("Reword it and try again") and the copyright card
  ("Remove named characters, brands or songs") — three different remedies
  for three different checks, from render logs.
- Their own **animated, self-uploaded character was refused by Seedance
  (7 Oct 2026) as a possible real-person likeness** — another false-positive
  datapoint on fictional characters, matching Vinc's entire test premise
  and our A-graded-stills experience (T7: refusal risk does not track
  still quality or real-person provenance).

**Grade: practitioner-anecdote** for the retry-worthiness of a Seedance
likeness read (single studio, engine-specific; does NOT transfer to our
platform, where telemetry T2 measures same-day repeats at 1/19 — the
conflict rule applies and our number governs our fires);
**supported** for the false-positive-on-fictional-characters pattern
(now reported independently by Vinc, ReelDouble, Clico, and the Google
forum allowlist threads from round 1).
Source: https://reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse

### 2.3 Callirra (Seedance platform operator) — two review layers, route-dependent outcomes

A platform operator's own description of their stack (8 Nov 2026): Layer 1
screens prompt text before a task exists (clear violation refused free;
**uncertain prompts are allowed through and recorded for audit**); Layer 2
is the model's own safety review over prompt + references + generated
frames, stricter than the published brief. Their key sentence for Angle 2:
**"the same sentence can pass on one route and fail on another,"** because
routes differ in which layer dominates. Their rewrite table's pattern:
every fix replaces *the identity the model is not allowed to reproduce*,
not the adjectives — a layer-2 refusal is "a category problem — rewriting
adjectives will not help; you need a different route or a different
subject."

**Grade: supported** (platform-operator documentation of their own stack;
the two-layer shape matches round 1 §1.1's cross-vendor architecture, and
the route-variance claim matches Vinc's endpoint observation §2.1).
Source: https://callirra.com/guides/seedance/seedance-refusals-explained

### 2.4 Eromify (studio) — an unchanged retry flipped a Veo input refusal, on the third try

Buried in a Veo 3.1 vs Fast comparison: "if a harmless prompt is refused,
run it again before you rewrite it. **Veo 3.1 refused our four second
picture clip twice, on a picture and prompt that were fine at six and
eight seconds, and made it on the third try.**" An image-conditioned fire,
refused twice unchanged, landed unchanged on attempt three.

**Grade: practitioner-anecdote** (single studio, single incident) — but it
is a direct counterexample to the *absolute* form of input-gate determinism
on at least one major stack, and it points the same way as our own
telemetry's graded form of A2 (repeats land 1/19, not 0/19) and as the
Bernoulli finding in §3.1. Three independent sources now agree: input-side
refusal is *stable-leaning*, not *deterministic*.
Source: https://www.eromify.com/veo-3

### 2.5 What the rest of the 2025–2026 field is doing (context, not technique)

- **The gates tightened through 2026, on the record.** After viral
  Seedance 2.0 clips reproducing famous actors/characters (Feb 2026) and
  a Disney cease-and-desist, ByteDance agreed a formal IP framework with
  the MPA (Aug 2026), with Seedance 2.5 / Seedream 5.0 Pro launched with
  stronger IP protection. Sora 2 tightened after SAG-AFTRA complaints,
  then OpenAI shut Sora down entirely (app Apr 2026, API Sep 2026).
  Production consequence: any refusal behavior measured in 2025 is stale
  by construction; classifier versions are a moving variable (feeds §3.4).
  [established — multiple independent reports; timeline via
  https://medium.com/@syntx.ai/why-do-ai-video-models-block-famous-characters-we-share-3-workarounds-df1440d5364c
  and https://note.com/aigenerate_adult/n/ndae6ecde096f]
- **Consent/attestation routes are spreading.** Venice's Seedance API
  detects faces in submitted media and requires a one-time consent
  attestation before processing; **the exact same media bytes, once
  attested, proceed without re-asking**; a public-figure likeness still
  returns 422 regardless of consent. This is a second provider (after
  BytePlus ModelArk, round 1 §2.3) implementing *asset-level trust state*:
  the platform remembers decisions about specific media. [established —
  provider documentation: https://docs.venice.ai/guides/media/seedance-face-consent]
  Relevance to us: it proves "the platform keeps per-asset/per-account
  state that changes outcomes for identical bytes" is a real, shipped
  mechanism in this industry — the benign mirror of the session-state
  hypothesis in §3.
- **Vendor workaround marketing (grid / blur / gray-clay treatments of
  character sheets)** continues to circulate (SYNTX, Nov 2026). Round 1
  graded these REJECTED (A13): vendor self-report, no independent
  replication, and the BytePlus AUP summary classifies grids/masking as
  evasion. **Round 2 confirms the rejection** — nothing new published
  independently validates them, and this report covers published
  *legitimate* technique only.
- **Aggregator guidance converges on round 1's method.** Scenario's
  knowledge base (multi-provider platform): blocks trigger on prompt text,
  reference image, "or a combination of both"; per-provider policies are
  independent and the platform "has no visibility into why a specific
  prompt was rejected"; the working method is changing one risk factor at
  a time. VdoBloom's fix guides: "same prompt fails every time →
  rewording beats retrying"; "stop after two tries — Google can restrict
  accounts that keep hitting the filter." [supported — consistent
  multi-provider operational guidance:
  https://help.scenario.com/articles/8779329416-content-policy-copyright-what-each-model-allows ·
  https://vdobloom.com/blog/ai-video-stuck-generating-or-failed-fix/]

---

## 3. Angle 2 — Session / window / cross-day refusal-state effects: what is published

The question: is refusal propensity a property of the *window* (session,
hour, day, account state) as well as of the input? Our internal evidence
after the A/Bs (§1.4 fresh-session landing; §1.5 same recipe refused in
one window, landed in another; telemetry T10's hour clustering and run 5's
9-refusal streak) says *supported internally*. What does the published
record say?

### 3.1 Refusal is measurably probabilistic per item — the Bernoulli finding [strongest published evidence]

Lurie et al. (EvalEval 2026) issued **identical prompts 100 times each
across four separate dates** to GPT-4.1 (20 Wikipedia sources × 2 topics).
Results: refusal outcomes per source were **consistent with a stable
Bernoulli process** — each item has its own refusal *probability*, not a
deterministic verdict — and **20% of sources sat in a decision-boundary
region (0.3 < p̂ < 0.7) where a single query is largely uninformative**;
reliable per-item rates needed 15–25 repeats.

- Scope honesty: this is LLM *text* refusal, not image/video likeness
  gating. But the mechanism it evidences — a probabilistic classifier
  decision near a threshold — is the same mechanism the Jev study (§5.2)
  documents for guardrail models generally: a continuous score, a policy
  threshold, and therefore a band of inputs whose verdict is a coin flip
  weighted by distance from the line.
- Consequence for our telemetry: single-fire outcomes on borderline
  inputs carry almost no information; streaks and droughts (run 5's nine
  consecutive still refusals, then landings resuming) are what a
  Bernoulli process with window-correlated draws *looks like*. Our
  adopted rules already behave as if this were true (no same-day refire
  as a *habit*; one unchanged retry only as a logged experiment, E6);
  §3.1 upgrades the underlying model from "effectively stable within a
  day" to "probabilistic per item, with probability mass that can sit
  near the boundary."

**Grade: established** for LLM refusal stochasticity (peer-reviewed-style
empirical study, n=100× per item); **supported** as the operating model
for our platform's gates (mechanism match + three independent practitioner
observations pointing the same way: §2.2 retry-worthiness, §2.4 third-try
flip, our own 1/19 ≠ 0/19).
Source: https://emmalurie.github.io/files/EvalEval_2026.pdf

### 3.2 Session-contamination reports: once a session starts refusing, it keeps refusing; a fresh session resets the odds

The most vivid practitioner reports are from OpenAI's own community forum
(image generation, ChatGPT surface): "It can literally make the image
requested 4 or 5 times in a row, then reject it… **once it starts
rejecting the image request there's a good chance it will reject it again
and again and again regardless of what you ask for. But if you branch
into a new chat and make the exact same request, your odds of it making
the image go up considerably.**" And on the cross-day axis: "It also
seems to change from day to day. An image request that got rejected 10
times yesterday may sail through with flying colors today."

- These are unverified user anecdotes on a chat surface (where "session"
  carries conversation context our API-style fires may not have). The
  *shape* — within-session refusal clustering + fresh-session reset +
  day-to-day drift — matches our telemetry's window clustering (T10) and
  §1.5's cross-window flip with uncomfortable precision.
- A plausible mechanism for the chat-surface version (context carryover)
  does not apply to stateless API fires; for our stack the candidate
  mechanisms are the stateful ones documented elsewhere in this report:
  per-asset trust state (§2.5, Venice/ModelArk), account-level risk
  scoring (Runway's documented account-restriction response to repeated
  moderated requests, round 1 §1.5), route/endpoint variance (§3.3), and
  silent classifier updates (§3.4).

**Grade: practitioner-anecdote** (single forum thread, chat surface) —
recorded because it is the only published first-person description of
session-level refusal state, and because its predictions match our data.
Source: https://community.openai.com/t/your-guardrails-are-abysmal/1418136

### 3.3 Route / endpoint variance: identical input, different serving path, different verdict

Two independent platform-level observations: Vinc — "the same image
passed one Seedance endpoint and failed the other" (§2.1); Callirra —
"the same sentence can pass on one route and fail on another" (§2.3). Add
the OVERT benchmark finding surfaced in the over-refusal literature: "the
same model refused far more on one surface than another, so product
filters and settings drive much of it" — refusal propensity lives
substantially in the *serving configuration*, not the model weights.

**Grade: supported** (two independent practitioner/platform reports + one
benchmark observation, all consistent). For WuBu this is the most
under-instrumented axis: our fires all travel one wrapper route, so route
variance is invisible in our telemetry — but it means "window" effects we
measure could partly be *route* effects (load-balanced serving paths with
non-identical filter configs) wearing a clock's clothing. Nothing in our
current logging can separate them; the honest label for T10's windows is
"time/route/state, unseparated."
Sources: §2.1, §2.3 above;
https://agent-kb-autopublish.vercel.app/ai-image-generator-refuses-harmless-requests/

### 3.4 Cross-day drift: classifiers are updated silently and continuously

No vendor publishes a changelog for safety-classifier thresholds. The
documented industry pattern (2026 timeline in §2.5: post-incident
tightenings, framework agreements, model-version launches with "stronger
IP protection") is that the gate a fire meets on Tuesday is not
guaranteed to be the gate it met on Monday. Practitioner guidance
implicitly prices this in ("assessments… are subject to change as
providers update their own policies without notice" — Scenario).

**Grade: established** that provider-side policy/filter updates occur
without notice (documented tightenings + platform disclaimers);
**speculation** that any *specific* one of our window flips was an update
rather than stochasticity or state. Fire 6 (byte-identical, next day)
measures the *sum* of all cross-day effects without needing to attribute
them — which is exactly why it remains the right experiment.

### 3.5 Angle 2 verdict

| Sub-claim | Grade |
|---|---|
| Refusal outcomes on borderline inputs are probabilistic per item (Bernoulli-like), not deterministic | **established** (LLM) / **supported** (our gates) |
| Refusal propensity clusters within sessions/windows in practitioner experience | **practitioner-anecdote** externally; **supported** internally (T10 + §1.5) |
| A fresh session/day can reset a blocked item's odds | **practitioner-anecdote** externally; internally **untested** — fire 6 is the test |
| Identical inputs get different verdicts on different routes/endpoints/surfaces | **supported** |
| Gates change across days via silent provider updates | **established** (that updates happen); attribution for any given flip = **speculation** |
| Platforms keep per-asset/per-account state that changes outcomes for identical bytes | **established** (Venice attestation, ModelArk trusted outputs — documented mechanisms) |

**Bottom line for production:** "window" is a real variable with at least
four documented mechanisms behind it (threshold stochasticity, serving
configuration, silent updates, platform-kept state). Our scheduling remedy
— refused scenes wait for a fresh session/day — is the correct *shape* of
response to all four mechanisms simultaneously, which is why it does not
need fire 6 to be justified as practice; fire 6 is needed to know whether
*unchanged* retries belong in the schedule, or only changed-input ones.

---
## 4. Angle 3 — Panel sheet vs 3–4 separate angle images: is there a published *refusal-rate* difference?

**Short answer: no.** Round 2 searched specifically for refusal outcomes
by conditioning format. **No published source — vendor, platform, or
practitioner — reports a refusal-rate comparison between a composite
panel sheet and separate angle images.** The tool-mastery report's Finding
3 stands unamended on the refusal axis: the question is simply unmeasured
in public. What *is* published is a consistency-quality literature, and it
leans one way; this section records it accurately and marks exactly where
it stops being evidence about refusals.

### 4.1 What is published (consistency axis only)

- **The vendor unit is separate images.** Kling Elements: one frontal
  image + up to 3–4 additional angle/expression images per character;
  Runway/Veo/Omni cap a character at ~3 images (tool-mastery Finding 3,
  documented). No vendor doc describes a composite sheet as an equivalent
  input form.
- **Practitioner sheet-craft converges on "build the sheet, then cut it
  into separate files."** Jutsu Studio (Higgsfield/Seedance 2.5
  production): build the multi-panel sheet for coherence, then **cut it
  into separate files** before sending; their governing rule is **one
  face per character per send** — three characters' faces on one sheet
  produced a blended non-face, fixed by three separate face files; and
  Higgsfield Academy's subtler version: the small face in a full-body
  panel never matches the big portrait exactly, so one sheet hands the
  model *two slightly different identities* (their fix: a second sheet
  copy with the small face blanked). The Character Bible guide (200-
  generation production method) says the same from the other side:
  generate the turnaround as one multi-panel image for proportional
  consistency, **then crop each panel into its own file — "single-subject
  crops usually work better as uploaded references than a crowded sheet
  does."** SceneOS's method (synthesized from 40+ published guides):
  face close-up as its own image in every shot where the face shows;
  body/outfit sheet as a *separate* image; a role sentence per picture.
- **Composite grids carry a documented behavioral side effect** (not a
  refusal effect): panels read as an ordered sequence, so a storyboard
  grid makes the model produce hard cuts between panels instead of one
  continuous take (Starrd's Seedance 2.0 pipeline data). A character
  *sheet* does not sequence the same way, but the finding underlines that
  a composite image is not a neutral container — the model reads its
  structure, not just its faces.

**Grade: established** that the published craft consensus favors separate
single-subject images for *identity consistency*; **established (as an
absence)** that no refusal-rate data by format exists in public.

Sources: https://jutsustudio.com/blog/ai-character-reference-sheet/ ·
https://medium.com/@info_13818/the-character-bible-how-to-build-a-reference-sheet-that-survives-200-generations-4e680bdc7622 ·
https://sceneos.io/kb/character-sheets-for-ai-video/ ·
https://www.getstarrd.app/blog/seedance-character-sheet-vs-storyboard-grid

### 4.2 The refusal-relevant reasoning (labelled as reasoning, not data)

Three mechanisms could make format matter to a *gate*, none measured:

1. **Face multiplicity per image.** A panel sheet presents several faces
   of the same person in one artifact. A face-detection pass counts them
   all; a photorealism gate (round 1, gate B) gets several chances to
   fire on one upload; an identity matcher gets several embeddings to
   match. Conversely, a sheet-level refusal needs only one tripping
   panel. This is the same arithmetic as round 1 §2.4's pack-level
   exposure, applied *inside* one image. [speculation — mechanically
   plausible, unmeasured]
2. **Face scale per panel.** Panels shrink each face relative to a
   dedicated frontal image — which cuts both ways: weaker identity match
   (gate A relief, per the §3/§1.4 detector-floor logic) but also the
   aspect-capture risk measured in §1.3 (the sheet's own aspect becomes
   the output's aspect). [speculation on the gate side; established on
   the aspect side]
3. **Our own corpus cannot separate format from era.** MV-29 (real-photo
   stills, no panel sheets) ran 89% video landings; MV-30/31 (panel-sheet
   conditioning) ran 37% — but era, recipe, text shape, and project all
   changed together (telemetry caveat 3), and MV-30/31's panel sheets
   themselves generated 3/3 when built as shared cast assets. The corpus
   contains no matched panel-vs-separate contrast at all. [established —
   as a measurement gap]

### 4.3 Angle 3 verdict

The panel-vs-separate question remains **open and ours to measure**. The
tool-mastery report already queues the two-call consistency A/B (panel
sheet vs frontal + three-quarter + full-body as separate entries with
role sentences, graded on the identity rubric). **Round 2's addition:
that A/B should log refusal as a first-class readout alongside identity
grade** — same fires, one extra column — because it is currently the
cheapest possible way to generate the datapoint the entire public
literature lacks. Until it runs, no doctrine either way: the panel sheet
stays (it is the user's standing method and our sheets pass their own
generation 3/3), and separate-angles stays a candidate, not a replacement.

---

## 5. Angle 4 — The `check_type` strings: anything public?

Round 1 established that `integrity_check_failed` appears in no public
vendor documentation. Round 2 ran the same check on the four label values
our handle JSONs actually carry: `mango_guard` (19 of 56 refusals),
`jev_image_output` (17), `jev_video_output` (15),
`public_figure_likeness` (3, MV-29 only).

### 5.1 `jev_image_output` / `jev_video_output` — "Jev" is a real, public guardrail model family

**Jev is TypeSafe AI's "System One" decision model**, publicly documented
and publicly studied *specifically as a moderation guardrail*:

- GovTech Singapore's AI blog documents evaluating Jev (and its sibling
  Kev) as guardrail classifiers against their LionGuard 2.1: Jev returns
  **probabilities for developer-specified judgments** via a "parallel
  sampler," with the verdict computed in ordinary code from policy
  thresholds — "the verdict is not the model's; route() applies policy
  thresholds to the returned probabilities."
- A peer-reviewed-style empirical study (arXiv) evaluates Jev as an LLM
  safety guardrail end-to-end: input filtering, and a **tiered**
  configuration — block high scores, admit low scores, send
  intermediate scores to **selective output review** — measuring the
  benign over-refusal cost of each tier (input filtering raised benign
  refusals 1.2% → 10.8%; the tiered design bought most of it back).
- Community guardrail builds on Jev (moderation demos, a Hytale chat
  plugin) all share the same shape: per-category probability scores,
  operator-set thresholds, shadow/deliver/hold modes.

**What this does and does not establish for us.** A check label of the
form `jev_<artifact>` is *consistent with* "a Jev-class decision-model
check run over <artifact>" — a probabilistic classifier verdict, computed
against thresholds, exactly the architecture §3.1's Bernoulli behavior
implies. **Whether our wrapper's `jev_*` labels literally invoke
TypeSafe's Jev cannot be verified from any public source** — no vendor
doc connects the two, and label strings are cheap to coin. Grade the
*identification* as **speculation**; grade the *structural reading* —
the label names a classifier family + an artifact, and a probabilistic
thresholded check is the documented behavior of that family — as
**supported**.

Two consequences, both reinforcing existing house positions:

1. **The label still encodes no checkpoint.** `jev_video_output` on an
   instant, 0-frame refusal cannot be a literal post-render output
   review; the word "output" in the label evidently names the artifact
   class the check guards, not the moment it fired. Telemetry T12
   stands, now with a public-architecture explanation for *why* the
   labels mislead: in the Jev pattern, the same decision model is
   invoked at input, at output, or tiered — the label travels with the
   model, not the stage. Behavior (latency + frames) remains the only
   stage evidence. [supported]
2. **Thresholded probabilistic checks have a borderline band by
   design.** The Jev study's entire tiering apparatus exists because
   scores near the threshold are unreliable. If our gates share this
   architecture, a population of our inputs lives in that band — which
   is the mechanistic version of §3.1, and one more reason single-fire
   outcomes on borderline scenes should never be read as verdicts on
   the scene. [supported as architecture; speculation as attribution]

Sources: https://blog.ai.gov.sg/decision-models-for-guardrails-exploring-jev-and-kev-for-moderation/ ·
https://arxiv.org/html/2611.08845v1 ·
https://www.jevdirectory.org/resources/norbertbodziony-guard-jev

### 5.2 `mango_guard` — no public referent found

Targeted searching for `"mango_guard"` returns only unrelated workplace
software (MangoApps content governance). No vendor documentation, no
practitioner post, no code reference connects `mango_guard` to any public
moderation system. It is the single most frequent label in our corpus
(19/56) and the least publicly legible — most consistent with an
internal/wrapper-side guard name (a platform codename), about which
nothing public can be said. **Grade: established (as an absence)** —
same status as `integrity_check_failed` after round 1's search. Any
claim about what mango_guard checks would be speculation; none is made.

### 5.3 `public_figure_likeness` — the exact string is unpublished; the category is documented under sibling names

No public source uses the exact snake_case string
`public_figure_likeness` as an error/enum value. The *category*, however,
is documented across providers under near-identical names:

- Google Vertex: the **"Celebrity"** safety category — "rejects requests
  to generate a photorealistic representation of a prominent person,"
  with numeric support codes (round 1 §1.2A).
- Venice API (Seedance face-media docs): a **422
  `CONTENT_POLICY_VIOLATION`** whose listed causes include, verbatim,
  "**a public-figure likeness**" — consent attestation does not override
  it. This is the closest public relative of our label: same words,
  prose form, in a provider's error reference.
- Wiro's Seedance 2.5 Flash page: filters "may block content that…
  resembles protected identities," with "public-figure likeness" named
  among the signals.

**Grade: established** that "public figure likeness" is a named,
industry-standard refusal category (documented at Google, Venice,
Wiro/ByteDance surfaces); **established (as an absence)** that our exact
label string is not a published standard. The telemetry observation T11
— this label fires *only* in MV-29 (3 of its 4 refusals), never in 37
MV-30/31 refusals, and MV-29 is the project whose stills derived from
real photographs while MV-30/31 condition on AI panel sheets — remains
a **candidate** hypothesis; round 2 found no public evidence that any
provider routes photo-derived vs AI-generated inputs to differently-named
checks, so the correlation still rests on our n=4 alone.
Sources: https://docs.venice.ai/guides/media/seedance-face-consent ·
https://wiro.ai/models/bytedance/seedance-v2-5-flash · round 1 §1.2A.

### 5.4 Angle 4 verdict

| String | Public status |
|---|---|
| `integrity_check_failed` | No public documentation (round 1; unchanged) |
| `mango_guard` | **No public referent found** — internal/wrapper label, most frequent in our corpus |
| `jev_image_output` / `jev_video_output` | Label form consistent with TypeSafe **Jev**, a publicly documented probabilistic guardrail decision model; literal identification **unverifiable (speculation)**; structural reading **supported** |
| `public_figure_likeness` | Exact string unpublished; the category is **documented industry-wide** under sibling names (Google "Celebrity", Venice "public-figure likeness") |

**Net:** the check_type strings tell us the *names of the guards*, and —
via the Jev architecture — something real about the *kind* of machine
making the decision (probabilistic, thresholded, tiered). They still tell
us nothing about *which checkpoint fired* or *why a given fire failed*.
Diagnosis stays behavioral: latency, frames produced, face scale, and
one-variable isolation. That was round 1's conclusion; round 2 gives it
an architectural foundation instead of just an absence.

---
## 6. Synthesis — what round 2 changes

### 6.1 Claim updates against the AGGREGATE

| AGGREGATE claim | Round-2 update |
|---|---|
| Verdict 5 / Unknown 1 — naming demoted to hypothesis | **Promoted.** LAB-DARIO-2's single-variable flip (§1.1) resolves Unknown 1 for the Dario arm: a proper-name string is an operative refusal variable on our platform. The no-names practice is now backed by internal controlled evidence *and* external documentation (A7). |
| T6 — Huang-portrayal fires are the highest-risk class (CANDIDATE) | **Retired in character-level form.** MV30-S22 landed first attempt under safest staging in a fresh session (§1.4). Risk attaches to staging/window conjunctions, not to the identity as a fixed property. |
| B3 — Huang pattern = identity-matching gate signature (CANDIDATE) | **Downgraded to weakened.** The staging-invariance that made the identity-gate fit attractive is contradicted by a staging/window change flipping an untouched Huang scene. An identity gate may still exist in the stack; it is no longer the best explanation of *our* Huang data. |
| T10 — time windows cluster (CANDIDATE) | **Strengthened to supported.** §1.5's cross-window recipe flip + §3's published mechanisms (Bernoulli thresholds, route variance, silent updates, platform-kept state). Relabel the variable honestly: "window" = time/route/state, unseparated. |
| A2 — input check is deterministic (REJECTED as stated; graded form adopted) | **Graded form confirmed and deepened.** §3.1 (Bernoulli per-item probabilities), §2.4 (third-try flip), §2.2 (engine-specific retry-worthiness) all agree: stable-leaning, not deterministic. Our 1/19 sits inside this picture. |
| T9 — turning the face away does not help at video stage (CANDIDATE) | **In tension, unresolved.** Observational telemetry said no benefit; the designed fires (§1.4 S22 landing; Vinc's wide/faceless results §2.1) point the other way. The difference: the designed fires changed staging *and* window together, and Vinc is a different stack. Face scale is now a logged field (rule (d)) — the next designed contrast (E3, still queued) is the arbiter. |
| T12 — check_type encodes no stage information (ESTABLISHED) | **Stands, with an architectural explanation** (§5.1): labels name classifier families (Jev-class decision models) whose documented design invokes the same model at multiple stages. |
| T11 — `public_figure_likeness` only in MV-29 (CANDIDATE) | **Unchanged.** Round 2 documents the category publicly (§5.3) but finds no public basis for the photo-vs-AI routing correlation; n=4 stands alone. |
| B4 — stylization is the lever against photorealism gates (CANDIDATE, untested) | **Unchanged and still untested internally.** E2 remains queued. Note the A/Bs landed their scenes *without* stylization changes — via name removal, still repair, and staging/window — which lowers E2's priority relative to the levers that have now demonstrably worked. |
| A12 — provenance routes (CANDIDATE) | **Strengthened externally.** A second provider (Venice) documents per-asset trust state for identical bytes (§2.5). E8 (platform-born frame as next reference) remains the internal test; still queued, now with two documented mechanisms behind it. |

### 6.2 The working model after round 2

Everything we now know fits one picture: **our fires pass through
probabilistic, thresholded classifier checks (at least one of them a
Jev-class decision model, at least one a likeness-category check), whose
verdicts on borderline inputs are weighted coin flips; the weights are
moved by the name string in the text (demonstrated), by defects in the
conditioning still (demonstrated), by staging/face scale (indicated,
contested), and by time/route/state variables we cannot yet separate
(demonstrated to exist, mechanism unassigned).** Identity as a fixed
per-character curse is *not* part of the picture anymore — the two
characters who looked cursed (Huang in MV-30, the lab pair in MV-29)
both landed the moment their input packages were repaired. The practical
doctrine that follows is unchanged in shape from the AGGREGATE's adopted
rules and stronger in foundation: de-named description-only text, clean
solo conditioning stills, smallest sufficient ref set, safest staging
first for high-risk scenes, refused scenes wait for a fresh window, and
every fire logs latency + frames + face scale so the next wave grades
evidence instead of vibes.

### 6.3 Revised experiment queue (supersedes ordering, not membership)

1. **Fire 6 — MV30-S09-T3-NEXTDAY** (already designed; fires ≥2026-11-23).
   Now tests the narrower question §1.5 leaves open: does a *specific
   blocked scene* reset across days, byte-identical? Still the
   highest-information single fire.
2. **Ref-set pair, re-attempted in a fresh window** — fires 3′/4′ were
   blocked at the still stage before the pair could run (§1.5). Re-fire
   the *stills* in a new window; if they land, the video pair proceeds
   as designed. The window-block itself is now a logged datapoint, not
   a failed experiment.
3. **Panel-vs-separate A/B with refusal as a readout** — tool-mastery's
   Finding 3 test, amended per §4.3 to log refusal alongside identity
   grade. Generates the datapoint the public literature lacks.
4. **E3 (face scale, all else frozen)** — promoted above E2: the
   designed-fire evidence (S22, Vinc) vs telemetry tension (T9) is now
   the sharpest open staging question, and face scale is already a
   logged field.
5. **E2 (stylization step)** — demoted: the levers that worked in the
   A/Bs were not stylization. Run only if a scene class refuses across
   repaired inputs and fresh windows.
6. **E8 (provenance chaining)** — unchanged position; external support
   strengthened (§2.5, §6.1 A12).
7. **E6 (one unchanged retry, logged)** — unchanged: a measurement, not
   a habit; §3.1 predicts occasional flips on boundary items and our
   1/19 is consistent with most of our refused scenes sitting far from
   the boundary on their refusal day.

---

## 7. Sources

**Primary (internal):**
- A/B firing results — `~/workspace/research_notes/refusal-learning-20261122/COMPLETION_AB.json`
- Round 1 mechanics — `~/workspace/research_notes/refusal-learning-20261122/02_refusal_mechanics.md`
- Telemetry — `~/workspace/research_notes/refusal-learning-20261122/03_telemetry.md` + `03_fires.csv`
- Aggregate — `~/workspace/research_notes/refusal-learning-20261122/AGGREGATE.md`
- Tool mastery — `~/workspace/research_notes/tool-research-20261122/01_tool_mastery.md`

**Angle 1 (practitioner field reports):**
- Vinc — Likeness rejections by video provider (own-pipeline refusal counts by engine/mode/shot type): https://www.vinc.ai/blog/likeness-rejection-by-provider
- ReelDouble — Why AI video engines refuse a cartoon of a famous person (updated Nov 2026; failure-card remedies; own-character false positive): https://reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse
- Callirra — What gets refused on Seedance, and how the two review layers differ (platform operator; route variance): https://callirra.com/guides/seedance/seedance-refusals-explained
- Eromify — Veo 3.1 vs 3.1 Fast (third-try flip of an unchanged image-conditioned fire): https://www.eromify.com/veo-3
- SYNTX / Medium — Why AI video models block copyrighted characters (2026 tightening timeline; grid/blur/clay methods — cited as rejected, §2.5): https://medium.com/@syntx.ai/why-do-ai-video-models-block-famous-characters-we-share-3-workarounds-df1440d5364c
- Venice API docs — Seedance face-media consent (per-asset attestation state; public-figure likeness 422): https://docs.venice.ai/guides/media/seedance-face-consent
- Scenario KB — Content policy & copyright, what each model allows (multi-provider block triggers; one-factor method): https://help.scenario.com/articles/8779329416-content-policy-copyright-what-each-model-allows
- VdoBloom — AI video stuck or failed? (fix sequences; retry discipline): https://vdobloom.com/blog/ai-video-stuck-generating-or-failed-fix/
- VdoBloom — Veo 3 refused my prompt (false-positive classes; support codes): https://vdobloom.com/blog/why-veo-3-refuses-prompts/

**Angle 2 (session/window/cross-day):**
- Lurie et al. — Accounting for Stochasticity in Studies of LLM Refusal (identical prompts ×100 × 4 dates; Bernoulli per-item refusal probabilities): https://emmalurie.github.io/files/EvalEval_2026.pdf
- OpenAI Community — "Your Guardrails are Abysmal" (session clustering, fresh-chat reset, day-to-day drift — practitioner anecdote): https://community.openai.com/t/your-guardrails-are-abysmal/1418136
- Agent KB — AI image generator refuses harmless requests (OVERT benchmark; surface-dependent refusal rates): https://agent-kb-autopublish.vercel.app/ai-image-generator-refuses-harmless-requests/

**Angle 3 (panel vs separate):**
- Jutsu Studio — AI character reference sheet (build the sheet, cut it into files; one face per character): https://jutsustudio.com/blog/ai-character-reference-sheet/
- Bonthous / Medium — The Character Bible (multi-panel turnaround, then single-subject crops as references): https://medium.com/@info_13818/the-character-bible-how-to-build-a-reference-sheet-that-survives-200-generations-4e680bdc7622
- SceneOS — Character sheets for AI video (face close-up separate; sheet for body/outfit; role per picture): https://sceneos.io/kb/character-sheets-for-ai-video/
- Starrd — Character sheet or storyboard grid? (grid sequencing → hard cuts; Seedance 2.0 pipeline data): https://www.getstarrd.app/blog/seedance-character-sheet-vs-storyboard-grid
- Aetherwave — Reference images: what each model actually does with them (single-image aspect anchoring, measured): https://aetherwavestudio.com/kb/video-studio/reference-images.html

**Angle 4 (check_type strings):**
- GovTech Singapore (AI blog) — Decision models for guardrails: exploring Jev and Kev for moderation: https://blog.ai.gov.sg/decision-models-for-guardrails-exploring-jev-and-kev-for-moderation/
- arXiv — Jev as an LLM Safety Guardrail: input filtering, selective output review, and over-refusal: https://arxiv.org/html/2611.08845v1
- JevDirectory — Guard Jev (community guardrail demo; threshold-computed verdicts): https://www.jevdirectory.org/resources/norbertbodziony-guard-jev
- Wiro — Seedance v2.5 Flash (public-figure likeness among filter signals): https://wiro.ai/models/bytedance/seedance-v2-5-flash
- `mango_guard`: no public source found (searches returned only unrelated MangoApps workplace software: https://www.mangoapps.com/help/compliance_content_governance)

*End of report. Research only — no generation calls were made, no skills
were edited, nothing was committed.*
