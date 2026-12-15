# DEVIL'S ADVOCATE #1 — PRODUCTION (2026-11-22)

> Mouth-repaint route removed 2026-12-14 (user order: never worked, hallucinated).

**Verdict in one paragraph.** The production system is measuring the
wrong end of the pipeline with ever-increasing precision. Tonight's
lipsync fold made the *clock* research-grade (forced alignment,
landmark DTW, cross-correlation refinement, a PCHIP warp renderer, a
calibrated master gate) — while the era's actual losses sit at the
*front* of the pipeline, unmeasured: **55% of likeness-era video fires
are refused before a frame exists**, plans are arithmetically
unaffordable at the observed landing rate, the chorus hook is the
worst-delivered slot class in the catalogue, two shipped masters carry
covers caused by our own file plumbing, and takes keep landing at the
wrong aspect ratio under a QC stack that has no gate for it. The
system produces standing laws faster than it produces measurements,
and at least two of its current laws contradict each other. The user
asked whether devil's advocate is good. This document is the case
that the system needs it — because every finding below was already
sitting in the system's own ledgers, unread as a pattern.

Method: disk first (skill, both in-flight projects, MV-29 lab
ledger, COMPLETION.json disclosures for MV-22…MV-29, detection-
research), then online research on current winning practice. Every
claim carries its evidence. Where the system's own research was
right, I say so — an audit that only attacks is as useless as one
that only praises.

---

## F1 — Refusals are the #1 production loss, and they are managed by folklore, not measurement

**The slip.** `integrity_check_failed` is now the single largest
consumer of generation budget in likeness work, and the system's
response to it is a pair of anecdotal laws (action-peak restaging,
naming prohibition) that its own newest skill section contradicts.

**Disk evidence.**
- Refusal census, likeness era (from TAKE_HISTORY / COMPLETION):
  MV-30: 12 video fired, 6 landed, **6 refused (50%)**; volley 2
  alone went 1-for-6. MV-31 volley 1: 6 fired, 3 landed, **3 refused
  (50%)**, plus 2 storyboard restages fired, 0 landed. MV-29 lab:
  2 fired, **0 landed**. Combined: **11 of 20 video fires refused
  (55%)**. Shipped-era baseline for contrast: MV-23 2 refusals,
  MV-24 1, MV-28 1 — roughly 3–7% of calls.
- MV-30's own run-2 ledger dismantles the staging theory: *"the
  refusal set is not explained by any single scene design"* — S02 t2
  used the **same staging family and the same frozen canon block**
  as S02 t1, which passed in run 1, and was refused. The Judge
  chamber scenes passed in both runs; every pit-floor fire in run 2
  died. Nobody knows why, and the system has no instrument that
  could find out.
- The skill's new block-diagnosis section (folded tonight, SKILL.md
  §"Block diagnosis") states that an **instant** `integrity_check_failed`
  refusal is an **INPUT-checkpoint** event — a name in the text or
  **a face in the reference still** — and says flatly of that class:
  *"no action change helps, generation never starts."* Every MV-30/31
  refusal on record was instant, before frames. Yet the remedy
  actually applied in MV-30 run 2 (S03 restaged rear-line → front-line)
  and directed again for MV-31 run 2 (S04 to be re-fired *from the
  same STB_S04 still* with a changed action peak) is the
  **output-checkpoint** remedy. By the skill's own diagnosis, the
  suspect variable — the conditioning still / panel sheet — is the
  one thing being held constant across retries.
- Two standing orders contradict each other in the same document:
  the fold says *"retry ONCE first (borderline checks are
  stochastic)"*; the standing refusal rule says never re-fire a
  refused design. Both cannot govern the same fire.
- There is **no refusal telemetry anywhere**: grep of SKILL.md finds
  five mentions of "refus*" and no rule requiring a per-fire record
  of checkpoint timing, reference set, prompt hash, or outcome that
  could ever turn this from anecdote into data.

