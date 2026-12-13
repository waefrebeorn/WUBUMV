# Study: "Make a Realistic AI Commercial Without Wasting Credits" — @adilinthewildtempo on Higgsfield

Date: 2026-11-17 · Source: Telegram msg 594 link · Study type: single-article method extraction + platform context + WuBu fit

## 0. What was reachable (honesty note)

The article page was fetched in full via browser.open (246 lines of extracted text, crawled 2026-11-16). The extracted body is dominated by **PROMPT 3** of the piece — the complete, verbatim production prompt for the commercial's exterior/car/cat/packshot/bench block, covering the full 0–25.00s timeline. The article's prose intro and Prompts 1–2 (presumably the interiors block and the reference/asset build) were **not present in the extracted text** — the page extraction begins mid-document at "PROMPT 3". So: the method below is extracted from the one complete production prompt the page exposes, plus Higgsfield's own platform documentation and independent coverage for the credit model. Everything drawn from the prompt itself is **evidenced**; anything about the missing sections is marked **inferred** and kept minimal.

The commercial itself: a 25-second photoreal spot for a product tube branded **WYT**, slogan "make it bright" (lowercase, corrected in-prompt). Story: a man leaves his house, finds his car dirty, rolls up his sleeves; time-cut — the same car, now clean white, arrives at an office street; a black cat crosses; he says one line ("No way."); a chase; a studio packshot; a final locked-off bench shot where the same cat is now white. One hero, one car, one cat, one spoken line, no music.

## 1. The method, as evidenced by Prompt 3

The article's core artifact is not advice prose — it is a **complete pre-production document written as a single generation prompt**. The credit-saving logic is structural: decide everything before generating, so the expensive video generation is spent once, on a fully specified target, instead of being spent discovering what the spot should be.

### 1.1 One generation, ten shots, timed to the hundredth of a second

The prompt specifies the entire 25s spot as ten shots with exact time boundaries (0–2.96s, 2.96–5.16s, 5.16–6.92s, 6.92–8.37s, … 20.29–25.00s), hard cuts at the boundaries, shot size, camera position, and whether the camera is locked, held, dollying, or sliding. This matches Higgsfield Cinema Studio 4.0's capability envelope (clips up to 30s, up to 50 references per generation — see §3). The whole commercial is planned as a single timeline, not as clips to be discovered in the edit.

### 1.2 References are assigned narrow jobs, with a written priority order

Six numbered references, each scoped:

- @Image 2 — house exterior: geometry/materials/palette only; "Reference people and movable objects do not define Hero or the car."
- @Image 5 — office street: "LOCATION AND GEOMETRY ONLY… not a first frame or composition keyframe"; explicitly does NOT define the bench location used later.
- @Image 6 — hero exterior look: identity from the PORTRAIT panel at every distance; poses/backdrop/lighting of the reference are NOT inherited.
- @Image 3 / @Image 4 — the same car in before/after states, declared chronological states of ONE vehicle.
- @Image 1 — the product tube, used ONLY for the packshot; cap closed throughout.

Then a **REFERENCE PRIORITY** section resolves conflicts in advance: inputs define only their assigned appearance/geometry; the timeline defines camera and action; the car is left-hand drive in both states and "this cockpit layout takes priority over any opposite-side controls in a reference"; the corrected slogan "takes priority over reference lettering." Conflicts that would normally burn a re-roll are adjudicated in the prompt, before generation.

### 1.3 An acting task, not a pose list

Before the shot list, the hero gets a Stanislavski-style block: SCENE DIRECTION ("Keep this good morning going"), MOTIVE, GOAL, OBSTACLE, TACTIC, plus an "unspoken intention" (refuse the omen permission to spoil his good day). Each shot then describes behavior as intention unfolding ("Let each discovery change his next action"), with micro-direction against posing ("without a pause to pose in the doorway"). The one line of dialogue is specified exactly once, with delivery ("slight knowing SMIRK… sustain 'way'; the humor belongs to his conviction, not surprise").

### 1.4 Every shot ends with an END STATE

Each of the ten shots closes with an explicit END STATE paragraph: positions, orientations, distances (the four-meter hero/cat separation is restated numerically), door latched or not, sleeves rolled or not, eyeline directions in screen terms (DOWN-and-screen-RIGHT etc.). The next shot's opening is written as the continuation of the previous end state (Shot 5 begins "in the FINAL PHASE OF HIS EXIT" that Shot 4's end state set up). Continuity is a written contract inside the prompt, not a hope.

### 1.5 The expensive events are never generated

The two state changes — dirty gray car → clean white car, black cat → white cat — happen **offscreen, across cuts**: "Its washing is omitted"; "Its capture and color change occur offscreen across the packshot." The model is never asked to perform the transformation itself, which is exactly the class of generation most likely to fail and be re-rolled. The packshot doubles as the curtain behind which the cat's change happens.

### 1.6 Global audio and negative-space discipline

