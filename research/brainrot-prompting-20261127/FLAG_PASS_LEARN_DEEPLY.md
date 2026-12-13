# FLAG PASS — LEARN DEEPLY packet vs the brainrot prompting research (2026-11-27)

**Order:** user Telegram msg 1262 — "now use that to flag our another research."
**Target flagged:** `~/workspace/research_notes/learn-deeply-20261127/PROMPTING_AND_COHESION.md`
(cited below as **LD**, with section + line numbers), plus a prompting-only
sweep of `writing-loop-20261127/ANGLES.md`, `writing-loop-20261127/GAPS.md`,
and `devils-advocate-pass4-20261127/DA4.md`.
**Sources of truth (newer research):**
`brainrot-prompting-20261127/PROMPTING_STRATS.md` (cited as **STRATS**, strategies
S1–S26) and `brainrot-prompting-guides-20261127-1825/report.md` (cited as
**REPORT**, with section numbers) + its `notes/sources.md`. Lane files under
STRATS are cited through STRATS' own lane references.
**Method:** LD read claim by claim (every numbered transplant, the
thicker/thinner verdicts, the panel-sheet correction, the identity schools,
the dialogue budgets, the cohesion ranking). Nothing was edited except this
report.

**Verdict key:** CONTRADICTED = the newer research says the opposite ·
REFINED = claim stands, spec changes · CONFIRMED = newer research backs it ·
UNSUPPORTED-NOW = claim had no published backing and the new research also
finds none · MISSED = the new research carries a strategy the older packet
should have caught and didn't.
**Severity:** HIGH = a doctrine or folded skill rule rests on it · MED · LOW.

**Counts: 31 flags — CONTRADICTED 1 · REFINED 10 · MISSED 18 ·
UNSUPPORTED-NOW 1 · CONFIRMED 1. HIGH severity: 7 (F-01 through F-07).**

---

## HIGH severity

### F-01 — The verbose verbatim description block (LD §1.2a lines 75–77; §1.4 school 1, lines 144–150)
- **Older claim:** the fruit-drama form's per-clip prompt is built on the
  character's *full description block*, "the only long part, and it is a
  constant, not writing"; school 1 (verbatim text block) is presented as a
  co-equal identity school, and LD carries the house verbose-affirmation
  doctrine (msgs 851/866) without a size limit on the block.
- **Newer research:** STRATS **S4** — keep the verbatim carriage, but re-spec
  the block as a **5–7-anchor keep-list + specific negatives + a scale line**;
  drop exhaustive feature-by-feature prose where it duplicates or could
  contradict the reference pixels, because "every text attribute that
  disagrees with the image is a drift vector, and text/reference conflict
  produces a remix" (Lane B #47, #50–55; Elser, Razi, Castaly, DreamDrive).
  REPORT §2a states the convergent rule independently: "Don't re-describe
  what the reference shows" (EasyVid: re-describing "gives the model two
  versions to choose between"; the Atlas outfit-repetition exception is
  within-generation only).
- **Verdict: REFINED.** The verbatim half is confirmed; the *verbose* half is
  contradicted by the published record.
- **Severity: HIGH** — the msg-851/866 verbose-affirmation doctrine rests on
  this school.
- **Action:** A/B pilot already covers it (STRATS transplant #10) — annotate
  LD §1.4 that school 1's verbose form is the contested half; no doctrine
  swap before the pilot.

### F-02 — Panel sheets: "the literature has already voted" (LD §2 gap #2, lines 348–355; transplant #2, lines ~445–451)
- **Older claim:** our composite panel sheet is "the exact shape Higgsfield
  warns against"; the cross-vendor unit is 3–4 separate angle images, frontal
  first; default to separate angles meanwhile, run the queued A/B — "The
  factories' literature has already voted."
- **Newer research:** STRATS **S6** — the choice is **model-dependent**;
  a composite sheet stays a legitimate *primary* reference in three named
  cases: (a) the tool accepts effectively one identity image, (b) the sheet
  is that model's tested input class, (c) cast scale/style unity must be
  baked in (the two-solo-sheets failure — siblings drawn the same size
  across 11 shots — was fixed only by a joint line-up reference). REPORT §2a
  shows the sheet literature voting the other way as well: InVideo's
  front/¾/profile/back + face close-ups sheet *locked before any video*;
  Rushilo's 4-angle sheet per character.
- **Verdict: REFINED.** Separate angles stay the multi-slot default; the
  blanket demotion (and the "already voted" framing) does not survive.
- **Severity: HIGH** — the 2026-11-27 video-api-mastery panels-QC-only
  correction was folded from this claim.
- **Action:** re-fold skill rule per STRATS transplant #13 (model-dependent
  sheet rule, three named cases).

