# API and Forms — full extraction from video-api-mastery + visual-mv-forms

Source files, read in full 2026-12-04:
- `~/workspace/custom-skills/video-api-mastery/SKILL.md` (measured behavior of WuBu's `media.generate_video` / `media.generate_image` tools; built 2026-11-06 from the video-api lab battery: 2 generated reference images + 3 generated videos, every claim frame-probed)
- `~/workspace/custom-skills/visual-mv-forms/SKILL.md` (visual forms for MV slots that are not mouth-sung takes; built 2026-11-06)

Evidence of record for the API measurements: `~/workspace/wubutv-network/musicvideo/video-api-lab/VIDEO_API_AUDIT.md`, `IMAGE_REF_PLAYBOOK.md`, `TEST_LOG.md` (harness `measure.py` kept alongside). Where the skill and a lab file disagree, the lab file wins — it is the measurement, the skill is the distillation. The API skill governs HOW the generator behaves; it does not govern what ships — sync, QC gates, edit rules, and hard stops live in the Slopcannon skill, which governs wherever the two overlap. The forms skill is the decision layer for non-singing slots; governing rules for sync, QC, and delivery remain Slopcannon's, and where anything in the forms skill seems to conflict with Slopcannon, Slopcannon governs.

---

## 1. Generation tool behavior — what actually works

### The one law of image refs

**An image input is a strong conditioner, not a frame source.** The output is always a fresh generation. Composition, character design, props, and style carry over measurably (pixel MAE 43–52 against the conditioning ref vs ≈111 cross-control), but no output frame is ever pixel-identical to a ref (MAE never near 0), and exact hues can drift. Plan for "same scene, re-rendered"; verify every take with the usual QC gates; never promise frame-exactness. Anyone (a plan, a worker, a past note) claiming the generator "animates the image", "starts exactly on this frame", "chains from the last take", or "will be silent" — check the claim against this file first. Vendor "first frame" language overstates exactness: partner docs promise a clip "starts exactly on your picture"; the measured law (conditioner, not frame source — MAE 43, never pixel-identical, lock dissolving by ~0.75 s) is the correct one. Discount "exactly" and "fixes" in vendor prose accordingly.

### Tool contract — inputs and parameters

- Inputs are an ordered list of `{kind: text}` and `{kind: image}` entries (image = local still-image path); optional `name`, `output_dir`, `resume_from_snapshot_id`. Interleaving text/image is expressive and carries meaning.
- **Numeric parameters: none.** No duration, aspect, fps, or seed fields exist. Duration and aspect are steered in prompt text — and work (see below).
- **Audio input does not exist.** No audio entry kind, no audio file parameter, no word-timing or lip-sync parameter.
- **Video input is not supported** (no video-to-video).
- All outputs are 24 fps h264.
- Failures in the lab battery: none — 5/5 calls (2 images, 3 videos) succeeded first try, no refusals, no retries. Prompt lengths were short (45–80 words of video text); long-prompt behavior is **untested**.

### Duration steering (measured)

- "exactly 5 seconds" in text → **5.000 s** exactly (test V-01).
- No duration text → **10.000 s** default (V-02/V-03).
- Only 5 s and 10 s are measured points. ~10 s is the default clip length, not a ceiling on what text can request — but every other duration is unmapped.
- Cross-vendor context: durations quantize to small vendor sets everywhere (Veo 4/6/8 s; Kling 5/10 s pre-v3; Hailuo 6/10 s; Runway 5/10 s; Seedance 2–12 s). Our measured {5, 10} fits the pattern. Probe 7/8/12 s before planning on them.

### Aspect steering (measured)

- **Text beats image:** "vertical 9:16 portrait" over a 3:2 landscape ref → **720×1280** (V-01).
- No aspect text + no image → **1280×720 (16:9)** default (V-02).
- No aspect text + images attached → output **adopts the images' aspect** (3:2 → 1152×768) (V-03). This is confirmed by vendor consensus too (Seedance "adaptive", MiniMax same): unstated aspect follows the input images.
- **Always state aspect in text.** For the one-16:9-master rule this is mandatory, not hygiene: an unstated aspect follows the attached images, and a ref at the wrong aspect also degrades the first-frame lock. Generate or choose refs at master aspect, and still write the aspect line on every call.

### Output audio reality (measured)

- Output audio is always synthesized AAC, always present.
- Quoted speech is synthesized verbatim (V-01: the exact line, whisper p=0.994).
- With NO audio instruction the outcome is a lottery: invented spoken line + louder bed (V-02, mean −19.8 dB) vs near-quiet ambient (V-03, mean −32.4 dB). Never silence by default; never predictable.
- Unprompted audio is a lottery (invented dialogue vs near-silence under identical no-instruction conditions). Never plan a take around its generated audio, in either direction: do not count on speech, do not count on quiet.
- Generated audio is muted in assembly — always. It is never a soundtrack or timing source (Slopcannon rule).
- No flagship model anywhere takes audio input — ours is industry-normal.

### Image-ref doctrine — what carries, in strength order

1. **Character identity carries strongest.** Species, colour, ears, scarf, chest light, signature prop persisted across a complete scene change (room → pier) in V-03 — and even *overrode drift in the second ref* (the image model had given RefB disc ears; the video came back with cat ears, leaning on the stronger/first ref).
2. **Composition and layout** carry when output aspect matches ref aspect: V-03 frame 0 was a near-replica of RefA (MAE 43.17; colour probes within ~2 points on every channel).
3. **Prop singularity comes from the image, not the words:** text-only V-02 multiplied "one giant key" into key-rings and a small key; image-conditioned takes kept exactly one.
4. **Exact hue does NOT reliably carry.** RefA's magenta walls (26.28% probe) came back purple in V-01 (magenta probe 0.11%, purple bucket 13.2%). Identity and layout held; colour values drifted. Never QC-pass or QC-fail a take on hue alone without checking whether the drift class is this one.
5. **Text alone cannot reproduce a reference scene.** The same words with no image produced a different, busier room and a different cat face (V-02). Words describe a concept; an image pins a design.
6. Cross-vendor confirmation: identity carries strongest, fine details (freckles, logos) drift.

### The recipes (full versions in IMAGE_REF_PLAYBOOK.md §i–vi)

- **First-frame lock:** framing text → image → action text. Lands a near-replica open **only if the ref is at the target aspect**; a conflicting aspect demand forces a recomposition (V-01: MAE 82.51, zoomed, re-posed). The lock holds ~0.5 s before motion/transformation begins (V-03 probes: signature intact at 0.5 s, dissolving by 0.75 s) — a hook frame and a clean cut point, not a held tableau.
- **Image-in-image motion (2026-11-24, measured in production — MV-30/31/32 fix waves, MV-33):** once a good still exists, keep it as the image and prompt the motion as image-in-image — "make this image move" plus the direction of motion, short, positive-only, no negative phrasing. The rejected alternative is the panning photo: a still treated as a backdrop to pan across reads as a photograph, not a shot. The still is the scene; the words only say how it comes alive. Corollary law (Slopcannon governs the gate): stills are INPUT only, never output footage — a still never ships as a take.
- **Character anchor:** the character's clearest full-design image goes **first**; still restate the invariant traits in every text entry. One strong anchor image early beats trait lists. Default anchor SET (2026-11-27): 3–4 separate angle images per character — frontal first, then profile, back/detail — not a composite panel sheet (see §3 below for the full rule and its three exceptions).
- **Face scale + drift repair (2026-11-27 fold):** for identity-critical shots, the face is ≥20% of frame height — below that, no reference discipline holds the identity, whatever the vehicle says. Drift is repaired in the MASTER ASSET SET, never by chaining off the latest variant: a drifted take is a dead end, not a new anchor. This composes with last-frame chaining rather than contradicting it — the chain carries the WORLD from take to take, while identity always re-anchors to the master set. (Chaining is also the published fix for continuity, which is exactly the house STRONG REFERENCE rule, confirmed.)
- **Two-image journey:** interleave framing text → image 1 → transition text naming image 2 → image 2 → arrival text. Measured shape: **start-anchor → ~0.5 s morph at 0.5–1.0 s → an invented middle scene in neither ref → ~9 of 10 s in the second image's world**, landing on a recomposed version of image 2 (MAE 51.85 — the end anchor is the *least* exact in the chain). Use for location-change / transformation / travel bridges. NOT a storyboard of equal beats and NOT a crossfade: for timed panels, generate one clip per panel and cut in assembly.
- **End-frame / target-frame:** the target picture goes **last**, introduced by destination language ("ends at the second image"). Expect a recomposed landing (the lighthouse gained a house; the cat re-centred). If the exact frame must appear verbatim, lay the still in during editing — the generator will not reproduce it.
- **Generate-the-ref-first pipeline (the standard WuBu route):**
  1. Design the ref for measurability — bold shapes, one signature prop, distinctive palette — via `media.generate_image` into the project dir; log md5 + snapshot_id.
  2. **Read the ref back before using it** — RefB itself arrived with drifted ears; a bad ref poisons every downstream take. Re-generate or accept-and-note.
  3. Feed it to video ordered per the recipe above; text carries duration, aspect, action, any quoted speech.
  4. Probe the output (ffprobe + frame 0/mid/late extraction + probe/MAE comparison) before the take enters a volley.
  5. Mute generated audio in assembly — always.

### Anchor-still-per-character playbook (2026-09-26, still governing)

Lock identity first with a reference image, then animate — extract a canonical anchor still per character from an accepted piece and pass it on every new generation, keep the full text description alongside it, chain snapshots for direct sequels, and keep detail-tile QC. The 2026-09-26 A/B (text-only vs reference frame, same character, new setting) found cross-clip identity clearly favored the image reference; the 2026-11-06 lab measured *why and how much* (MAE 43–52 vs ≈111) and added the limits: recognizably the same character, never pixel-identical; per-take face/prop QC remains necessary. This is the measured confirmation of the consistency playbook in `~/workspace/wubutv-network/CONSISTENCY_RESEARCH.md`.

### Snapshot resume / chaining — one hop measured

`resume_from_snapshot_id` chaining was previously listed UNTESTED; Slopcannon records probe P1 (2026-11-13) as measured: one text entry on the prior snapshot continued the scene, frame-0 MAE 45.24 against the resumed ending, same base snapshot id with a new suffix. So one-hop resume carries scene/context at conditioner strength (consistent with the one law — a continuation, never a frame source). What remains unproven is MULTI-HOP chaining: vendor documentation (Luma) says each hop inherits a single frame and drift accumulates — chained extension is lossy, each hop inherits a single frame and drift accumulates; assume multi-hop chains compound drift until a two-hop probe lands.

### Failure modes (measured or directly implied)

- **Hue drift under conditioning** — magenta → purple while layout and identity held (V-01). Expect it; don't chase it with rerolls unless the hue itself is a gate (e.g. wordmark colour — Slopcannon QC governs).
- **Recomposition under aspect conflict** — demanding 9:16 against a 3:2 ref rebuilt the scene (zoom, added tail, redrawn feet, smaller re-posed key). Match ref aspect to target aspect instead.
- **Prop multiplication in text-only mode** — "one giant key" became several (V-02). If a prop must be singular, condition with an image.
- **Invented speech / unpredictable levels** — see audio doctrine above.
- **End-anchor softness** — the destination frame is recomposed more than the start frame (MAE 51.85 vs 43.17). Cut on the landing in assembly rather than expecting a hold.
- **Ref poisoning** — drift generated INTO a ref (RefB's ears) propagates or gets silently "corrected" toward the stronger ref; either way, read refs back before use (pipeline step 2).

### UNTESTED — fenced, unproven, do not build workflow on these

Everything here is schema-plausible or externally documented but **not measured on WuBu's tool**. A plan may name one only as an experiment with a fallback, never as a load-bearing step.

1. **Multi-hop snapshot chaining** — one hop measured (above); multi-hop unproven, assume compounding drift.
2. **Style-only transfer.** Style demonstrably carried along with everything else in V-01/V-03, but no test isolated style (a style exemplar of an *unrelated* subject). Conditioning appears to be whole-image, so expect subject leakage. One-call follow-up: attach an unrelated-subject style ref, write the new subject explicitly, probe for leakage (playbook §iii).
3. **More than 2 images in one call.** Untested entirely. The 2-image behavior (front-loaded morph, destination-dominant) gives no license to extrapolate to 3+.
4. **Also untested** (audit §8): image-after-text vs image-before-text ordering for a *single* image (V-01 was image-first); long prompts; photoreal subjects; human identity refs; negative prompts; any duration other than 5 s / 10 s. Each is a one-call follow-up on the lab's probe harness.
5. **Quotes-vs-colon dialogue syntax and the subtitle-garble question (2026-11-27 fold).** Published evidence: Veo burns GARBLED SUBTITLES into up to ~40% of dialogue scenes, and Google's own guides conflict on the dialogue syntax (quotes on one surface, colon-no-quotes on another) — so the syntax choice may itself steer the garble. Our quoted speech arrives verbatim (V-01), but subtitle burn-in on dialogue takes has never been probed here. PROBE (one call): the same dialogue scene fired in quoted form and in colon form, read for burned-in text and garble. Until it lands: SUBTITLE-GARBLE is a named check on every dialogue take's QC read — a take with legible invented subtitle text is a reject class (Slopcannon G2 governs), and garble sightings are ledgered against the syntax the vehicle used.

### Refusal surfaces — general law (2026-11-27 fold; OVERT, NeurIPS 2025; Scenario's published permissiveness testing)

- **A refusal rate is a property of the SURFACE, never of the model.** OVERT measured DALL·E 3 refusing 51.7% of benign prompts on the web surface vs 18.5% through the API — and 88.0% vs 7.5% in the privacy category. Never generalize a rate measured on one surface (or one wrapper) to another; our own telemetry is surface-specific to this tool by construction, which is why it outranks every published rate.
- **Permissiveness ranking, for future routing only** (our generator is fixed; this is context, not a route): Gemini strictest on brands/characters; GPT Image strict on real people; Recraft most lenient for copyright characters and real people; Flux 2 lighter. On the video side, MiniMax H3 is the published fallback when Kling V3 blocks, and Seedance 2.5 reads more permissive than Kling V3 for playful / stylized material.

### Seeds and reproducibility

Seeds are best-effort even where they exist (OpenAI: determinism "not guaranteed"; Sarvam measured no variation reduction). Our tool has no seed field: never design an A/B that assumes a reroll holds the sampler fixed — every comparison here is a fresh draw, and one-call differences are anecdotes until replicated. Reproducibility = saved refs + snapshot resume only.

### Frames vs reference images (cross-vendor)

Frames and reference images are mutually exclusive on Veo 3.1, Kling v3 and Seedance (documented identically by three vendors' gateway references): when frame images are set, reference images are dropped or ignored. Our tool has no role fields, but any future 3+ image call must first prove every image is actually read — our doctrine never mixes more than 2 images, so exposure is limited.

### Hosted pipelines rewrite prompts

Hosted pipelines commonly rewrite your prompt before generation (Veo `enhancePrompt` default-on, MiniMax `prompt_optimizer`, Wan `prompt_extend`) and a rewriter can invent storyboard-contradicting details. Our contract shows no toggle; quoted speech arriving verbatim (V-01, p=0.994) is evidence against aggressive rewriting on the speech path only.

### I2V motion suppression (single peer-reviewed source, marked, not a rule)

Choi et al., KAIST, CVPR — one peer-reviewed paired test: image-conditioned generation is more static than text-only; Wan 2.1 dynamic degree dropped 18.6% vs T2V at equal quality, because high-frequency detail in the conditioning image locks the sampling trajectory early. Low-pass filtering the input raised dynamic degree monotonically. For our tool this is the model-side explanation of the first-frame lock dissolving and of static-take failures — and it names a candidate reroll axis we have not measured: soften the ref (downscale/upscale or light blur) when a take comes back too static. Test queued; not yet house law.

---

## 2. Prompting craft — how prompts are written for takes

### The meta-rule

**Vendor prompting guides are mutually contradictory** (M Studio's side-by-side compilation of the official guides: Kling wants a dedicated negative field, Runway Gen-4 supports no negative phrasing at all, Veo wants an audio line that does nothing elsewhere). Any prompting tip found online is vendor-scoped until measured here. Our generator's underlying model is unnamed, so only CROSS-VENDOR CONSENSUS imports as rules; single-vendor claims stay hypotheses until measured on our tool.

### Describe motion, not the image

Runway, Seedance, Kling converge: **describe motion, not the image** — restating what the conditioning image already shows costs motion. Tension with our identity-restatement habit is real and unresolved — the compressed-vs-full vehicle test is the arbiter (Slopcannon governs vehicle shape meanwhile). Prompt simplicity + one-variable iteration (Runway) matches our one-axis-per-reroll law: change one thing per reroll.

### Requirement load and length budgets

- **Requirement load, not word count, kills adherence** (PixVerse's tested guide; Kling's documented budgets: T2V 60–100 words, I2V 15–40 words of motion/camera only). First sentence carries the most control. The 15–25-word optimum figure circulating in practitioner guides is folklore-grade.
- LENGTH BUDGETS + TAIL-LOSS (2026-11-27 fold — Segmind, Dawnwood, Sora 2 guide): the budgets converge across vendors — Kling T2V 60–100 words, I2V 20–40 words of motion only; Seedance's sweet spot is 2–3 sentences; ≤7 beats per generation. The tail of a long vehicle is where adherence dies first: the key line or the hit is NEVER placed on the last beat — if the payload matters, it sits mid-vehicle with beats to spare after it.
- Image-in-image motion prompts (measured in production): "make this image move" plus the direction of motion, short, positive-only, no negative phrasing.

### Negation — the weakest exclusion mechanism, and per-model negatives

- **In-prose negation is the weakest exclusion mechanism** (Prompt Architects' support matrix; Runway: negative phrasing "not supported and may produce unpredictable or even opposite results"; Google: the word *people* in "no people" can be read as an inclusion). Our prohibition footer is in-prose negation — load-bearing by OUR measurement (MV-14 G2), contested by theirs. The three-arm footer A/B in the source report settles it; until then the footer stands (Slopcannon governs).
- **Negatives are PER-MODEL — there is no portable negative list** (2026-11-27 fold). SDXL has a real negative field (keep it short and targeted); FLUX.2 supports NO negative prompts at all — exclusions ride as a short plain "no …" inside the positive text; Midjourney takes `--no`. The standing trap: NEVER copy a photoreal negative list into a 3D-genre prompt — the standard photoreal list negatives the genre's own positives ("3d render, cgi", "plastic skin", "oversaturated", "cartoon"), so the exclusion block quietly bans the look the vehicle is asking for.
- **Negatives diverge per model — video edition (cine styles fold, 2026-11-27):** Runway: NO negative mechanism — rewrite the exclusion positively. Veo: the main prompt describes the absence scenically; the separate API negative field takes bare nouns only. Kling ≤2.6: a separate negative field works and is aimed at STABILITY, not content — the verbatim tested block (Artlist): "no camera drift, no handheld movement, no sudden zooms, no facial warping, no changing facial features, no flicker, no motion blur". Seedance 2.5: negatives reportedly bite only on subtitles / audio. Kling 3.0's negative-field behaviour is UNVERIFIED — no official guidance found; do not assume the ≤2.6 behaviour.
- **Kling image API quirk** (single vendor, documented): its `negative_prompt` silently does nothing in image-to-image mode. Whether our image tool shares that shape is untested — every exclusion written into a ref-conditioned image call may be inert; exclusions are proven only in text-only image calls until the A/B lands.

### Formula order is the only documented weighting (cine styles fold)

The published formulas disagree on order, and order is what a model reads as priority:
- Veo 3.1 = [Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance] (camera-first)
- Kling = subject + action + scene + camera + lighting + mood (subject-first)
- Seedance 2.0 = subject + action → camera → sound → transitions
- Seedance 2.5 = [reference declaration] + [one-line summary] + [timeline] + [global tail]
- Runway Gen-4 = motion ONLY over the input image, positive phrasing only

Porting a prompt between dialects without re-ordering is a named failure class. This fold governs how a shot card is RENDERED when a vehicle is written in a model's dialect, and sharpens cross-vendor consensus; it does not override anything measured on our tool.

### Dialogue grammar is model-specific

- Veo: the line in quotes, with `SFX:` and `Ambient noise:` as separate labelled lines (on the Gemini API, quoted lines; on Vertex, colon-after-speaker).
- Kling 3.0: `[Character: name, tone]: "line"`, the ACTION written before the line, and `Immediately,` as the turn separator between speakers.
- Our tool synthesizes quoted speech verbatim (V-01) — these grammars matter when a vehicle is deliberately written in a named dialect, and for reading foreign prompt corpora correctly. Production stakes are low: generated audio is dropped in assembly regardless.

### Role sentences — our role system

- **Per-image ROLE sentences are a documented pattern** (MiniMax H3: "Image 1: mood; Image 2: character"; Kling/Runway use @tokens; Veo is the counterexample — no per-image syntax). Our interleaved entries can carry role sentences today at zero cost. **ADOPTED as the portable import (2026-11-27): our tool has no role fields and no @tokens, so the role sentence IS our role system — Slopcannon's vehicle template now requires one role sentence per image entry, one job per image, logged in take telemetry.** Still unmeasured here.
- **Role sentences carry NEGATIVE boundaries, and the binding never changes mid-production** (2026-11-27 fold — Elser, Segmind). A role sentence states not only the image's job but what must NOT transfer from it: "@Image2 defines the environment; do not transfer its character." And the sameness rule: the same image keeps the same role, the same slot order, and the same wording across an entire production — re-binding a familiar image to a new job in a later vehicle is a drift source, not a convenience.
- **Role statements, fullest published form** (Seedance 2.5 role template): a reference declaration can split the jobs by CHANNEL — "@Image 1 defines <subject>'s <appearance/clothing/material>. @Video 1 defines <motion/camera/pacing>. @Audio 1 defines <voice>." Our role sentences already do appearance; when a vehicle carries a motion or voice reference, name its channel job the same way.

### Extension / continuation prompts

**Extension prompts name the constants BEFORE the new action** (cine fold): a continuation vehicle first restates what does not change (world, wardrobe, light, positions), then the new action. This is the prompt-text half of the STRONG REFERENCE rule; the image half is unchanged.

### Fabricated syntax — rejected

- Hailuo bracket syntax — FENCED, reference only: `[Push in]`, `[Pan left, Pedestal up]` — up to 3 simultaneous bracketed commands; sequential brackets = sequential moves. Documented ONLY for Hailuo 02 / 2.3 / Director, NOT H3, and not our tool. The one place syntax genuinely outperforms prose; do not port brackets into our vehicles.
- Fabricated flags — REJECTED: `--cfg`, `--camera` and similar parameter flags circulating in aggregator guides appear in NO official guide; never write them. Kling `(term:1.3)` weighting: SINGLE-SOURCE (Versely), absent from every official guide, contradicted by MinionArts — NOT adopted, do not use.
- Multi-shot single generations — KNOWN, NOT ADOPTED: Seedance/Kling take `Shot 1:/Shot 2:` labels (Kling ≤6 shots) and Veo takes `[00:00-00:02]` timestamps. Our production shape stays one clip per shot: the labels are recorded so foreign corpora read correctly, not as a route.
- GAPS (honest, from the cine report): no published prompt guide or verbatim style block exists for NEWS BROADCAST or TELENOVELA looks — any block for those is inference, never present one as sourced. The soap-opera recipe in the report is synthesis from video breakdowns, not creators' prompts.

### Transliteration prompting (2026-11-24, measured in production — MV-33, MV-34)

Sung lines in prompt text are written phonetically, as performed, not as spelled — the generator performs what it can pronounce, and orthography that fights the performance costs takes. A line refused in standard spelling landed when carried by transliteration only (MV-33); a transliterated hook ("Jensun's back") was performed back in true wording (MV-34). The true lyric sheet stays the sole QC/ASR/caption authority — transliteration lives only inside prompt text, and every fire's respelling is ledgered so its effect is measurable (Slopcannon governs).

### Published prompt corpus — mining sources (registered 2026-11-27)

Verbatim genre prompt sources, registered as MINING SOURCES for future builds — raw material to steal craft from, NOT rules: nothing here is house law until a fold or a measurement promotes it. Registered, not downloaded; the corpus itself is never copied into the skill. (Context: no named factory publishes its own prompts — everything below is a vendor, studio, or tutorial reconstruction.)

- **Frutti.ai Prompt Book 2026** — https://frutti.ai/ai-video-prompt-book-2026.pdf — 698 free prompts, 78 characters, 16 format packs. The largest single mining source; its house rule (one subject / one conflict / one action / one payoff in the last frame) is already folded into Slopcannon as BP-6.
- **KreatorFlow** — https://kreatorflow.ai/guides/ai-fruit-drama-video — three full Seedance fruit prompts with the @handle workflow; dialogue in {braces} with (tone) tags.
- **MakeViral** — https://www.makeviral.ai/templates/ai-fruit-story — complete published prompts (2,978 and 2,791 chars) including the verbatim safety closing block the genre runs: adults only, modest clothes, original characters, no brands / logos / readable text, "hugs only, no kisses".
- **Atlas Cloud** — https://www.atlascloud.ai/blog/tips/ai-fruit-drama — a full 15s wedding-episode prompt plus API notes; source of the outfit-repeated-next-to-name rule (Slopcannon BP-7).
- **Dawnwood template** — https://dawnwood.ai/guides/seedance-2-0-prompt-guide/ — a vertical-drama studio's full Seedance production template plus its fix table (anti-clone line, expression-from-cut-direction, voice-stops-dead, silent-scene line — folded into Slopcannon BP-1/BP-2).
- **Rushilo workflow** — https://rushilo.com/blog/make-ai-animal-fruit-story-videos — a 9-step fruit-story production workflow with a worked character prompt: 4-angle sheet, character bible, 2–7-word lines, ~20 lines per 29s, ≤6s clips, behavioural prompts over camera jargon (r/aitubers creator).

---

## 3. Likeness and character consistency — every method tried, what worked, what failed

### The default: separate angle images, NOT panel sheets (correction 2026-11-27)

**The consistency unit is 3–4 SEPARATE angle images per character, frontal first** (Kling Elements: one frontal + up to 3–4 more; Vinc's cross-vendor synthesis: three is the common ceiling, Kling allows four). NOT equivalent to a composite panel sheet on any vendor's account. **CORRECTION (2026-11-27, learn-deeply): the panel-sheet vs separate-angles A/B this bullet used to queue is SUPERSEDED by the literature verdict — do not wait for the measurement. Separate angle images REPLACE composite panel sheets as the default identity reference: 3–4 separate images per character, frontal first, each carrying one job. Composite panel sheets are retained as QC reference — a sheet you check a cast against, not the image you condition with — EXCEPT in the three cases where a sheet stays a PRIMARY reference (REFINEMENT, brainrot-prompting 2026-11-27, S6 — Luma, InVideo, GenMagic, Razi):**
- (a) the tool accepts effectively ONE identity image, so the sheet is the only way to carry several angles through a single slot;
- (b) the sheet is that model's TESTED input class — the input shape its consistency was actually measured on;
- (c) cast RELATIVE SCALE and style unity must be baked into one image, because separate files cannot carry how large one character stands next to another.

Outside those three cases the separate-angles default holds. Wherever a sheet IS fed, sheet discipline applies: ≤6–8 views, identical lighting, neutral expressions, no text or labels on the sheet, and the ORIGINAL PHOTO fed alongside it (Slopcannon, S2) — a sheet re-renders the person, and conditioning on the re-render alone compounds drift. The mechanism is documented (Higgsfield's sheet discipline): multiple faces on one sheet confuse the model's lock and the hero drifts scene by scene; where a panel must be fed at all, exactly one face stays on it (Slopcannon carries the sheet face rule). This reverses the msg-864 panel-sheet practice as the default; panels already built stay in service as QC reference and likeness sheets under the face rule, and as primary references inside the three S6 cases above.

### What the measurements say about identity

- Character identity is the strongest-carrying signal in image conditioning (strength order #1, §1): species, colour, ears, scarf, chest light, signature prop persisted across a complete scene change (room → pier) in V-03.
- The first/stronger ref wins conflicts: V-03's video overrode drift in the second ref (RefB's disc ears) and came back with cat ears, leaning on the stronger/first ref. So the character's clearest full-design image goes FIRST.
- Still restate the invariant traits in every text entry, even with an anchor image. One strong anchor image early beats trait lists.
- Text alone cannot reproduce a design: the same words with no image produced a different cat face (V-02).
- Recognizably the same character, never pixel-identical — per-take face/prop QC remains necessary on every take.
- Face scale rule: for identity-critical shots, the face is ≥20% of frame height — below that, no reference discipline holds the identity, whatever the vehicle says.
- Drift repair rule: repair drift in the MASTER ASSET SET, never by chaining off the latest variant. A drifted take is a dead end, not a new anchor. The chain carries the WORLD; identity always re-anchors to the master set.
- Role binding stability: the same image keeps the same role, the same slot order, and the same wording across an entire production — re-binding a familiar image to a new job in a later vehicle is a drift source, not a convenience.
- Anchor-still playbook (2026-09-26): extract a canonical anchor still per character from an accepted piece, pass it on every new generation, keep the full text description alongside it, chain snapshots for direct sequels, keep detail-tile QC. The 2026-09-26 A/B (text-only vs reference frame, same character, new setting) clearly favored the image reference for cross-clip identity.

### Photoreal-likeness conditioning refusals (MV-34, measured 2026-11-24) — the big failure and the route that worked

- The compact recipe — approved stack still as first frame + description paragraph — went **0/6 refused at the output checkpoint** on undisguised photoreal Huang stills, including an empty-office scene with no person in frame: **the conditioning image itself is implicated, not scene content.**
- The route that landed the build (**10/10 KEEP**) was **description-only T2V**: no conditioning image at all, identity carried by costume-shorthand text (the black leather jacket IS the silhouette).
- **Decision rule: conditioning route is an empirical per-figure choice, pilot-tested on one fire — never assumed.**
- On the description-only class the refusals move to the INPUT checkpoint and ride in the prompt TEXT. What refused:
  - a proper-name hook quoted 2+ times in one vehicle,
  - intensifier / escalation language ("erupts", "burst open", "TWICE… louder… BIGGER"),
  - maximal crowd staging (cheering crowds, phones raised, hero stride through a parting crowd).
- What landed: plain verbs, solo staging, and transliterated hook repeats.
- Full doctrine: Slopcannon, MV-34 AMENDMENT.

### Panel-sheet conditioning failure (MV-33, from the standing record)

Panel-sheet conditioning went 0-for-4 in MV-33 while description-only landed in MV-34 — a refusing route is reclassed, never re-fired unchanged. (Recorded in the parent context / MEMORY; the skill's own panel-sheet correction above is the general rule this case fed.)

### Ref poisoning

Drift generated INTO a ref (RefB arrived with disc ears instead of cat ears) propagates into downstream takes or gets silently "corrected" toward the stronger ref. Either way: read every ref back before using it (generate-the-ref-first pipeline step 2). Re-generate or accept-and-note.

---

## 4. Visual forms catalog — every named form, when used, which sections each covers

Origin: built 2026-11-06 from the user's order: "music videos are not just singing, they can be visuals and words flying on screen next to the generated stuff and graphics — this is the way." Full detail lives in `~/workspace/wubutv-network/musicvideo/visual-forms/VISUAL_FORMS_TAXONOMY.md` (29 KB, per-form specs) and `KINETIC_TYPE_PLAYBOOK.md`; the skill condenses them to decision grade.

### When the forms skill applies

- Planning any MV section that is structural (pace floor hit), rap/bridge-fast (~1 s/line), instrumental, a hook/chant/mantra, a list/count lyric, a duet hand-off, or coverage over KEEP footage whose singer is wrong or off-camera.
- Choosing the sanctioned coverage for a slot instead of forcing another generation pull (Slopcannon structural-slot rule: once structural, the slot leaves the generation queue and gets an assembly treatment — the forms skill IS the treatment menu).
- Designing the type / graphics / accent layers of any MV, including over singing sections (Family A4 / Move 3 HIGHLIGHT is the default lyrical type treatment).

### Governing rules inherited from Slopcannon (non-negotiable)

1. **Song is tempo gospel.** `track.mp3` untouched is the sole master audio and sole timing authority. Every cut, word, flash, and graphic lands on a measured song time — word onsets from `SONG_WORDS.json` / `LYRIC_TIMELINE.md`, beats from the measured beat grid. Nothing syncs to a take's generated audio.
2. **Text is an assembly layer, never generated.** Generated clips carry zero text/logos (Slopcannon gate G2). All words, titles, HUD, and graphics are placed in post (ASS / PNG overlays / code render). A form needing text inside the generated picture is disqualified; restage it so the text lives in post.
3. **One 16:9 master.** 1280×720 (or 1920×1080 plate), 24 fps. No 9:16, no chat copy.
4. **Per-word warping does NOT apply to visual forms.** That law governs singing takes (with swing keyframes and bad-word montage cuts — Slopcannon WORD-SYNC). Visual forms are the sanctioned coverage where singing is impossible. A visual-form slot gets a QC row flagged **"not a mouth-sung slot"**, caption/graphic timing sourced from song times.
5. **Motion while words play.** No frozen frame during sung words — the graphic layer must itself move (drift/pulse counts only if pixels actually change) while words are sounding.
6. **Frame-audit loop.** Extract frames at word/beat onsets from the *rendered master*, verify, fix, re-render. QC on the master itself, never on the plan alone.
7. **Bad-word rule bridge:** when a singing take messes up a word, Slopcannon orders a fast cut to montage for exactly that span and back at the next good word. The montage material for those cuts comes from this skill's families (C1 first, then F/E plates).

### Stack architecture (organizing principle)

From the @Mnilax stack pattern: **one dedicated tool per layer beats one monolithic generator.** The generator is ONE layer (performance/world footage) — not the pipeline. Type, graphics, effects, audio-reactive picture, assembly, and optimization each get their own tool, with the song grid as the shared contract. When a layer feels weak, fix that layer's tool — never just write a bigger prompt to the generator.

### The 3-layer composition model

Every visual-form section is built and audited as three layers (GRAPHICS_OVERLAY_NOTES.md):

1. **Picture layer** — generated takes (placed/warped per Slopcannon for singing; form footage for visual slots), or plates/stills.
2. **Type layer** — kinetic type from `tools/kinetic_ass.py`, one .ass per section, preset chosen per section energy.
3. **Graphic accent layer** — palette bar today; extends to shapes, counters, HUD ticks (ASS `\p1` drawing), particle bursts, and code-rendered scenes composited between layers 1 and 2.

Assembly order: place picture → generate type .ass from SONG_WORDS.json with the section's preset map → burn → onset-frame audit → fix → re-render → gate the master as usual.

### The 9 families (decision-grade)

Difficulty: 1 = scriptable today · 2 = half-day reusable build · 3 = new tooling/craft per use. Full specs: taxonomy file.

- **A — Kinetic typography (words AS the picture).** A1 full-screen lyric type over a plate · A2 word-fly beside footage (onset = the move's *landing*; start 150–300 ms early) · A3 moving typographic poster (intros, titles, hook branding) · A4 karaoke-highlight promoted to design (full line stays; only the highlight moves). Producer: post ASS via `kinetic_ass.py`. Difficulty 1–2.
- **B — Audio-reactive visualizers.** B1 waveform/spectrum/frequency bars rendered by ffmpeg (`showwaves`/`showspectrum`/`showfreqs`/`showcqt`) from `track.mp3` itself — sync is intrinsic. B2 beat-reactive graphic accents keyed to a *measured* beat map (accent peak ON the beat frame). Difficulty 1–2. (Compression note: `showwaves mode=cline` runs ≈6.6 Mbps at 720p — prefer `mode=line`, thin strips, or CRF 28; see H/optimization.)
- **C — Montage & collage.** C1 beat-matched montage (proven: MV-5 v3 bridge — cuts on the beat/word frame, 1–2 f early is the pro feel; exact frame counts `round(span*24)`) · C2 collage/mixed-media composite (forgives style drift a clean cut exposes) · C3 split-screen & PiP (solves duet hand-offs the generator can't do mid-clip; panel emphasis swaps on the singer-change frame). Difficulty 1–3.
- **D — Graphic systems.** D1 shapes/diagrams that *act* (a counter hits 7 ON the word "seven", never after) · D2 HUD/UI overlays in post (viewfinder, ON AIR, name straps, the `~ WuBu ~` bug is this family). Producer: ASS `\p1` + type, PNG overlays. Difficulty 1–2.
- **E — Stills in motion.** E1 stop-motion/paper-cutout (stepped 8–12 fps judder built in POST — never ask the video model for stop-motion, it will smooth it; steps quantize to the beat grid) · E2 abstract/loopable plates (the bed under A/B/D) · E3 animated cover/poster plate (first frame rhymes with last — banger test). Difficulty 1–3.
- **F — Performance without singing.** F1 dance/movement (the move's *hit* lands on the beat) · F2 environment journey (camera through worlds; chain clips in post, transitions on section boundaries) · F3 object/product hero shots (motif object performs; its action completes ON the word that names it). Producer: the generator, staged for energy not lip-sync. Difficulty 1–2. Image-input note: for how a supplied still actually behaves in OUR generator (conditioner, not literal frame 0), the video-api-mastery skill governs — external platforms' first/last-frame pinning is documented there as NOT verified on WuBu's tool.
- **G — CODE-RENDERED GRAPHICS ★ (deterministic, frame-exact).** G1 code-rendered motion scenes (a render function of time, `renderAt(t)`: cards, posters, HUD worlds, diagram/count scenes) · G2 code kinetic type (GSAP-class springs/overshoot/stagger ASS cannot express) · G3 code 3D accents (the same motif object every return — a model file doesn't drift). Beat-locking is arithmetic, not luck; a fix is a code edit + re-render. Weakness is the mirror of the generator's: it renders design, not life. The banger MV mixes both. **PROOF GATE (binding): no plan may promise a Family G scene until its renderer has passed a 10-second proof render on this VM, frame-audited; until then plan an ASS/PNG fallback (Families A/D) that ships if the proof fails.** Feasibility as checked 2026-11-06: ffmpeg 8.1.2 ✅, `kinetic_ass.py` + proof ✅, faster-whisper ✅ in-house, Node v24 present ✅ (plausible, not installed); **Blender 4.5.15 LTS MEASURED 2026-11-06** (installed `~/workspace/tools/blender/`): Cycles CPU PROVEN (palette still 21.3 s @640×360/16spp; 24f keyframed anim ~23.5 s/frame → 1.000 s mp4) — short 3D accents, turntables and storyboard stills are viable, 720p ≈ 1–2 min/frame so no long 3D sequences; EEVEE BLOCKED (no libEGL on this VM); Grease Pencil API present but GP rendering unverified (same GL abort). Full record: `visual-forms/BLENDER_FEASIBILITY.md`. Remotion / HyperFrames / GSAP / Three.js / ComfyUI ⚠️ UNVERIFIED on this VM. Difficulty 3 today.
- **H — Effects, procedural & background layers** (plugs, not standalone forms). H1 dedicated particle-effects layer (burst apex ON the beat; never prompt "add sparkles" into footage) · H2 procedural texture/noise backgrounds (palette-exact, identical across sections — ffmpeg sources available today) · H3 purposeful background crowd motion (crowd state changes on beats) · H4 **optimization as a named final step** — CRF/preset per content type, size sanity, md5 + ffprobe of the delivered file; happens AFTER the gate passes, and any re-encode that changes frame count or duration voids the gate. Difficulty 1–3.
- **I — Countdown / listicle.** A simple steady base carried by a graphics layer: persistent overlay character/bug + progress counter ("4/10") + consistent per-item framing. The counter increments ON the word/beat naming the next item, never between items. Native fit for list-shaped WuBu lore (THE COUNT, the roster, the channel grid). Difficulty 1 (ASS/PNG) – 3 (code cards).

### Two form-adjacent additions (2026-11-13, taste research) — seam devices, not new families

- **THE POSE-CUT** (nu_vogue_art — pose-as-cut). At each 10 s boundary the subject strikes a new held editorial pose while the world changes around the pose; the cut hides in the pose change, and continuity is carried by the body, not the set. Pairs with F (performance) and C (montage); the pose is written into the vehicle as a silhouette sentence (see the Slopcannon LOOK BLOCK).
- **LIGHT-SHIFT SECTION CHANGE** (SoundBoost). One set held across sections; the section change is carried by light and colour, not location — e.g. 42 scenes in ONE house, blue present / golden memory. The plan's section colour map names the shift per section (verse cool, chorus warm, bridge colour-shift); pairs with any family where a set change would spend budget the light can carry.

### Six named forms (2026-11-15, lilypad + deep-research studies) — named forms riding the families above

Sources: `research_notes/lilypads/kurupuri0-20261115/report.md`, `research_notes/lilypads/surreailist-20261115/report.md`, `research_notes/lilypads/taketo-muroi-20261115/report.md`, `research_notes/esoteric-ai-video-attention-20261115-0838/report.md`.

- **THE LOOPHOLE** (Kurupuri / The LoopHole Project). A portal-chain transition grammar taken from the collaborative film's four-beat rule — Fall, Threat, Run, Jump: a clip opens with an arrival (a character falls or drops in from above into a new world), meets one threat or transformation, runs, and exits by jumping through a clearly visible hole, portal, or passage into the next world. The joint between clips is a designed event rather than a matched frame, so takes built with the standard entry state (arrival-from-above) and exit state (exit-through-portal) become interchangeable links — any take can follow any take. In a 10 s bumper the exit jumps back toward the opening fall, closing the loop. Rides C1/F2; the Slopcannon CONTINUITY METHOD carries the working rule.
- **THE KEYHOLE** (surreailist). The loop as trailer, not film: each bumper is framed — in the scene plan, in one line — as a keyhole glimpse of a larger unseen film, "fleeting projections onto a wall, glimpses through a keyhole of a much larger, often darker cinematic universe." The slot names the unseen film it belongs to and shows only the projection on the wall; the pull comes from the implied rest of the room. A series of bumpers from the same unseen film accumulates into a mythology without any of them explaining it — and the films behind the keyholes never have to exist. A framing discipline for bumper/atom work, not a footage technique.
- **THE FOG SEAM** (surreailist). Loop closure by ambient tableau: build the loop around ONE cyclical ambient mover — fog, rain, breathing, candle flicker — and keep everything else still or near-still. The loop closes because the scene never finishes happening, so there is nothing to reset at the seam and no seam engineering is needed. This is the dread register: it suits a bumper or an instrumental/bridge slot, where the tableau IS moving from frame 0 (motion-law compliant) yet loopable by construction. Not for sung slots — WuBu's motion law still governs those.
- **THE GAG-TRANSFORMATION** (Kurupuri). A transformation slot timed like a manzai joke, from a former comedy writer's practice: a mundane setup held just long enough to read as normal, then the turn, then the morph as the punchline — the cut lands on the transformation's peak, not its settle. It is the timing shape for transformation events specifically (normal → wrong → transformed), distinct from a slot that starts already transformed, which is a state rather than a gag. Rides F/C1 footage; the Slopcannon Stage 3 event gate and Stage 5 timing read carry the working rules.
- **THE LIQUID WALL** (Taketo Muroi). The glitch peak-frame: a visually complete photoreal scene — a straight photograph of an ordinary place, coherent perspective, light and shadow, and NO glitch vocabulary anywhere in the prompt (no datamosh, pixel noise, RGB split: textural brokenness is filed as a broken image and kills the effect) — in which exactly ONE load-bearing boundary fails with liquid physics: a wall rippling like water, a floor carrying a meniscus, a door sagging like wet cloth, a tabletop whose reflections break like a pond's surface. Everything else obeys reality — hard edges, correct gravity, correct shadows. The failure sits on a contact line: the failing surface touches something solid the eye trusts (it meets the floor, stands behind the subject, crosses the frame's horizon/third), so the disagreement between the two physics happens where the eye checks first. The subject stays solid — rigid form, correct contact, shadow right — as the viewer's verification anchor; if the subject is also wrong, there is nothing to verify against and the freeze never happens. The liquid state is present AT frame 0: the slot opens on the glitch frame, and motion is the boundary continuing its slow liquid behaviour or settling toward solid — never open solid and melt later (that is a transformation reveal, the gag-transformation's shape, a different effect). One boundary per frame: not multi-wrongness surrealism, not glitch styling. Test: a fresh viewer describes a normal photo first, then names the wrongness — the beat between the two is the freeze. Reject stills where the wrongness reads as texture, where more than one thing is wrong, or where the failing boundary touches nothing solid. Rides E plates and F footage wherever a slot needs a peak frame; the Slopcannon Stage 3 event options name it as an event class.
- **THE VERIFICATION FREEZE** (Taketo Muroi — timing companion to THE LIQUID WALL). When a glitch peak-frame lands, hold it a beat longer than the cut rhythm wants, so the viewer's stalled recognition — "recognition falters and freezes" — completes before the next image arrives. Cutting away too fast wastes the freeze; the stall IS the impact frame. Reconciled with the motion law: the freeze is a deliberate 6–12f suspension INSIDE motion — at the end of a moving take or within a moving span — never a dead-still opening and never a take opener; a halted-photo start remains a QC fail. Flag it in the plan when used.

### Slot → form decision table

| Slot situation | First choice | Fallback |
|---|---|---|
| Line too fast to generate sung (pace floor) | A1/A4 type over E2 plate, or C1 montage | A2 over F1 |
| Rap/bridge alternation ~1 s/line | C1 montage (proven MV-5 v3) | A4 over C1 |
| Instrumental / intro / outro | B1 visualizer, F2 journey, E3 cover plate | D2 HUD frame |
| Hook = chant / mantra / counted list | A1 SLAM type, D1 counter, F3 hero object | G1 code scene |
| Chorus escalation | F1 dance + B2 beat accents | C1 montage, wider |
| Verse listing places/things | F2 journey + A2 word-fly | C2 collage |
| Duet hand-off | C3 split-screen | C1 alternating montage |
| Lore/system lyric (count, roster, viewer) | D1/D2 graphics + type | G1/G3 code render |
| List / countdown lyric or segment | I1 countdown (counter + overlay) | D1 + A1 |
| Chorus punctuation / magic / celebration | H1 particle layer over F1/C1 | B2 beat accents |
| Plate under type, style must not drift | H2 procedural background | E2 generated plate |
| Lived-in world behind hero shot | H3 crowd layer | F2 journey plate |
| Whole track, no cast | F2 + A1/A2 (journey + type) | B1 full visualizer cut |
| Hero type moment (title, peak chorus) | G2 code type (if proof gate passed) | A1 ASS SLAM/CASCADE |
| Bumper / loop atom, dread or surreal register | THE KEYHOLE framing + THE FOG SEAM loop | THE LOOPHOLE chain |
| Transformation as the slot's event | THE GAG-TRANSFORMATION timing over F/C1 footage | unresolved morph held to the cut |

### The 5 kinetic house moves (summary — full numbers in §5)

Implemented in `visual-forms/tools/kinetic_ass.py` (stdlib python3; input = SONG_WORDS.json-shaped words + preset → .ass for ffmpeg burn). **Stagger is never a constant — it is the song's word-onset grid.** The five moves: 1. **SLAM** (hook hits, downbeats) · 2. **CASCADE** (fast/rap passages) · 3. **HIGHLIGHT** (lyrical default; the only legal form at very fast word rates; Family A4 / Move 3 HIGHLIGHT is the default lyrical type treatment) · 4. **STACK** (lists, building lines) · 5. **ACCENT BAR + beat punctuation**. Honest motion ceiling: libass `\t` is a power curve, not a spring — no true overshoot/elastic physics in ASS; SLAM's settle is a two-segment fake of a back-out. For real springs, escalate to Family G2 code render (proof gate applies); in ASS specs, write the intent ("spring, damping 12") so the code port is mechanical. Proof on disk: `visual-forms/proof/kinetic_proof_16x9.mp4` (10.0 s, 1280×720, 24 fps, md5 `570e4ffdca5077c31feb546483326eed`) — all presets frame-audited at word onsets over real MV-5 footage; the audit caught and fixed two real bugs (bar at frame top; HIGHLIGHT line-bleed/slot drift). Details: `GRAPHICS_OVERLAY_NOTES.md`.

### QC for visual-form slots (every slot, no exceptions)

- QC row exists, flagged "not a mouth-sung slot" where no mouth is claimed.
- Word/beat placement measured on the master: onset frames show the word/graphic landed (not off by >2 frames).
- Motion check: no frozen run ≥24 frames while words play.
- Legibility: full line readable ≥1 beat before exit; contrast checked on extracted frames over the actual footage, not assumed.
- No generated text anywhere: every visible word traces to the post/code layer.

### Pointers

- Full taxonomy (per-form specs, sync rules, feasibility table): `visual-forms/VISUAL_FORMS_TAXONOMY.md`
- Kinetic craft (tool choice, GSAP vocabulary → ASS mapping, fonts): `visual-forms/KINETIC_TYPE_PLAYBOOK.md`
- Tool + proof + overlay notes: `visual-forms/tools/kinetic_ass.py`, `visual-forms/proof/`, `visual-forms/GRAPHICS_OVERLAY_NOTES.md`
- Generator behavior for F-family footage: skill `video-api-mastery`
- Storyboard/animatic production flow + motion rules (one motion per shot, stranger test): `visual-forms/SOURCE_renproton_motion_design_studio.md`
- Critic loop (contact-sheet QC, worst-3 fixes, 8+ bar), state lists / morphing container, springs on one clock: `visual-forms/SOURCE_nicc0_film_crew_stack.md`
- Index of everything: `~/workspace/wubutv-network/musicvideo/MONDO_INDEX.md`

---

## 5. Numbers and thresholds — every measured value, cap, or ratio, verbatim

### Generator measurements (lab battery, 2026-11-06)

- Image conditioning strength: pixel MAE **43–52** against the conditioning ref vs **≈111** cross-control. No output frame ever pixel-identical (MAE never near 0).
- V-03 frame 0 vs RefA: MAE **43.17**; colour probes within ~2 points on every channel.
- V-01 first-frame lock under aspect conflict: MAE **82.51** (zoomed, re-posed).
- Two-image journey end anchor: MAE **51.85** (the end anchor is the least exact in the chain).
- One-hop snapshot resume (probe P1, 2026-11-13): frame-0 MAE **45.24** against the resumed ending.
- Hue drift: RefA magenta walls **26.28%** probe → V-01 magenta probe **0.11%**, purple bucket **13.2%**.
- First-frame lock timing: signature intact at **0.5 s**, dissolving by **0.75 s**.
- Two-image journey timing: ~**0.5 s** morph at **0.5–1.0 s** → invented middle scene → ~**9 of 10 s** in the second image's world.
- Duration: "exactly 5 seconds" → **5.000 s**; no duration text → **10.000 s** default. Only 5 s and 10 s measured.
- Aspect: 9:16 text over 3:2 ref → **720×1280**; default no text/no image → **1280×720 (16:9)**; images' aspect adopted → 3:2 in = **1152×768** out. All outputs **24 fps** h264.
- Quoted speech synthesis: exact line, whisper **p=0.994**.
- Unprompted audio: invented line + bed at mean **−19.8 dB** (V-02) vs near-quiet ambient mean **−32.4 dB** (V-03).
- Lab battery reliability: **5/5** calls succeeded first try, no refusals, no retries. Prompt lengths **45–80 words**; long-prompt behavior untested.
- Volume cap: at most **6 videos per user message**, including videos made by handed-off agents.

### Refusal-surface measurements (OVERT, NeurIPS 2025)

- DALL·E 3 benign-prompt refusal: **51.7%** web surface vs **18.5%** API; privacy category **88.0%** vs **7.5%**.

### I2V motion suppression (Choi et al., KAIST, CVPR)

- Wan 2.1 dynamic degree dropped **18.6%** vs T2V at equal quality.

### Likeness / consistency numbers

- Identity anchor set: **3–4** separate angle images per character, frontal first (Kling allows four; three is the common cross-vendor ceiling).
- Panel sheet discipline (when a sheet is fed at all): **≤6–8 views**, identical lighting, neutral expressions, no text or labels, original photo fed alongside.
- Face scale for identity-critical shots: face **≥20% of frame height**.
- MV-34 photoreal conditioning: **0/6** refused at the output checkpoint; description-only T2V route: **10/10 KEEP**.
- MV-33 panel-sheet conditioning: **0-for-4** (standing record).
- Refusal triggers on description-only class: proper-name hook quoted **2+ times** in one vehicle refused; plain verbs, solo staging, transliterated hook repeats landed.

### Prompt length budgets (cross-vendor convergence)

- Kling T2V: **60–100 words**. Kling I2V: **15–40 words** of motion/camera only (PixVerse tested guide) / **20–40 words** of motion only (2026-11-27 fold).
- Seedance sweet spot: **2–3 sentences**. **≤7 beats** per generation.
- The **15–25-word** optimum figure in practitioner guides is folklore-grade.
- Veo garbled-subtitle burn-in: up to **~40%** of dialogue scenes (published evidence).
- Kling multi-shot labels: **≤6 shots**. Hailuo brackets: up to **3** simultaneous bracketed commands.
- Rushilo workflow numbers: **2–7-word** lines, **~20 lines per 29s**, **≤6s clips**, 4-angle sheet, character bible.
- MakeViral published prompts: **2,978** and **2,791 chars**. Frutti.ai Prompt Book 2026: **698** prompts, **78** characters, **16** format packs.

### Vendor duration quantization sets

- Veo **4/6/8 s**; Kling **5/10 s** pre-v3; Hailuo **6/10 s**; Runway **5/10 s**; Seedance **2–12 s**. Ours measured: **{5, 10}**.

### Visual-forms master and sync numbers

- Master: **1280×720** (or **1920×1080** plate), **24 fps**. No 9:16, no chat copy.
- Visual-form QC: word/graphic placement on the master not off by **>2 frames**; no frozen run **≥24 frames** while words play; full line readable **≥1 beat** before exit.
- A2 word-fly: onset = the move's landing; start **150–300 ms** early.
- C1 montage: cuts on the beat/word frame, **1–2 f early** is the pro feel; exact frame counts `round(span*24)`.
- E1 stop-motion: stepped **8–12 fps** judder built in post; steps quantize to the beat grid.
- B1 compression: `showwaves mode=cline` ≈**6.6 Mbps** at 720p — prefer `mode=line`, thin strips, or **CRF 28**.
- THE VERIFICATION FREEZE: deliberate **6–12f** suspension inside motion.
- THE POSE-CUT: new held pose at each **10 s** boundary.
- LIGHT-SHIFT example: **42 scenes** in ONE house.
- Family G proof gate: renderer must pass a **10-second** proof render on this VM, frame-audited, before any plan may promise a G scene.
- Blender feasibility (measured 2026-11-06, Blender **4.5.15 LTS**, installed `~/workspace/tools/blender/`): Cycles palette still **21.3 s @640×360/16spp**; 24f keyframed anim **~23.5 s/frame** → **1.000 s** mp4; 720p ≈ **1–2 min/frame** (no long 3D sequences); EEVEE blocked (no libEGL); ffmpeg **8.1.2** ✅; Node **v24** present.

### The 5 kinetic house moves — full numbers

Palette: BONE **#F4EEDC** primary · CADMIUM **#FFC61E** active · INK **#141414** outline · accents cycle CADMIUM→VERMILION **#E23A1B**→COBALT **#1B3FD1**→FOREST **#1E4D33** (max **2 primaries + bone + ink** per frame). Font: one display family, bold (proof: Noto Sans Bold **54 pt** at 720p, INK outline **4**). ASS time units: karaoke tags = **centiseconds**, animation tags = **milliseconds** — mixing them runs animation **10× off**. Burn ASS in, never soft-mux (platforms strip styling). Stagger is never a constant — it is the song's word-onset grid.

1. **SLAM** (hook hits, downbeats): word alone, centered lower-third; scale **300%→100%** over **150 ms (≈3.6 f)** — alpha punch **0–60 ms**, settle **60–150 ms**; out-fade **90 ms**. Starts AT the onset (the arrival IS the hit); holds to next onset. **≤1** full SLAM per line.
2. **CASCADE** (fast/rap passages): line builds word by word; each word `\move`s **420 px** into its slot from alternating L/R over **200 ms (≈4.8 f)**, **60 ms** fade head, starting AT its onset; words hold cumulatively to line end.
3. **HIGHLIGHT** (lyrical default; the only legal form at very fast word rates): full line dim (~**60% alpha** BONE) for its whole span (end clamped to the *next* line's onset); active word pops CADMIUM at **112%→100%** over **90 ms (≈2.2 f)**, starting **2 frames** before its onset. (Playbook Move 3 spec; the tool's docstring reads 118% — the frame-audited playbook number governs.)
4. **STACK** (lists, building lines): one word per row, scale **40%→100%** + fade over **130 ms (≈3.1 f)** from onset; row pitch **67.5 px** (1.25 × 54 pt); final word CADMIUM, the rest BONE.
5. **ACCENT BAR + beat punctuation**: `\p1` bar **7 px** tall, width = line width (min **120 px**), slides in **260 px** over **220 ms (≈5.3 f)** from the line's first onset; colour cycles per line. Extensions in the same grammar: beat flash **≤15% alpha** for exactly **2 frames** (never **>3 flashes/sec**), wipe landing on the section downbeat, counter tick exactly ON the naming word. Gotcha: never put `\pos(0,0)` on a `\p1` event that also has `\move` — they fight and the bar renders at frame top (audit fix #1).

Kinetic proof file: `visual-forms/proof/kinetic_proof_16x9.mp4` — **10.0 s, 1280×720, 24 fps**, md5 `570e4ffdca5077c31feb546483326eed`.