A closing AUDIO section: no music anywhere; only natural scene sounds (itemized per event); the cat is vocally silent; no narration, extra dialogue, subtitles, or watermarks. Throughout: one hero, one car, one cat — "no additional people, animals or vehicles"; license plates blank; no invented badges or lettering; white surfaces "retain texture without glow." Failure modes are pre-banned by name.

### 1.7 A closing invariants recap

The prompt ends with HOLD FOR THE FULL TIMELINE: same hero/car/cat at every distance; both chronological state pairs preserved; rolled-sleeve continuity; the four-meter encounter geometry; which shots have physical camera travel and which are locked off; "Maintain the ten distinct views and their end states through 25.00s." The non-negotiables are restated once more at the end of a very long prompt, where instruction-following is weakest.

### 1.8 Text is specified like a QC gate

The packshot (Shot 9) is the only place with on-screen text, and it is handled like our wordmark law: exact strings ("WYT" uppercase; "make it bright" all lowercase), fixed in screen space during the camera move, product held static, one small lateral slider move, and the final 0.70s held still "so the product and slogan read clearly." The corrected slogan is declared to override any lettering visible in the reference image — a text fix made in the prompt instead of by regenerating the reference.

## 2. What "without wasting credits" means here (evidenced + platform context)

Evidenced from the prompt itself:

1. **Pre-decide everything.** Timeline to 0.01s, end states, priority rules, banned elements — the generation is an execution step, not an exploration step.
2. **Build references once, assign them roles, reuse them across the whole spot.** Identity/geometry/product are separated so no reference has to be re-made because it was asked to do two jobs.
3. **Fix errors by declaration, not regeneration.** Wrong slogan in the reference? A priority sentence corrects it. Wrong-side steering wheel in a reference? A priority sentence overrides it.
4. **Never generate the impossible shot.** Transformations happen across cuts.
5. **One spoken line, no music, itemized natural sound** — the audio surface is as pre-decided as the picture, so no generation is wasted on an unusable soundtrack.