### F-03 — Silent rewrites: no category anywhere in LD
- **Older claim:** LD's refusal-adjacent content is §1.7 (negative prompting,
  vendor reality check) and §5 (honest negatives). Refusal is treated as a
  binary land/block event; landed takes are taken as as-asked.
- **Newer research:** STRATS **S3** + headline verdict 4 — refusal has five
  published forms: hard block (**~40%**), **silent rewrite** (200 OK, billed,
  wrong content), soft degradation, latency throttle (2.3× median), post-hoc
  flag (Lane C #9; Hedra audit, 16,800 calls across 7 media APIs). "Some
  'landed' takes in any pipeline may be undetected rewrites."
- **Verdict: MISSED.**
- **Severity: HIGH** — house refusal telemetry counts lands as successes; the
  rewrite category changes what a "land" means.
- **Action:** re-fold skill rule per STRATS transplant #3 (rewrite-suspect
  diffing on boundary-class fires); annotate LD §5.

### F-04 — Anti-bleed staging system absent (LD passim; nearest item §1.7 line 228)
- **Older claim:** LD's only anti-duplication device is one item in the Veo
  community negative list ("no duplicated characters"). Nothing on cast
  enumeration, exclusion of named-but-absent people, an anti-clone line, or
  lips-move attribution for drama scenes.
- **Newer research:** STRATS **S1** (verdict: BEATS) — the full Dawnwood /
  Kling 3.0 system: one identity token per character; "only A and B appear;
  nobody else"; the anti-clone line verbatim; every line attributed
  speaker + listener + "only [Name]'s lips move"; off-screen lines marked
  with all on-screen mouths closed. REPORT §1c/§2b corroborate each element
  (mentioned-people-get-drawn, wrong-person-mouths-line, anti-clone line
  quoted verbatim from Dawnwood).
- **Verdict: MISSED** (one ingredient present as a negative; the system is
  absent).
- **Severity: HIGH** — STRATS names this "the fullest published system for
  exactly our failure class" (multi-character bleed).
- **Action:** re-fold skill rule per STRATS transplant #1 (mandatory
  multi-character drama vehicle section).

### F-05 — Emotion labels: the rule exists in LD only as an LTX-scoped aside (LD §1.2d, line 109)
- **Older claim:** "Emotion is written as physical cues, never abstract
  labels" — stated *only* inside the LTX prompt form. No transplant among
  LD's 13 carries it; the show/drama pipeline gets no performance rule.
- **Newer research:** STRATS **S5** (Tier 1) — ban emotion labels in drama
  prompts generally; write per-cut FACE lines as muscle recipes (masseter /
  corrugator / tear-pooling detail); melodrama scale comes from premise +
  one delivery adverb per line + soap sound stings. REPORT §1c: Dawnwood —
  "'Sad' gives you a generic sad face. Our builder replaces emotion labels
  with physical recipes"; PixVerse V6 publishes the same idea as worked
  examples. (Minor counter-current, noted for honesty: PixVerse's official
  formula keeps an "emotional atmosphere" slot for mood — REPORT §1a — so
  the ban binds character faces in drama prompts, not every slot on every
  model.)
- **Verdict: MISSED** (present as a seed, never generalised, no recipes).
- **Severity: HIGH** — a Tier-1 strategy with no counterpart rule in LD's
  transplant list.