**What the winners do instead.** The actual Slopcannon (slop.cc)
does not charge for a failed render with no deliverable — its
economics assume failure is free, so its users iterate against the
filter instead of rationing against it
(https://slop.cc/). The Kling MV workflow writes a **retake limit
into the shot list before generating** and budgets ~2 takes per kept
shot from the start (https://www.kling4.co/blog/kling-ai-music-video-2026).
Nobody in the winning set treats a refusal as a mystery to be
theorized about after the fact; they either don't pay for it or they
planned for it.

**Concrete fix.** (1) Refusal telemetry as a coordinator-brief
requirement: every fire logs timestamp, checkpoint class (instant vs
post-render), exact reference set, vehicle hash, outcome — one
append-only `REFUSAL_LOG.md` per project. (2) Before any further
restaging of MV-31 S04/S05/S06 or MV-30 S03, run the one controlled
experiment the diagnosis section implies: same vehicle, **swap the
conditioning still** (regenerate the storyboard still from the panel
sheet with a different seed/design) on one blocked scene. If it
lands, the still was the trigger and every pending "restage the
peak" brief is wrong. **Live falsifiable prediction:** MV-31 run 2's
S04 fire — same STB_S04, new action peak — refuses again if the
input-checkpoint theory is right. (3) Reconcile the retry
contradiction in the skill text: one rule, stating which checkpoint
class gets the single stochastic retry.

**Cost.** Telemetry: ~30 min of brief boilerplate, zero generations.
The A/B: 1 image + 1 video generation. Reconciling the rule text:
one skill edit.

---

## F2 — The plans are arithmetically unaffordable at the observed landing rate

**The slip.** Scene counts are set by the song; budgets are set at
40; nobody multiplies them together before firing. At the landing
rate the builds themselves are measuring, MV-30 and MV-31 both run
out of generations before they run out of scenes — which means the
finale sections get covered, cut, or rushed by arithmetic, not by
choice.

**Disk evidence.** MV-30: 26 scenes, 40 budget. After two volleys:
12 fired, 6 landed, covering 7 of 26 scenes (S02 partial — line 2
still owed; S03 blocked after two stagings). COMPLETION.json's own
owed list: S02 line 2, S03, S08/S09/S10 refires, and S11–S26 = **~21
slots against 28 remaining fires**. At the build's combined 50%
landing rate those slots need ~42 fires. At volley 2's rate (1 of 6)
they need 126. MV-31: 25 scenes; after volley 1, ~19 slots owed
against 34 fires — needs ~38 at 50%. The plan stage contains no
landing-rate assumption at all; the first time the arithmetic
surfaces is when the budget is nearly gone.

**What the winners do instead.** Kling's MV costing is explicit:
a 2:30 song costs 2,050–3,550 credits *"if every shot works first
time, and roughly double that at two takes per kept shot"* — the
retake multiplier is in the plan, not discovered in the wreckage
(https://www.kling4.co/blog/kling-ai-music-video-2026). The
slopcore productions that defined the genre oversample as method:
*Escape Velocity*'s making-of records **91 video submissions and
636 images from 188 prompts for one video** — "the practice volume
should dwarf what ships" (https://bricaud.github.io/blog/slopcore/,
https://limitededitionjonathan.substack.com/p/the-most-honest-art-in-ai-right-now).

**Concrete fix.** Plan-stage budget rule: scenes planned ≤ budget ×
trailing landing rate (per build class — likeness builds currently
0.45–0.50, original-character builds ~0.9) × 0.8 safety. Write a
per-scene retake limit into MV_PREPRO (Kling-style). Mid-build, when
the measured rate drops, the *plan* sheds scenes at the next volley
boundary (merge two verse scenes, demote a scene to a planned cover)
instead of the assembly inheriting holes at the finale.

**Cost.** Zero generations. One plan-stage rule + one column in the
prepro template.

---

## F3 — The chorus hook is the worst-delivered slot class in the catalogue

**The slip.** The hook is the ten seconds the video is remembered
by. Across four consecutive builds it is the slot most likely to
ship as a wordless cover or not ship at all — because hooks get the
most extreme staging (group lines, exaggeration peaks, signature
gags), which is exactly the staging the input checkpoint kills, and
the safe fallback is only ever discovered after the budget is spent
proving it.

**Disk evidence.**
- MV-25: **all six hook windows** (the "stuffed tonight" lyric) ship
  as wordless event covers — the generator refused the sung hook
  three times (COMPLETION.json disclosed_flaws[0]).
- MV-29: S04 generation blocked ×2 → caption-carried cover assembled
  from other scenes' spans.
- MV-30: S03, the chorus hook, is the plan's designated hook test —
  refused as a rear-line staging in run 1, refused again as a
  front-line restage in run 2 (still *and* video). The hook of the
  current build is **unproven on video** after 12 fires.
- MV-31: S05, explicitly labeled "chorus hook test," blocked —
  storyboard still refused twice across two stagings, fallback video
  fire refused.
- Meanwhile the *safe* stagings land: MV-30 S04 (solo hero sing),
  S05 (hero centre, gag in the background), S06/S07 (solo Judge)
  all KEEP with G7 ≥0.8. The pattern is not "hooks are hard"; it is
  "the hook is where we spend our most refusable staging first."

**What the winners do instead.** Bone's own practice, already banked
in our research and partially adopted as A3: the hook sits on **one
designated singer in a repeatable, simple stage**, and spectacle is
layered around a performance that already exists. The varg
music-video skill — which states it encodes the workflow behind the
most-watched AI MVs on X in 2026 — gives every singing shot a
**dedicated lip-sync pass against the real vocal**, because a hook
that exists can be finished, while a hook that was never generated
cannot (https://agentarea.ai/skills/varghq-skills-varg-music-video/).

**Concrete fix.** Hook-first staging law: a hook slot's **first**
fire is always its safest staging (solo designated singer, steady
camera, simple singular motion — the skill's own borderline-likeness
advice). Spectacle versions (group lines, gag peaks) are volley-2
*upgrades* fired only after a hook KEEP exists. A plan that makes
the hook its staging experiment fails the plan gate.

**Cost.** Zero generations; one plan-stage rule. Saves, on MV-30's
evidence, ~4 fires per likeness build.

---

## F4 — Grey warps are the norm, the rate is not improving, and nobody tracks the trend

**The slip.** The WORD-SYNC section exists to land sung phrases
inside the 0.80–1.25 comfort band. In the shipped batch, out-of-band
warps are not the exception — they are the texture of every master,
and the count per build is flat or worse from MV-22 to MV-29. The
system discloses each grey and learns nothing from the pile.

**Disk evidence** (COMPLETION.json disclosures, shipped masters):
MV-22: **8** grey phrase warps (worst S10 k=0.513) plus 4 wordless
stretches incl. one at the 0.5× floor (k=2.0). MV-23: **8** greys
(0.604–1.425). MV-25: 3 greys. MV-27: worst chunks k=0.57 / 1.49
plus 4 cover stretches. MV-28: worst k=0.57, stretches to k=1.70.
MV-29: **8** greys plus segment fits at **k=1.875, 1.743, 1.667** —
outside even the widest reading of the caps, shipped disclosed.
No COMPLETION.json in the batch reports a grey *rate* (greys ÷ sung
phrases), so the system's headline quantity has no trend line and
no build has ever been asked to beat the previous build's number.
Root cause sits at generation, not assembly: takes are born at the
wrong pace (MV-30 S02 sang the call **once** where the vehicle
asked twice; MV-28 S17 t1 sang 4 of 10 words) and the warp is asked
to absorb the difference. Tonight's PCHIP renderer will make
out-of-band warps *smoother*. It will not make one additional take
land in band.

**What the winners do instead.** The varg pipeline's answer to a
pace-mismatched singing take is not a better warp: Seedance
**re-sings the line in its own timing** against the vocal slice,
then a lip-sync pass finishes it — "it costs less than one retake"
(https://agentarea.ai/skills/varghq-skills-varg-music-video/).
Kling workflows cut the song into section-length pieces and write
shot durations from the shot list, so takes are generated near slot
length instead of being stretched to it
(https://www.kling4.co/blog/kling-ai-music-video-2026).

**Concrete fix.** (1) One new number in every COMPLETION.json:
sung-phrase grey rate, with the previous build's rate beside it.
What gets trended gets managed. (2) Attack pace at the vehicle:
cap lyric span per singing take at what the model demonstrably
delivers at song pace (MV-30/31 evidence: one line per take is
reliable, two is a coin flip) and let the plan buy coverage with
more, shorter takes instead of longer warps.

**Cost.** The metric: one ledger field. The vehicle change: zero
extra generations at plan level (same fires, shorter asks), likely
*fewer* refires.

---

## F5 — Aspect drift: a measured, documented defect that shipped anyway because no gate owns it

**The slip.** Our own video-api-mastery skill measured this months
ago: with images attached and no aspect text, the generator
**adopts the images' aspect — 3:2 in → 1152×768 out**. MV-30 then
landed three of six takes at exactly 1152×768, and the QC stack
recorded the fact as a trivia note.

**Disk evidence.** MV-30 TAKE_HISTORY header: *"Resolutions vary by
take (1152×768 S01/S04/S05, 1248×704 S02, 1280×720 S06) — assembly
conforms to the 1280×720 master."* MV-31 S01: 1248×704. Cropping a
3:2 take to 16:9 discards ~25% of its frame height — every affected
shot is silently recomposed, faces and gag peaks included (S05 is
the balloon-pop signature gag). SKILL.md does contain an ASPECT
LINE rule (vehicle template, line ~1065) — a rule about prompt
text. The gate list G1–G8 (Stage 5) contains **no resolution or
aspect check**, so the rule has no enforcement point, and Stage 5's
own law — *"a failed gate is a reroll reason or a plan rewrite,
never a note"* — is violated by the ledger's shrug precisely
because there is no gate to fail. Either some MV-30 vehicles lacked
the aspect line (checkable by grep, retroactively) or the line was
present and the panel sheets' aspect overrode it (the mastery
skill documents text beating image only when stated "exactly";
the sheets are 2480×992 ≈ 2.5:1, a third aspect in the stack).

**What the winners do instead.** Nothing exotic — Kling/Seedance
take aspect as a tool parameter and return deterministic geometry,
and the slopcore pipeline reviews plates on a board *before* the
video run (obie/slopcore pipeline step 5–6: plates approved, then
three test clips, then the main run), so a geometry defect is
caught at the still, where it is cheap
(https://github.com/obie/slopcore).

**Concrete fix.** (1) Add take resolution/aspect to the QC row as a
hard flag: off-16:9 take = face-safe-crop verified on frames or
re-fire; the flag is recorded in TAKE_HISTORY, not narrated around.
(2) A one-line lint at fire time: every vehicle file greps clean
for the exact aspect string before its fire is authorized; every
reference image in the stack is itself at 16:9 (regenerate or pad
the panel sheets once, centrally, in shared-cast/).

**Cost.** The lint is a grep. Padding the shared sheets: one-time,
~3 images. The QC flag: minutes per volley.

---

## F6 — Takes keep dying in our own plumbing, and the "fix" so far is citing the precedent

**The slip.** Twice in three builds, a *successfully generated*
singing take was lost between the generation tool and the disk —
and shipped as a wordless cover. The second occurrence was
disclosed as "MV-27 S06 precedent," i.e., the failure class had
been named, priced (one covered slot per build), and accepted.

**Disk evidence.** MV-27 COMPLETION.json: *"S06 singing take lost
in a tool-handoff failure (not re-fired per rule); its window
ships as a wordless event cover"* — plus a second incident in the
same build: *"Volley-2 handoff incident: 4 of 5 failed-wrapper
artifacts recovered intact from delivery URLs."* MV-28
COMPLETION.json: *"S22/L40 wordless dawn cover (s22 take lost in
tool handoff, not re-fired; MV-27 S06 precedent)."* The recovery
route (delivery URLs) demonstrably works — MV-27 recovered 4 of 5
that way — yet no standing rule makes landing-to-disk part of the
definition of a landed take, so the loss recurs whenever a
coordinator's handoff chain hiccups.

**What the winners do instead.** Slopcannon's hosted product lists
"generation recovery" as a managed feature — project state and
artifacts are the platform's problem, persisted server-side
(https://slop.cc/). Our architecture made artifacts the *chat
transcript's* problem. The fix is not a platform; it is a
definition.

**Concrete fix.** Land-to-disk rule for every coordinator brief: a
generation counts as landed only when the file is on disk **and**
its md5 is written into TAKE_HISTORY in the same step. A take that
exists only as a tool result is treated as *not yet generated* —
the coordinator re-pulls it from its delivery URL immediately
(proven route), and only a failed re-pull converts the slot to a
cover decision, disclosed as an infrastructure loss, not folded
into the generator-refusal statistics where it currently hides.

**Cost.** Brief boilerplate. Zero generations. Prevents ~1 covered
slot per build at current rates.

---

## F7 — The lipsync fold canonized an unproven pipeline, aimed at the loss that matters least

**The slip.** Let me be fair first: the fold's *diagnosis* is
correct and matches industry evidence — Whisper cross-attention
word times are genuinely bad (a production lyrics shop measured up
to 1,200 ms misattribution and a 38% drift-failure rate before
moving to separation + CTC alignment:
https://ecn-apps.com/pages/articles/real-time-lyrics-synchronization-forced-alignment-architecture.html),
and the aggregate honestly rejected the "99% lip-sync" claim and
designed prototypes instead of declaring victory. The slip is
sequencing and aim.

**Disk evidence.**
- **Canonized before measured.** SKILL.md's WORD-SYNC section now
  states the five-stage pipeline (Demucs → WhisperX + MMS-FA dual
  alignment → landmark DTW on phonetic posteriors → GCC-PHAT
  refinement → silent-span gate) and the PCHIP renderer as *the*
  standard, present tense. The aggregate's own L9 says every speech
  accuracy figure behind it is a ceiling, not a promise, and the
  deciding artifact — the timing prototype's A/B table — **does not
  exist yet**: `prototype_timing/` tonight contains a work
  directory and no results; the warp prototype is mid-build on one
  segment. This is the system's signature move, third occurrence:
  the action-peak law (n=2 scenes), the naming finding (n=2 lab
  fires), now a five-stage timing stack (n=0 house measurements) —
  each written into standing law within hours of the observation.
- **Aimed at the small loss.** The fold optimizes how precisely we
  *measure* takes after generation. F1, F2 and F6 — refusal,
  affordability, plumbing — burn more shipped quality per build
  than anchor error ever has: MV-29 shipped a hook at k=1.875 not
  because its anchors were off by 100 ms but because the take's
  pace was wrong and the alternatives were a blocked slot and a
  cover. No plausible anchor improvement changes that master's
  worst second.
- **The field's version is cheaper.** The varg skill's timing
  method, in full: run Whisper on the **vocal stem with the lyric
  sheet passed as the prompt**, align the sheet to the transcript,
  and **move each word start to the vocal onset**. No DTW, no
  second aligner, no cross-correlation layer — and the effort saved
  is spent on the per-shot lip-sync pass (F8). Spotify's research
  makes the same point from the other side: lyrics alignment
  needed *music-specific* signal (joint pitch detection) to beat
  speech pipelines, because singing is not speech
  (https://research.atspotify.com/publications/improving-lyrics-alignment-through-joint-pitch-detection);
  the take side of our problem — an AI voice singing over generated
  backing — is the hardest variant in the literature and the one
  with zero house measurements so far.

**Concrete fix.** Tag every 2026-11-22 fold section in SKILL.md
PROVISIONAL — prototype pending, Whisper swing remains the
operational fallback — and gate MV-30's assembly on the timing
prototype's *table*, not on the assembly calendar. If the prototype
confirms the stack, the tags come off with evidence attached. If
it doesn't, the skill should not have spent a month pretending.

**Cost.** One editing pass over the skill. Zero generations. The
cost of *not* doing it is the next DA pass writing this finding
again with a bigger n.

---

## F8 — The lip-sync finishing pass — the field's standard answer to exactly our grey/cover slots — is still frozen, and nobody has priced the key

**The slip.** The skill's repaint protocol has sat at "NOT built,
NO spend without user go-ahead" while build after build ships the
slots it exists for as covers and 1.875× warps. Tonight's aggregate
returned LATER with a bounded two-horse test (LatentSync 1.6 vs
OmniSync) — a *local-GPU* framing that this CPU-only VM cannot run
(LatentSync 1.6 needs ~18 GB VRAM), which makes the proposal easy
to keep deferring. The hosted price was never computed, so the
user has never actually been asked a question with a number in it.

**Disk evidence.** Structural/grey inventory the lane exists for:
GAP-B at 0.438× (structural-slot rule), MV-28 S21 at k=0.57 (the
warp prototype's own test subject tonight), MV-29's 1.875/1.743
segments, and every covered hook in F3. The repaint section of
mentions LSDub — an open-source, ComfyUI-native, **music-video-
specific** dubbing pack that warps the singer's own lips to the
song, *scores every shot*, and runs its triage lane on CPU
(https://nodex.directory/node/lsdub).

**What the winners do instead.** A dedicated lip-sync pass on
singing shots is now commodity infrastructure: sync.labs' sync-3
re-syncs existing footage at **~$0.11–0.13 per second** (a 10 s
hero take ≈ $1.10–1.30), handles profiles and hand occlusions;
LatentSync 1.6 is free where a GPU exists; the varg pipeline
treats the pass as a line item cheaper than one retake
(https://www.cinemadrop.com/blog/ai-lip-sync,
https://agentarea.ai/skills/varghq-skills-varg-music-video/).

**Concrete fix.** Put a *priced* proposal in front of the user —
the go-ahead rule is his and stands — offering the bounded test in
its cheapest falsifiable form: **one** delivered grey take (MV-28
S21, k=0.57) through one hosted sync pass (~$2 of API) plus a
zero-spend LSDub CPU triage on the same take, judged by the G8
prototype + ear against the shipped warp. Total exposure ≈ $2 and
an hour. If it wins, F3/F4's worst slots get a real treatment; if
it loses, the lane closes with evidence instead of habit.

**Cost.** The proposal: free. The test: ~$2 + ~1 parent hour,
*only on the user's go-ahead*.

---

## F9 — Ceremony: a 3,694-line research empire, and gates whose overrides are routine

**The slip.** The system's measurement apparatus has grown far
past its evidence. Research artifacts accumulate; almost none of
them ever touch a shipped master; and the gates that do run are
overruled by hand often enough that the reported PASS is frequently
a human judgment wearing a gate's uniform.

**Disk evidence.**
- `detection-research/DETECTION_FINDERS.md`: **3,694 lines, 45
  UNTESTED markers, finders F-1…F-40.** The one finder tested
  end-to-end (F-27) is excluded from the new G8 spec as *inverted*
  on its test pair. F-36/F-37/F-40 remain untested yet are already
  written into G8 as report-only companions — unbuilt instruments
  cited by an unbuilt gate. The same directory holds dozens of C11
  SLERM sprint files (beat/flow/HPSS/TSM/voice…) whose total
  shipped-master footprint is one paragraph (the snapper error
  model).
- G7 hand-check overrides in the last two projects alone: MV-30
  S01 (hallucinated words waved through), MV-30 S05 (the hook's
  signature word "smoov" rendered "move" at p 0.95/0.99 — PASS by
  override), MV-31 S01 (junk ASR waved through), MV-29 L29
  (song-side unmatched, captioned from the sheet). G7 also catches
  real failures (MV-28 S09 paraphrase, S17's 4-of-10 words), so
  the charge is not "G7 is useless" — it is that COMPLETION
  reporting counts override-PASSes as gate PASSes, inflating
  confidence in the apparatus that the next plan then relies on.
- Freezedetect has run on every take of MV-30 and MV-31 and has
  flagged exactly one span: MV-31 S01's *designed* plate hold. It
  has never caught a defect. Panel-sheet grades (A−, B+) are
  recorded for every cast pack and have never blocked a fire,
  changed a vehicle, or been cited in a verdict.

**What the winners do instead.** The slopcore pipeline's QA is
embarrassingly small next to ours — measured lip sync, spend caps,
a review board — because every step ends at a human director's
answer (https://bricaud.github.io/blog/slopcore/). Obie's skill
keeps "every mistake and the rule it produced" in one lessons
file: the rules that exist are the ones that *fired*
(https://github.com/obie/slopcore).

**Concrete fix.** (1) Freeze new finder banking until F-36/F-37/
F-40 are tested on house material or deleted from the file —
research debt is still debt. (2) COMPLETION.json reports G7 as
two numbers (clean passes, override passes); overrides are data
about the gate. (3) Demote freezedetect to masters-only, where a
freeze is a ship defect; at take level it is a ritual that has
never once changed an outcome.

**Cost.** Negative — every volley gets shorter. The finder freeze
costs only the feeling of progress.

---

## The 3 fixes I would implement first, if I were the parent

1. **F1 — refusal telemetry + the still-swap A/B, and reconcile
   the retry contradiction.** Attacks the largest measured loss
   (55% of likeness-era fires) with the cheapest possible
   instruments: a log, one image, one video fire, one skill edit.
   Everything else in production gets cheaper the day refusals
   become data instead of weather.
2. **F2 — budget arithmetic at plan time.** Scene counts derived
   from budget × measured landing rate, retake limits written into
   the prepro. Zero generations, prevents the worst endgame in
   the system: arriving at a finale with no fires left and
   covering the ending by default.
3. **F3 — hook-first safest-staging law.** The hook is the
   product; four builds of evidence say our current order (most
   refusable staging first, fallback later) is backwards. Solo
   singer first, spectacle as an upgrade on top of a KEEP that
   already exists. Zero cost, effective on the very next plan.

(Free rider, same day: F5's vehicle aspect lint — it is a grep.)

## STOP doing this

**Stop minting standing laws from n=2 samples.** The naming
finding: two lab fires. The action-peak law: two MV-29 scenes.
The race/nationality amendment: by the lab ledger's own words,
"a bare phrase alone shows no differential block effect in this
sample of two" — and it is standing law anyway. Tonight's fold:
a five-stage timing stack at n=0. Each law is individually
plausible; collectively they now contradict each other (F1),
prescribe remedies for the wrong checkpoint (F1), and get cited
as settled in briefs that spend real budget. The replacement
behavior costs nothing: a new production claim enters the skill
as a **candidate** with a named test and a sample size; it is
promoted to law when the test lands, and it carries its n in the
text forever. A system that cannot remember how little it knew
when it decided will keep deciding that way.

---

*Devil's Advocate #1 — Production. Sources: SKILL.md and
video-api-mastery SKILL.md (house), MV-30/MV-31 TAKE_HISTORY +
COMPLETION, MV-29 likeness-lab CONFORMANCE_LEDGER, MV-22…MV-29
COMPLETION.json disclosures, lipsync-fix-20261122/AGGREGATE.md,
DETECTION_FINDERS.md; online: slop.cc, kling4.co MV guide,
agentarea.ai varg-music-video skill, bricaud.github.io slopcore
analysis, github.com/obie/slopcore, cinemadrop.com lip-sync
survey, nodex.directory LSDub, ecn-apps.com forced-alignment
post-mortem, Spotify Research lyrics alignment. No skill edits,
no project edits, no generations, no commits were made in
producing this audit.*