Platform context (from Higgsfield's own docs and independent coverage, see SOURCES.md):

- Higgsfield is **not a model**; it is a studio/aggregator putting many third-party video and image models (Seedance 2.x/2.5, Kling 3.0, Veo 3.1, Sora 2, Wan, Hailuo, Grok; Nano Banana, GPT Image, Soul, Flux for stills) behind **one account and one credit balance**, with its own workflow layers on top (Cinema Studio, Cast/Soul Cast actors, Elements asset system, Marketing Studio).
- **Credit model:** every generation is priced by model × duration × resolution, and the exact cost is shown on the Generate button before you commit. Every completed generation is charged, **including takes you discard**. Indicative rates (Oct–Nov 2026 coverage): stills are nearly free (Soul 2.0 image ≈0.12 credits; Nano Banana Pro ≈2); a 5s 720p video clip runs ~7 credits (Kling 3.0) to ~40 (Veo 3.1 4s); Cinema Studio ≈70 credits for a 10s 720p clip with native audio. Plans: Starter ~$15–19/mo (200–270 credits), Plus ~$39–59 (1,000–1,200), Ultra ~$99–129 (3,000). Subscription credits do not roll over.
- Higgsfield's own guidance (via its Cinema Studio materials) is that a usable clip typically takes **three to five generations** — which is precisely the waste this article's front-loaded prompt is designed to compress.
- The house method is corroborated by coverage of Higgsfield's own headphone commercial: pre-production first, characters and locations locked as stills before any video ("images are cheap, videos are expensive — spend time creating better reference images before spending credits on video generations"), script + locked assets converted into model prompts (there, via a Claude skill), controlled attempts harvested by an editor.

**Inferred** (marked as such): the article's missing Prompts 1–2 most likely cover the interior block and/or the reference-asset build in the same format, and the intro most likely frames the three prompts as the complete recipe. The WYT spot's total credit spend is not stated in the reachable text; do not cite a number for it. (An independent creator's comparable 30s Higgsfield spot — different article, silma.app — cost ~918 credits ≈ $45 across eight video renders; that is context for the economics, not this article's figure.)

## 3. Fit for WuBu

Our discipline is already strict: volleys planned to the second before firing, explicit video allowance in every brief, QC gates that reject cheap, a 429/budget exhaustion treated as a hard stop. Much of this article is a mirror of what we do. The value is in the specific prompt-architecture devices we do **not** currently use.

### 3.1 Already practiced (no action)

- **Plan to the second before firing.** Our scene plans are timed from measured music; prompts carry a full 10 seconds of specified action per take. Same doctrine as §1.1, adapted to 10s units instead of one 25s generation.
- **Role-scoped reference stacks.** CHAR panels anchor identity every unit, PEAK panels gate the key frame, combined two-character panels anchor two-handers — the same separation of identity/world jobs as their @Image assignments.
- **Last-frame → first-frame chaining (Strong Reference, SR1–SR4).** Our version of their continuity contract — but see the ADOPT item below: theirs is *written inside the prompt* as end states, ours is primarily an image-conditioning rule.
- **Offscreen substitution.** The BAD-WORD rule (fast-cut to montage for exactly the bad span) and world-swap-at-the-joint as spice are cousins of their offscreen-transformation discipline.
- **Exact-string text law.** Our wordmark rule (glyph-spelled "~ WuBu ~", one refire on drift, second drift = no ship) is the same instinct as their packshot text spec.
- **Pre-flight budget check.** Higgsfield shows the cost on the button; our equivalent — an explicit video allowance count stated in every production brief — already exists.

### 3.2 ADOPT (new, concrete, cheap)

1. **END STATE line in every unit prompt.** Add a closing "END STATE:" sentence to each unit's prompt — positions, orientation, eyelines, held props, wardrobe state — and have the next unit's prompt open by quoting it as its start state. This upgrades Strong Reference from an image rule to a written contract the generator itself reads, and gives GATE_LOG a text artifact to check the joint against. Zero cost; pure prompt template change.
2. **REFERENCE PRIORITY block in multi-reference prompts.** When a unit fires with 2+ references (CHAR + PEAK + world), append a short priority section: which reference owns identity, which owns geometry, which owns wardrobe — and explicit overrides for known reference defects ("the corrected wordmark takes priority over lettering in the reference"). Adjudicating conflicts in-prompt is cheaper than a refire.
3. **Name offscreen transformation as a design rule.** Any change of state (costume, color, damage, day→night, object before/after) is designed as a cut-across, never a generated morph, unless the morph IS the named event of the slot. We do this ad hoc; naming it in the brief template stops coordinators from spending calls asking models to perform transformations.

### 3.3 BANK (real, but needs a home or a format first)

4. **ACTING TASK block (direction / motive / goal / obstacle / tactic / unspoken intention).** A compact subtext block for dialogue units in the shows — the performer plays an intention across the unit instead of hitting posed beats. Directly relevant to the standing problem of dialogue that reads as fragments; test on one E3 room script before adopting into the writers-room pass order.
5. **HOLD recap for long prompts.** A closing invariants paragraph restating the non-negotiables (identities, states, eyelines, locked cameras) at the end of any prompt long enough for instruction decay. Our unit prompts are shorter than this 25s monster, so the need is smaller — bank for multi-shot or reference-heavy prompts.
6. **Packshot hold-for-read discipline.** Product/wordmark held static, one small camera move, final ~0.7s frozen for legibility, graphics fixed in screen space during the move. Liftable for end-cards, title cards, and any future spot/ bumper with a product-like hero object — as a *post/compositing* pattern for us (see §3.4), not an in-generation one.
7. **Correction-by-priority for reference images.** When a reference *image* (not a take) contains a small defect — garbled lettering, wrong-side detail — state the correction in the prompt with priority language instead of refiring the image. Note the boundary: this applies to references feeding a generation; the wordmark hard gate on finished takes is unchanged.
8. **Spot format itself.** A 25s single-story commercial with one line of dialogue, one product, one transformation gag (dirty→clean across a cut) and a held packshot ending is a clean, producible format shape for any future WuBuTV spot/bumper work — one want, one joke, product last, hold to read.

### 3.4 IGNORE / does not transfer

- **Platform mechanics.** Higgsfield's credit table, per-model pricing, Generate-button cost display, Cinema Studio's 30s/50-reference envelope, and its plan/unlimited windows are a different platform and a different generator. Our budget unit is the generation call under a hard-stop rule, not a credit balance; nothing to import.
- **One-generation multi-shot generation.** A single 25s generation with internal hard cuts at specified timestamps exceeds our generator's unit shape (10s units, volleys). The *shot-list discipline* transfers (§3.2.1); the single-call format does not.
- **In-generation typography for finals.** They specify exact packshot text inside the generation and correct reference lettering by declaration. Our standing law keeps text as a post layer (generated in-clip text garbles; kinetic type/graphics are assembly work). Their packshot works as a *reference* for hold-and-read timing only.
- **Native in-pass audio as a deliverable.** The spot's sound (one lip-synced line, itemized natural sound, no music) is generated in the same pass. For music videos our law is absolute (song is master; clip audio muted). For show dialogue our takes do use generated speech — but our ear-test failures came from exactly this surface, so nothing here relaxes the ear-test gate.

## 4. Verdict

**ADOPT-PARTIAL.** The article is a worked example of front-loaded prompt architecture, and three of its devices — the written END STATE per shot, the REFERENCE PRIORITY block, and offscreen transformation as a named rule — are concrete, zero-cost upgrades to our existing prompt template and Strong Reference practice. The acting-task block and packshot hold discipline are banked for the E3 rooms and spot formats. The platform's credit economics and single-generation format do not transfer to our generator and are ignored. Nothing here weakens any standing gate; the article's whole thesis — spend the thinking before the generation — is our budget doctrine stated from the other side of a different platform.