- **Action:** re-fold skill rule per STRATS transplant #2 (emotion-label ban
  + FACE-line recipes as the drama performance spec).

### F-06 — Stills-first tax unnamed: generated sheets re-render the person (LD §3, line 421)
- **Older claim:** "Stills-first adherence (msg 861) is exactly their
  practice… the gap is not *whether* stills come first, it is *what happens
  to the still afterwards*: they file it as a named permanent asset." The
  generated still/sheet is treated as a faithful carrier of the photo's
  likeness.
- **Newer research:** STRATS **S2** (verdict: BEATS) — a sheet built from a
  real photo *re-renders* the person; the video model then faithfully
  renders an already-drifted intermediate. Mitigation: attach the **original
  photo alongside** any generated sheet/set; where the tool takes
  effectively one identity image, prefer the original photo (Lane B #32,
  Starrd pipeline data).
- **Verdict: MISSED.**
- **Severity: HIGH** — the msg-861 stills-first doctrine route runs through
  the unexamined intermediate on every likeness build.
- **Action:** re-fold skill rule per STRATS transplant #11
  (original-photo-alongside-sheet); note the house ≤2-image doctrine means
  photo + sheet consumes the whole image budget — flag for the parent when
  a world/composition image is also wanted.

### F-07 — Chaining-as-law lacks the master-asset anchor (LD §2 "THICKER" defence, lines 324–337; cohesion #5, line 291)
- **Older claim:** our last-frame→first-frame chaining law is "more
  disciplined than anything the factories document," defended as-is; LD
  contains no face-size heuristic and no rule about *what a chain anchors
  to* beyond the previous unit's frame.
- **Newer research:** STRATS **S17** — keep identity-critical faces at
  **≥20% of frame** (below that the model substitutes a plausible different
  face); repair drift **at the master asset**, never by chaining off the
  latest variant; "anchor chains to the master reference assets, not to the
  most recent take." S17 explicitly composes with chaining (Lane B #49 also
  CONFIRMS chaining itself) — chain for continuity, re-anchor identity to
  the master set whenever a face matters.
- **Verdict: REFINED.**
- **Severity: HIGH** — the CONTINUITY METHOD is a folded skill rule; chained
  drift compounds exactly where the rule is silent.
- **Action:** re-fold skill rule per STRATS transplant #15 (20% heuristic +
  fix-in-the-master-asset, composed with chaining, not replacing it).

---

## MED severity

### F-08 — "Google's own Veo guidance: repeat the full description unchanged" (LD §1.2a, lines ~71–74)
- **Older claim:** Google's Veo guidance, "quoted in the same guide"
  (ToonlyAI), instructs repeating the full description unchanged in every
  prompt — cited as authority for school 1.
- **Newer research:** the deep-research pass opened Google's actual Veo 3.1
  guide live (REPORT §1a, sources.md): it teaches the five-part formula and
  **Ingredients** (reference images carry identity; the example prompt does
  not repeat a description block), and Google's newest guidance moved
  dialogue syntax as well (REPORT §3a). The "repeat the full description"
  instruction appears in no Google text the new research could open.
- **Verdict: UNSUPPORTED-NOW** — a secondhand attribution the newer,
  source-opening pass could not corroborate and partly undercuts.
- **Severity: MED** (it is one authority among several for F-01's school,
  not the doctrine's sole leg).
- **Action:** annotate packet — downgrade to "tutorial-attributed, not
  verified in Google's own guide."

### F-09 — Sheet face rule stated unscoped (LD transplant #3, line 453)
- **Older claim:** "exactly one face per sheet — blank/erase faces on the
  full-body panels, keep the single frontal close-up face" (Higgsfield's
  Seedance discipline, transplanted without a model scope).
- **Newer research:** REPORT §2a — InVideo's consistency method prescribes
  the opposite geometry: front, ¾, profile, back **plus face and mid-angle
  close-ups on the sheet**, locked before video, because scars/accessories
  "drift first if the model never sees them clearly." STRATS S6's sheet
  discipline (≤6–8 views, identical lighting, neutral expressions, no
  text/labels) likewise assumes multiple face-bearing views.
- **Verdict: CONTRADICTED** as a universal rule; it survives as a
  Seedance/Higgsfield-scoped discipline.
- **Severity: MED.**
- **Action:** annotate packet — scope the rule to Seedance-class sheet
  consumers; fold with F-02's model-dependent sheet rule.

### F-10 — Role sentences: "untested here" is now half-stale; negative boundaries absent (LD §3, line 420; transplant #7)
- **Older claim:** per-image role sentences are a portable pattern,
  "untested here, test already queued"; roles state only what an image
  locks.
- **Newer research:** STRATS headline verdict 2 + **S7** — role sentences
  **CONFIRMED unanimously** in the published record; the extension is
  **negative boundaries** ("@Image2 defines the environment; do not
  transfer its character") plus same image = same role = same slot order =
  same wording across a production (Lane B #11, Elser; Lane A #4, Segmind).
- **Verdict: REFINED** (the published half is settled — only our-tool
  measurement remains open; the negative half is new).
- **Severity: MED.**
- **Action:** re-fold skill rule per STRATS transplant #14.

### F-11 — Dialogue format note incomplete: the quotes-vs-colon flip and subtitle-garble risk (LD §1.6 route 1, lines ~193–200)
- **Older claim:** native dialogue format "is surface-specific: `Name: line`
  with no quotes on one Veo surface, quoted lines on another (banked in
  video-api-mastery)."
- **Newer research:** STRATS **S12** + REPORT §3a — Google's own pages now
  conflict, and the newest (Oct 2026) teaches **colon, no quotes, because
  quotation marks "can make the model write the words into the picture as
  text"**; Veo burns garbled subtitles into pixels on up to ~40% of dialogue
  scenes (CapsAI/MIT Tech Review). LD nowhere lists burned-in subtitle
  garble as a dialogue-take QC risk.
- **Verdict: REFINED** (surface-specificity stands; the risk model changes).
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #16 (colon-form probe on the
  untested fence + subtitle-garble on dialogue-take QC).

### F-12 — Dialogue apparatus for two-speaker units absent (LD §1.6; transplant #13, line 513)
- **Older claim:** LD ratifies the budget (one line per clip, ~13–15
  words/10 s — confirmed, see Still Standing) but carries no speaker
  apparatus beyond it.
- **Newer research:** STRATS **S11** — bracket labels unique per character
  (`[Character: role, tone]: "line"`), the "Immediately," turn marker, and
  "during this, [other character] remains silent" listener lines; REPORT
  §3a/§3b corroborate across Kling/Veo/Seedance wrappers.
- **Verdict: MISSED.**
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #9.

### F-13 — Camera: no amplitude/speed modifiers, no shot-size ladder (LD §1.2b; §1.2 passim)
- **Older claim:** camera is specified as shot size + angle + one movement,
  early in the prompt. Nothing on amplitude/speed, nothing assigning shot
  sizes to beats.
- **Newer research:** STRATS **S14** — one named move **plus amplitude +
  speed modifiers** (MiniMax grammar: "with small amplitude," "at slow
  speed"; REPORT §1a quotes H3's "pushes in with small amplitude at slow
  speed"), and a size-to-beat ladder (ECU = climax, tight CU = dialogue,
  medium = body, locked-off for micro-expressions; never jump wide-to-macro).
- **Verdict: MISSED.**
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #7.

### F-14 — END STATE is shot-level only; per-action endpoints absent (LD transplant #5, line 462; §1.2c)
- **Older claim:** the action block ends with the shot's end state in prose;
  reference lines state current state. Nothing requires each *action
  inside* the shot to close.
- **Newer research:** STRATS **S15** — open-ended motion is a named failure
  mode: close each action ("then settles back into place"), count beats,
  describe the physical consequence, spend words on verbs not adjectives.
  REPORT §1c (Dawnwood): within each cut all movement runs one way; chain
  same-direction actions; "let the camera land on a definite end frame."
- **Verdict: REFINED** (extends transplant #5 inward, does not replace it).
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #8.

### F-15 — No tail-loss rule (LD §1.3, line 129)
- **Older claim:** "Requirement load, not word count, kills adherence" —
  with no positional consequence drawn.
- **Newer research:** STRATS **S16** + REPORT §1b (Dawnwood): long prompts
  "lose their tail" — **at most ~7 beats per generation, and never put the
  key line or hit on the last beat**. (Seedance exception in REPORT §3a:
  EasyVid puts the spoken line last *on Seedance*, because following text
  gets spoken — the tail rule is about beats/hits, and the exception is
  vendor-scoped.)
- **Verdict: MISSED.**
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #17.

### F-16 — Negatives resolution lacks the category-vs-prop line (LD §1.7, lines 239–243; §1.2b line 228)
- **Older claim:** the factories' resolution is that negatives work as house
  constants in a header/footer — with no distinction between *what* is
  negated.
- **Newer research:** REPORT §2b/§4c.7 — Dawnwood: models draw objects
  named inside negations ("not wearing her cloak" → cloak returns);
  describe only the positive present state for story props. MakeViral's
  standing negative block works because it negates **categories** (text,
  logos, clothing classes), not props. STRATS S23 adds: on models with no
  negative field, a negative list containing trigger words is just more
  positive text for the classifier.
- **Verdict: REFINED.**
- **Severity: MED.**
- **Action:** annotate packet §1.7 — negate categories, never story props;
  state props positively or omit them.

### F-17 — "Burned-in AI text misspells — captions are a post layer" is now too flat (LD §1.7, line 230)
- **Older claim:** in-generation text is dismissed as a class (VdoBloom's
  "no subtitles / no text" because AI text misspells); text is a post layer.
- **Newer research:** STRATS **S21** — a convergent vendor technique for
  short in-image text exists: exact words in double quotes, early, 1–4
  words, placement + lettering traits (not font names) + colour; Ideogram
  is the guide-consensus strongest (Lane E #24–30). This is the missing
  technique under our own WORN NUMBER / FAIR DAY line / tally-board
  devices, which today are post-layer only. (Caveat carried from STRATS:
  no guide addresses worn numbers on a forehead specifically — an
  extrapolation from text-on-object docs.)
- **Verdict: REFINED.**
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #20 (E3 template production
  method for printed-law devices); post-layer captions themselves stand.

### F-18 — No refusal-diagnosis method (LD passim)
- **Older claim:** LD names trigger-adjacent facts (negatives, vendor
  reality) but offers no method for isolating *which* phrase refused.
- **Newer research:** STRATS **S8** — refusal is cue-driven and measured
  (one feared word: +49 pts refusal; feared→least-feared synonym swap:
  +28 pts answer rate; cue-stripping passes 90–98%+); the method is
  **bisection** — halve, resubmit, 3–4 rounds — then meaning-preserving
  synonym substitution (Fear Lexicon arXiv 2611.02348; Golchin & Wetter
  arXiv 2602.16729; SpicyLab).
- **Verdict: MISSED.**
- **Severity: MED** (our MV-34 doctrine names trigger classes from
  experience; this adds the isolation method).
- **Action:** re-fold per STRATS transplant #4.

### F-19 — Age-ambiguity: the largest false-block class is unmentioned (LD passim)
- **Older claim:** nothing on age anchoring or youth-coded vocabulary
  anywhere in LD; the house ADULTS ONLY law is a content rule only.
- **Newer research:** STRATS **S9** — anchor adult ages plainly ("a woman
  in her late twenties") AND strip youth-coded words entirely (girl, teen,
  young, youthful, petite, school, dorm); an age number does not launder
  youth-coded styling; watch Scunthorpe substrings (Lane C #13–14,
  Paintbrush, SpicyLab).
- **Verdict: MISSED.**
- **Severity: MED.**
- **Action:** re-fold per STRATS transplant #5 (lexical half of ADULTS
  ONLY).

### F-20 — Fruit-character construction: anatomy line and look stack absent (LD §2.3; transplant #10, line 493)
- **Older claim:** background/invader identity is handled by costume tokens;
  LD has no construction spec for fruit-headed full-person characters and
  no decomposition of the genre look.
- **Newer research:** STRATS **S22** — the genre-breaking line is explicit:
  "whole people, fruit head, all skin the colour and texture of the fruit"
  (without it you get a fruit on a counter — REPORT §5b, Hook Studio's own
  production lesson); cast = colour + shape + ONE accessory pasted verbatim;
  the look decomposes as render-engine cue + lighting cue + material cue.
- **Verdict: MISSED.**
- **Severity: MED** (the new slate's invader cast is fruit characters —
  e.g. SHE TOOK MY FACE's VELLA).
- **Action:** re-fold per STRATS transplant #12.

### F-21 — Image-tool negatives: no per-model map, no genre-trap warning (LD §1.7 is video-side only)
- **Older claim:** LD's negative-prompting section covers video surfaces
  (Veo list, Seedance/Kling/Runway reality check) and says nothing about
  the image tool's negative mechanics.
- **Newer research:** STRATS **S23** — SDXL takes a real negative field;
  FLUX.2 supports none (short in-prompt "no …"); Midjourney uses `--no`;
  and published photoreal negative lists negative the genre's own positives
  ("3d render, cgi," "plastic skin," "oversaturated," "cartoon") — a
  fruit-soap negative list must be assembled by subtraction.
- **Verdict: MISSED.**
- **Severity: MED** (stills are half the pipeline; a copied photoreal
  negative list would negative our own genre).
- **Action:** re-fold per STRATS transplant #19.

---

## LOW severity

### F-22 — Genre-first action rewrite absent (LD passim)
- STRATS **S10**: for flagged action/fight content — medium in the first
  clause, impact language instead of injury language, consequence kept in
  the edit; named per-model trigger words (Kling V3 "burst"/"explosion";
  Seedance "blade"/"axe"/"spike"/"eliminated"). Confirms + extends our
  MV-34 intensifier finding, which LD does not carry either.
- **Verdict: MISSED · LOW.** Action: re-fold per STRATS transplant #6.

### F-23 — Composition written into the still prompt absent (LD transplant #9 covers a composition *reference class*, a different thing)
- STRATS **S19**: placement/thirds/shot size written into the still prompt
  text itself; for 16:9 confrontation, two-shot or OTS with named
  front/back roles and who stays sharp. (The vertical half of S19 does not
  bind — house law is 16:9 only.)
- **Verdict: MISSED · LOW.** Action: re-fold per STRATS transplant #21.

### F-24 — Stills expression-variant method absent (LD sheet discipline assumes neutral expressions only)
- STRATS **S20**: for expression variants of one character, fix identity
  features and vary only brow/eye/mouth/tears, from a reference + an
  explicit preserve/change instruction; emotion name + visible face parts,
  early in the prompt, framed close.
- **Verdict: MISSED · LOW.** Action: bank with F-05's fold (stills-side
  twin of S5).

### F-25 — Storyboard template split + grid-then-split absent (LD §3; transplant #9)
- STRATS **S24**: storyboard prompt = verbatim continuity-rules block vs
  per-frame instruction block; generate a grid ("six equal frames only, no
  captions/text/logos"), split it for video; hand the next run a panel from
  the last sheet.
- **Verdict: MISSED · LOW.** Action: re-fold per STRATS transplant #22.

### F-26 — TTS delivery craft absent (LD transplant #11 covers register as an asset, not TTS mechanics)
- STRATS **S25**: punctuation is the performance (ellipses, one-word
  capitals, dashes); ElevenLabs bracket tags amplify, never transform;
  stability ≈0.25 for character voices; pick a voice that already contains
  the delivery.
- **Verdict: MISSED · LOW** (tiny-voca is on hold by standing order — this
  is banking, not a gap in current production). Action: re-fold per STRATS
  transplant #24, filed for the next narrator moment.

### F-27 — Surface-specificity of refusal rates absent (LD §5 discounts vendor prose but carries no surface data)
- STRATS **S26**: the same model refuses at wildly different rates per
  surface (OVERT: DALL·E 3 web 51.7% benign refusal vs API 18.5%); a
  published permissiveness ranking exists for routing decisions.
- **Verdict: MISSED · LOW** (our generator is fixed; binds future routing,
  not today's fires). Action: re-fold per STRATS transplant #18.

### F-28 — Seedance genre dialogue syntax variants absent (LD §1.6 names Veo variants only)
- REPORT §3a: KreatorFlow's genre workflow puts lines in `{braces}` with
  (tone) tags; EasyVid puts the spoken line **last** or following
  instructions get spoken; Atlas/Dawnwood use quotes — syntax varies by
  wrapper even within Seedance.
- **Verdict: MISSED · LOW** (vendor-scoped; stays hypothesis-only on our
  tool per STRATS' honest negatives). Action: annotate packet §1.6.

### F-29 — No formal sound-layer spec for shows/bumpers (LD transplant #6, line 469, covers MV vehicles)
- STRATS **S13**: sound as a layered spec — dialogue / SFX tied to visible
  action / ambient bed in concrete source nouns, mix priority stated,
  no-music closer. STRATS confirms our ambient-bed half; the formal
  show/bumper spec is new.
- **Verdict: REFINED · LOW.** Action: re-fold per STRATS transplant #23.

### F-30 — Multi-shot single generations framed as "the art-film and MV wing's tool" (LD §1.5, line 183)
- **Older claim:** multi-shot single generations exist but are the art/MV
  wing's tool; serial factories run per-shot fires.
- **Newer research:** REPORT §1e/§5b — published *genre* workflows use
  timed multi-cut single generations for fruit drama itself (Atlas's full
  15 s wedding prompt: five timed hard-cut shots; KreatorFlow timed beats).
  These are vendor reconstructions, not factory disclosures, so LD's
  per-shot factory read (INFERRED from artifacts) is not overturned — but
  the clean wing/ factory split is too tidy.
- **Verdict: REFINED · LOW.** Action: annotate packet §1.5 (per-shot stays
  the factory default; multi-cut singles are a published genre-workflow
  option, not an art-wing-only tool). LD's "NOT transplanted" stance on
  multi-shot as serial default stands.

### F-31 — Secondary sweep: GAPS G7's Camp B note (writing-loop-20261127/GAPS.md, lines ~290–306)
- **Older claim:** Camp B (one speaker per clip) "is a generation fallback
  for a failed take, not the script's unit grammar" — flagged there as an
  unreconciled conflict with the Exchange Rule.
- **Newer research:** STRATS **S11/S18** + REPORT §3b — the published
  dialogue consensus is one line per clip, one speaker per clip where
  possible, ≤2 speakers / ≤4 lines per generation (Dawnwood). That backs
  Camp B as the *generation* default exactly as GAPS states it; the
  script-stage exchange question is a writing-grammar matter the prompting
  research does not address, so there is no conflict to flag.
- **Verdict: CONFIRMED · LOW.** Action: none — leave; the reconciliation
  GAPS asks for is a template edit, already in the parent's hands.
- **Rest of the secondary sweep:** ANGLES.md and DA4.md contain **no
  prompting-method claims to flag** — ANGLES' prompting-adjacent hits are
  story devices (charge-sheet recaps, pictured wishes), DA4's are annex
  bookkeeping (its one refusal-learning mention, F7, concerns evidence
  tags on study devices, not generation method).

---

## STILL STANDING — confirmed by the new research, no change needed

1. **§1.1 production shape** (assets first → one clip per shot/setup →
   short behaviour prompt → voices/captions/score in post). Confirmed by
   REPORT §1d/§5b and STRATS' confirmed-practice list (stills-first is
   unanimous in the fruit tutorials).
2. **§5 headline negative — no factory publishes prompts, tools, or
   workflow.** Confirmed again (REPORT §5a; STRATS headline verdict 1).
   The one claimed exception (Hollywood Record's Fruit Paternity Court
   strawberry prompt) is single-source, internally date-inconsistent
   (2024 vs 2026), and uncorroborated — LD's "DeadSun is the only creator
   with a verbatim published prompt *and a stated method*" survives,
   because the claimant has no stated method.
3. **Dialogue budget** (§1.6 route 1; transplant #13: ~12–15 words per
   8 s; ~13–15 words per 10 s unit). STRATS S11 verdict: CONFIRMS. REPORT
   §3b's envelopes bracket ours (Kling tested ceilings are higher; fruit
   practice is far lower at 2–7 words/line) — ours is the conservative
   drama point inside every published range.
4. **"No background music" + named positive ambient bed** (§1.7;
   transplant #6). Confirmed: REPORT §3d (serial consensus keeps music
   out of the generation; KreatorFlow/Atlas in-generation music is the
   one-shot exception), STRATS S13 confirms the positive half.
5. **Transplant #1 — named permanent asset registry** (§2 gap #1).
   Confirmed by REPORT §2a (Kling Elements persistence, character bibles,
   same images in the same order every time).
6. **Transplant #4 — one verbatim LOOK LINE + hex palette per world.**
   Confirmed by REPORT §2a (verbatim appearance blocks; "keep style words
   identical across shots"; PixVerse vocabulary-locking).
7. **Transplant #5's core — state carried in prompt text.** Confirmed by
   REPORT §2a (Dawnwood: expression/state is directed per cut, never taken
   from the sheet). F-14 extends it inward; the core stands.
8. **Transplant #8 — prop sheets for plot-critical props.** Confirmed by
   REPORT §2a (InVideo case: 11 reference images covering 4 characters +
   1 prop across 164 generations).
9. **Transplant #10 — costume tokens for non-principals.** STRATS S22
   verdict: CONFIRMS costume-token + verbatim cast-sheet practice.
10. **Transplant #11 — register/voice as a cited asset.** Confirmed in
    direction by REPORT §2a (Kling Elements bind a voice; Flow Characters
    bind voice to the saved asset).
11. **Transplant #12 — two-speed spend.** Confirmed by REPORT §1d/§5b
    (Hook Studio's costed episode: stills 11 credits vs clips 96–229;
    "fix it in the still").
12. **§2 cohesion #5 — chaining is a real but minority factory practice,
    not a factory law.** Not contradicted: REPORT §2a (Higgsfield
    chain-shots trick) and STRATS S17 both treat chaining as one technique
    among several. F-07 refines only our side's anchor rule.
13. **§2 cohesion #6 — seed reuse is the weakest leg.** The new research
    is silent on seeds; the claim stands unaddressed, house measurement
    governs.
14. **§1.6 route 2 — the burned karaoke caption layer as the comprehension
    system.** Confirmed canonical: STRATS' confirmed-practice list
    (Whisper word timestamps → per-word JSON → ASS highlight → libass
    burn-in is the published pipeline, identical to ours).
15. **§1.4 schools 2 and 3** (reference-led/text-silent; hybrid registry).
    Confirmed by REPORT §2a's convergent "don't re-describe" rule and the
    Elements/Ingredients literature. Only school 1's *verbose* form is
    contested (F-01).
16. **House doctrines the new research checked and left standing:**
    transliteration and cosplay framing have **no published evidence**
    either way (STRATS headline verdict 3) — LD never claimed published
    backing for them, and STRATS confirms they stand on house telemetry
    alone, exactly as LD's evidence discipline would require. Likewise
    our 89%-vs-37% description-only telemetry remains unmatched in print
    (STRATS honest negatives) — LD's refusal to pool eras is not
    contradicted by anything the new research found.

---

*End of flag pass. No skill, template, or research packet was edited by
this run — this report is the only file written.*
