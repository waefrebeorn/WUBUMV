# Reference-Image Identity Adherence — Technical Knobs & Failure Modes

**Scope:** How practitioners actually keep a face identical across AI image and video generation: reference conditioning mechanics, strength/denoise numbers, text-vs-image division of labor, rescue routes when adherence fails, and the special problem of carrying a *real public figure's* likeness through the image→video step.
**Method:** Practitioner sources only — creator guides, workflow write-ups, tool docs written by users, forum-derived roundups. Vendor marketing claims are flagged where used. Claims marked **UNVERIFIED** rest on a single source or a source that admits its numbers are illustrative.
**Date:** 2026-11-22. **Companion file:** the stills-first adherence method note (msg 861 standing law: solve adherence in the image stage, grade the face there, then animate adhered stills) — this file is the knob-level evidence under that method.

---

## 1. Conditioning mechanics: stacks, angles, weights, denoise

### 1.1 Single photo vs multi-photo stack

- **One photo is a weak witness.** A single reference tells the model one angle, one expression, one lighting condition; everything else is hallucinated, and the hallucinations are not stable across shots [Domer, multi-image workflow]. The consensus useful range is **3–6 references**: below three, conditioning is weak; above six, "you are mostly adding bytes, not information" [Domer, practical workflow]. Kling Elements accepts up to 4 images per subject and its own guide suggests front / side / back / detail [Predis, Kling 3.0 guide]. Veo's reference feature takes up to **3 images of a single subject** [Google Cloud docs, via ScreenWeaver].
- **The canonical stack** (repeated independently by RefVid, Domer, OpenArt, Higgsfield): **front head-and-shoulders (sharpest, most evenly lit, goes first) + three-quarter + profile + full-length** for build/wardrobe [RefVid, dev.to tutorial; Domer, multi-image workflow; OpenArt blog]. RefVid's production code caps a Kling element at 1 frontal + 3 extra views; photos beyond four go in as general references rather than being dropped [RefVid, Medium].
- **Order matters.** Kling treats the first image of an element as the frontal view; putting a three-quarter shot in that slot yields a slightly turned face in every clip [RefVid, dev.to]. Seedance's docs add: upload references **in the order characters first appear on screen** [Seedance 2.5 docs, via ScreenWeaver].
- **Each reference carries a different payload** [Domer, multi-image workflow]:
  - Tight face crop, neutral light → facial structure, eye spacing, bone structure (not body/wardrobe)
  - Three-quarter head-and-shoulders → head shape, hairline, expression range
  - Full-body, flat light → height, build, silhouette (not fine facial detail)
  - Profile → nose bridge, jaw, ear placement (prevents "subtly off" head turns)
  - Wardrobe close-up → fabric, texture, color accuracy
  - Kit gaps predict failure locations exactly: no full-body → silhouette drift; no side view → profile drift; no wardrobe close-up → fabric goes generic within 4–5 shots.
- **Never change the set between clips.** "A new haircut photo or a different outfit in clip two is, to the model, a new character. Save the set once and reuse exactly those files" [RefVid, dev.to]. Normalize the set first: crop to subject, match color temperature across images (mixed white balance is the most common source of contradictory references), remove near-duplicates (three near-identical frontals "add no information and dilute the stronger references") [Domer, multi-image workflow].
- **Kit size for series work:** 6–12 images is the "sweet spot for most systems" at project level (the per-call stack is the 3–6 subset above) [Domer, multi-image workflow]. A claimed ~30% drift reduction from a 3-angle pack vs single image is **UNVERIFIED** (single guide, no published test) [AIListPrime guide].
- **Reference quality gates** (convergent across Apatero, LogicBalls, vswp, Higgsfield): face ≥512×512 px in the face region; even/flat light, no dramatic shadows (shadows get read as skin features); neutral-to-mild expression (big expressions bias output toward that expression); no sunglasses/occlusion/filters/beauty mode (the model copies the filter, not the person); original file, not a screenshot or messenger-forwarded copy.

### 1.2 The strength dial, per system

The universal shape: too low → drift; too high → rigidity (stiff expressions, limited pose range, reference background/lighting copied literally) [Domer, multi-image workflow].

**IP-Adapter / FaceID (ComfyUI, stills):**
- General IP-Adapter weight bands: 0.3–0.5 subtle/prompt dominates; 0.5–0.7 balanced default; 0.7–0.9 strong identity lock; 1.0+ "over-baked, washed-out or rigid" [AIImageGenerator guide].
- Face-tuned defaults from a working AI-influencer pipeline: **IPAdapter weight 0.75 (range 0.7–0.85), noise ~0.05, weight type Linear; FaceID weight 0.6 (range 0.6–0.75) stacked on top; combined influence should not exceed ~1.5 total** [Apatero].
- FaceID Plus v2 uses an InsightFace ArcFace embedding (identity vector), which preserves *who* across pose/expression better than whole-image IP-Adapter; FaceID can **average 5+ reference images**, beating single-image methods at high sample counts [AIOFM, PuLID vs InstantID vs FaceID].

**PuLID (FLUX, stills):**
- `pulid_weight` **0.9 for tight lock, 0.7 for expressive flexibility**; inject from step 0 through the end for strongest effect [AIOFM, face-consistency deep-dive]. Replicate build: weight range 0.0–3.0, default first run 1.0, start_at 0 / end_at 1 [iImagined, PuLID-FLUX tutorial].
- The `start_step` knob is an identity-vs-editability trade: start at step 0 = max identity, prompt largely ignored; start at step 4 = more prompt control, identity similarity drops ~5 points [dev.to PuLID guide, citing the model README].

**InstantID (SDXL, stills):** highest raw face similarity of the three adapters (ArcFace cosine ~0.86-class in the paper's benchmark vs PuLID ~0.69, FaceID Plus V2 ~0.62 — paper numbers, treat as relative ordering) — but its 5-landmark ControlNet **locks pose/expression to the reference as a side effect** [AIOFM showdown]. One practitioner's 50-render comparison (self-described as illustrative — **UNVERIFIED** magnitudes, plausible ordering): face similarity LoRA 96 > PuLID 88 > IP-Adapter 81 > InstantID-on-FLUX 75; body consistency is poor for all adapters (35–40) vs trained LoRA (85) [AIOFM deep-dive].

**Midjourney (stills):**
- `--cref` + `--cw` (V6/Niji 6 only): `--cw 100` (default) clones face + hair + outfit; **`--cw 0` clones face only** and lets the prompt redress the character — the standard outfit-change move [HiFiToolkit; Tom's Guide]. On V7, `--oref` + `--ow` (1–1000, default 100) is the equivalent broader subject reference; on V8.x an `--oref` job silently reruns in V7, and Niji 7 supports neither — use `--sref` + a literal written description there [Prompt Architects, checked against MJ docs 2026-08-25].
- Always reference back to the **original source image**, not to a previous generation — chaining generations compounds drift [Tom's Guide].

**img2img denoise (the stills "same person, new scene" dial):**
- **0.10–0.30:** touch-ups only, 95%+ of pixels survive.
- **0.35–0.55: the identity-preserving working range** — facial identity, composition and silhouette hold while texture/style/background change. 0.45 is the commonly cited safe default [EmoteGen; AIOFM denoise guide; InSkillML].
- **0.60–0.75:** composition can move; the model *reinterprets facial features* — this is where a person becomes a relative.
- **0.80–1.00:** effectively text-to-image with a color-palette hint — a new person entirely.
- Corollaries: at low denoise, drop CFG ~1 point (a strong prompt fights the image and over-bakes); keep the same seed as the reference for family resemblance across variants [InSkillML]. Inpainting refinement 0.4–0.5; inpainting replacement 0.7–0.85; a ReActor face-swap second pass runs ~0.4 [AIOFM denoise guide].

**Trained identity (the ceiling):** a LoRA trained on 10–30 varied portraits (angles, expressions, light) beats every zero-shot adapter on face, body and skin-tone consistency [Tecnobits; AIOFM deep-dive]. Hosted equivalent: Higgsfield **Soul ID trains on 20–80 photos** (≥960px, varied angles/expressions, ≥1 full-height, recent), ~3–5 min, and — critically for §4 — the trained character carries into Seedance video as an Element [Higgsfield help center].

### 1.3 Failure modes (named, with causes)

- **Within-clip warping vs cross-shot drift are different failures.** Warping = face bends *inside* one shot (too much motion / hidden facial detail). Drift = stable inside each clip, different person in the next (no shared anchor). Fixes differ; misdiagnosing wastes generations [QuestStudio].
- **Compounding:** video models anchor on the source frame, then each new frame is influenced by previous frames; a slightly wrong cheekbone at frame 20 is a different face by frame 90. The **last second of a clip is almost always the worst** [Domer I2V workflow; GlowShot].
- **Angle gaps:** references that only show frontal → every profile/three-quarter turn is invented [Domer practical workflow; Kling 4 guide].
- **Prompt dilution:** as the prompt grows, identity words compete with action/scenery/style words and lose [Domer practical workflow].
- **Motion pressure:** more movement = more model capacity spent on physics, less on features [Domer practical workflow]. Head turning *away and back* is the single most destructive move [QuestStudio; GlowShot].
- **Style bleed / background bleed:** a stylized or busy-background reference leaks its style and scenery into scenes; a photo reference pulls scenes toward photos (match the reference's style to the target style) [Domer multi-image; BulkImagen]. High identity strength also copies the reference's background and lighting literally [Domer multi-image].
- **Body swap:** adapters hold faces, not bodies — body consistency scores are the worst metric for every reference method (35–40/100 class) without a full-body reference or a LoRA [AIOFM deep-dive]. In face-swap pipelines the symmetric failure is the *identity* holding while body/lighting belong to the target performance [Morphed].
- **Contradictory references:** two photos with different lighting or ages "pull the face in two directions" [Kling 4 guide].
- **Compression/softness:** low-res or heavily denoised references blur exactly the details identity is built from [Domer practical workflow; LogicBalls].

---

## 2. Text identity descriptions × image references

### 2.1 The division of labor (strong practitioner consensus)

- **Reference attached → the image carries identity, the text carries the shot.** "Once you attach references, stop describing the person in the prompt. When the words and the photos disagree, the model blends them, and the blend is exactly the drift you were trying to fix" [RefVid, dev.to + Medium — the claim is backed by their A/B: prompt-only Kling 3.0 runs produced a different person per scene; the same scenes with 4 photos and *zero* appearance words held the face].
- **Re-describing the face is the main failure of the reference-attached regime**; paraphrase creep between shots is the main failure of the text-only regime [ScreenWeaver].
- **Bind by slot, not by name-in-picture.** Models don't know the face is "Mara"; they know an image arrived in a slot. First sentence = binding: slot + short handle + keep-clause: *"The woman in Image 1 (Mara) keeps her face, haircut and grey field jacket exactly as shown."* The keep-clause converts the reference from "inspiration" to "spec." Afterwards, use the handle only — "every adjective you add after the binding is a second opinion about her appearance" [ScreenWeaver, citing Seedance 2.5 docs; labels typed *inside* a character-sheet image are ignored and cause confusion].

### 2.2 What wording still matters with a reference attached

- **A short frozen identity line, pasted verbatim, never retyped or edited mid-project.** Its job is tie-breaking: when the shot is from behind, very wide, or the face is too small for the reference to resolve, the model fills in from *your words instead of its averages* [ScreenWeaver]. Working form is ~10–25 words of stable traits: age range, build, hair, wardrobe anchors, ONE distinguishing mark on a named side ("scar through the left eyebrow" — not three marks; each added mark is dropped in ~¼ of takes and reads as an error) [ScreenWeaver]. NodeTool's shipped descriptor format is identical in spirit: *"a woman in her thirties, pale freckled skin, green eyes, short copper-red hair cut just below the ears, slim build, small silver hoop in the left ear"* — pasted verbatim into every prompt under a "Consistency references:" heading [NodeTool].
- **Only what the reference cannot show:** the back of the jacket, trousers/boots below a chest-up frame, height relative to others, which hand holds the prop, how the character moves, and anything that has *changed* since the reference (wet coat, cut lip) [ScreenWeaver].
- **Wardrobe in concrete nouns and counts:** "two chest pockets" survives; "utilitarian" does not. Describe fabric/weight/sheen ("heavy charcoal wool coat, matte finish, visible weave") rather than "dark coat" [ScreenWeaver; Domer multi-image].
- **An explicit preservation clause in video prompts:** *"Preserve the subject's exact facial features, face shape and proportions in every frame. Do not beautify, do not smooth the skin, do not change age"* [GlowShot]. Runway's own I2V guidance agrees the image sets subject/lighting/style and text should focus on motion [Runway guide, via QuestStudio].
- **Lock-vs-vary discipline:** write the two columns down before generating — lock (face shape, skin tone, eye color, hairstyle, outfit, signature item, age, build) lives in the references + identity line; vary (action, camera, location, lighting mood, line) lives in shot prompts. "Keep them apart and most of the weird stuff stops" [Predis]. A change of *state* (wet hair, second outfit) is a new character: it gets its own reference + descriptor [NodeTool].

### 2.3 Age, ethnicity, nationality as descriptive facts

What the practitioner record actually shows:

- **Age is universally stated as a visible fact in identity lines** — "early 40s," "a woman in her thirties," "42 year old" — because without it, apparent age is one of the first things to wander, and the word "young"/"old" dropped casually into a *shot* prompt shifts apparent age by ~a decade [ScreenWeaver; NodeTool; Tom's Guide]. Stating the age *range* in the frozen line and never in shot text is the documented pattern.
- **Skin tone and ethnicity-coded features are stated the same way** — as visible facts inside the frozen descriptor: media.io's model ComfyUI identity block reads *"…wide-set dark brown eyes, short wavy black bob, small mole below left eye, **warm medium skin**, dark green field jacket"* [media.io ComfyUI guide]. The HackerNoon character-bible method likewise specs the locked layer as concrete visible facts (face shape, eye color stated as never-change negatives — "dark amber, never green, never blue") and bans evocative adjectives: *"a model cannot draw an adjective"* [HackerNoon].
- **Nationality as a word** (e.g. "Italian," "Japanese") appears in practitioner text mainly as shorthand that bundles features; the guides that show their actual working descriptors overwhelmingly decompose it into the visible facts (skin tone, hair, eye shape, bone structure) plus age and build — because the model draws features, not passports. **UNVERIFIED** as a tested comparison: no source found ran an A/B of nationality-word vs decomposed-features. The transferable reading: state ethnicity/origin **and** its visible feature decomposition in the frozen identity line; the origin word anchors the cluster, the features give the model something drawable. In the text-only regime the same block must be denser (30–50 words, pasted word-for-word into every prompt) because text is carrying the whole face [ScreenWeaver].
- **Where the text-only regime tops out:** a careful long description held *clothes and colors* across scenes but the face, age and proportions still drifted — "words are good at things, pictures are good at people" [BulkImagen, side-by-side test]. In text-only mode, expect wardrobe to survive 40 shots and the face not to [ScreenWeaver].

### 2.4 Wording that fights the reference

Ranked by regenerations they cost one working filmmaker [ScreenWeaver]:
- **"beautiful / stunning / handsome"** → pulls the face toward a generic model face. Write nothing; let the reference decide.
- **"young / old / tired-looking"** → shifts apparent age ~a decade. Write the visible cause instead ("dark circles after a sleepless night").
- **Extreme emotion words** ("screaming in rage," "sobbing uncontrollably") → expressions distort facial structure. Write the smaller beat ("jaw tight, eyes wet"); shoot big-emotion shots close to the reference angle, short, and first.
- **"in the style of [artist/film]"** → restyles faces along with everything else. Describe light and color instead.
- **"makeup / glamorous / editorial"** → smooths skin, adds lashes, changes brows. Leave makeup to the reference.
- **Unbound second people** ("her sister," "another woman") → the model clones character 1 into role 2. Bind each person to their own image + sentence + frame position, and keep two characters' wardrobe colors far apart so a face-swap between them is hard to hide [ScreenWeaver].
- **Negation-heavy main prompts and renamed characters:** Kling practitioners advise referencing via @Element instead of describing, calling the subject "the character in the start frame" in action shots, and keeping negation out of the main prompt [Kling 4 guide, citing Kling's official guide + Reddit reports]. "The same character as before" does nothing — the model has no memory of before [ScreenWeaver].

---

## 3. Face rescue routes (what shipped work actually does)

Ordered roughly by where they sit in real pipelines:

1. **Generate many stills, select hard (the primary rescue — fix it in stills).** For a synthetic character: generate **20–40 candidate stills**, pick the few that show the same person from clearly different angles, then a second pass to fill gaps (profile, full body, wardrobe detail) [Domer multi-image]. Build a **keyframe for every shot** from the kit and approve it *before* animating: "Stills are cheap to iterate and easy to compare side by side. Fix identity problems here, not in motion" [Domer multi-image]. Same rule from the video side: "the most controllable approach is often to approve a still for each shot, then use image-to-video" [dev.to, Clara Starling workflow]. QC is comparative: export one frame per shot into a **contact sheet** — drift is obvious at thumbnail size; check eye spacing, jaw angle, hairline, then wardrobe and skin-tone palette; keep a rejection log ("jaw too wide in profile") that tells you which reference to add next [Domer multi-image].
2. **Regenerate rather than rewrite.** Two runs of an identical prompt can differ a lot; if a clip fails randomly (one bad second in a clean take), re-run before touching the prompt — rewriting a fine prompt is how people end with worse results [GlowShot]. Small batches (3–5 variants per shot), review, move on; long unattended batches accumulate drift [Domer multi-image]. QuestStudio's variant ladder: generate subtle → medium → bold motion versions and keep the most stable [QuestStudio].
3. **Reference chaining.** Use a good frame from a landed clip as the anchor for the next attempt/shot [QuestStudio]; maintain an approved-frames library so new shots interpolate from approved neighbors instead of generating from scratch [Domer multi-image].
4. **Face-focused second pass on stills (ADetailer / FaceDetailer).** Detect face (YOLO), crop, re-diffuse the crop at 1024², paste back. Working settings: detection confidence 0.3 (0.2 for profiles), **inpaint denoise 0.35–0.5 (start 0.4)**, mask blur 4–8, padding 32, separate prompt ON — the separate prompt is where you **re-inject the LoRA/identity**, otherwise ADetailer fixes detail but not identity drift [AIOFM, face-fix stack]. Then restoration if the face is genuinely broken: GFPGAN strength 0.5–0.8 (above 0.8 it homogenizes toward an averaged face = new drift), CodeFormer fidelity 0.5–0.7 [AIOFM]. Video equivalent exists: a Temporal Face Detailer tracks faces across frames with a fixed per-track seed and optical-flow smoothing, and can anchor identity to a reference image — naive per-frame detailing flickers [ComfyUI Temporal Face Detailer, comfy.icu].
5. **Face-swap as a repair pass (post-generation, on video).** "Generate the performance first, keep the strongest take, then replace only the unstable identity using a clean reference portrait" — and **lock the motion before repairing the identity**, because regenerating after a swap reintroduces drift. Three granularities: whole-clip (stable pose/visibility), segmented (split around profile turns, occlusions, lighting changes), frame-led (fix a few broken frames, use the repaired frames as anchors for a new short animation) [MagicBoat]. The underlying stack is standardized: InsightFace detection/landmarks + ArcFace identity vector + InSwapper-class generator (inswapper_128 powers Roop/FaceFusion/ReActor) + CodeFormer/GFPGAN blend-restore [Morphed; RunComfy ReActor workflow]. Judge a swap by its hardest second (the turn toward profile), review the whole clip not the first second, and prefer source clips that are near-frontal, steadily lit, unobstructed [GetCreatorLink].
6. **Trim, don't repair.** A warped clip's frames can't be un-generated; the reliable post fix is cutting the bad tail (drift concentrates at the end) [GlowShot]. Segmented editing around a drift point is also the editor-level version of the same move [MagicBoat].

---

## 4. Real public figures through the image→video step

This is where likeness is lost twice: once to the **filters**, once to **video-stage drift**.

### 4.1 The filter layer (documented behavior, Nov 2026)

- **Veo 3.1** refuses input images it reads as a celebrity/likeness — and sometimes AI-made faces too (false positives reported on Google's developer forum) [ReelDouble, citing Google AI forum threads].
- **Sora 2** blocks celebrity likenesses and copyrighted characters; tightened after SAG-AFTRA complaints [ReelDouble, citing No Film School / Tom's Guide].
- **Seedance 2.0/2.5** checks **reference images for real human faces before the render starts** — a model-level check, so every platform running Seedance hits the same wall [ReelDouble, citing ByteDance ModelArk via Apidog + the studio's own render logs]. Context: viral Seedance clips of famous actors in Feb 2026 triggered a Disney cease-and-desist and an Aug 2026 MPA–ByteDance guardrail framework; 2.5 shipped with stronger IP protection [SYNTX, Medium].
- **The filters catch drawn characters too**, in both directions: a flatter, more stylized design gives the filter less to mistake for a photo; realistic skin/lighting/proportions in a drawing read as "real person" [ReelDouble — their own animated character was refused by Seedance 2026-10-07]. Gemini/DALL·E/Midjourney refuse public-figure image requests at the prompt level [Motionize — vendor page, treat specifics as **UNVERIFIED**].
- **Documented pass-through routes for legitimately-owned characters** (single practitioner source, a multi-model platform's team — mark **UNVERIFIED**, and note these are framed by the source as fixing false-positive blocks on characters the user owns): build a clean three-panel character sheet first (face close-up + front outfit + back, neutral gray), then either overlay a fine square grid via an image edit, or apply a gentle uniform Gaussian blur to the sheet, before uploading it as the video reference (their target was Wan 3.0) [SYNTX, Medium].
- **The structural route that avoids the fight:** train the identity where training is allowed, then carry it into video as a bound element — Higgsfield Soul ID (20–80 photos) carries into Seedance as an Element automatically [Higgsfield]. Note Soul ID's own terms restrict uploads to yourself or consenting subjects [Higgsfield help center]. Locally, a LoRA trained on the figure's photos + adapter stacking is the equivalent self-hosted route [Tecnobits; AIOFM deep-dive].

### 4.2 The drift layer (why video specifically eats likeness)

- **A reference uploaded to an image generator stays there.** Moving to a video model, the model receives a text prompt or a single frame, reinterprets the face, and "the same person then exists twice: one version in the image library and a slightly different one in the video output" [Higgsfield geo blog — vendor, but the mechanism matches every independent source here]. The countermeasure everyone converges on: **the approved still becomes frame 1** — image-to-video, never text-to-video, for any shot whose face matters [OpenArt; Domer multi-image; dev.to Starling].
- **Face size is the highest-leverage knob at the video step.** Crop the source so the **face occupies at least a third of the frame height** (LogicBalls: at least a fifth) — a small face gives the model too few pixels to carry across ~120 frames, so it invents [GlowShot; LogicBalls]. Generate the source still at the delivery aspect ratio and highest resolution; upscaled small files invent detail the video model then treats as real [LogicBalls].
- **Clip length discipline:** faces hold best in short clips; 5s over 10s; split long sequences and chain them (multi-shot requests inside one generation — Kling `multi_prompt`, one prompt per shot — keep the bound element constant across the internal cuts) [RefVid dev.to; DreamDrive Kling guide; GlowShot Fix 5].
- **Motion budget:** small motion holds a face, big motion breaks it. Move the **camera** (slow push-in, gentle drift) instead of the subject; avoid turn-away-and-back; keep the head near the reference angle; for turns, supply matching references — Kling's motion-control guide ties reference sets to the move: head turns need front + left/right sides; a full smiling turn needs front, both profiles, upward and downward smiles [GlowShot; Kling motion-control guide via Kling 4 guide]. Dance/motion-transfer reports: one person in frame, character image facing the same way as the performer, clear face, 5-second shots stitched [Kling 4 guide, Reddit reports].
- **Start+end frame pinning:** with both frames supplied, the model interpolates the transition; generate the end frame in the same image model/session as the start and change only what should move — mismatched composition/lighting between the pair produces a smear or a fake cut [DreamDrive Kling I2V guide]. Domer: pin both ends specifically for turns, walks toward camera, and wardrobe changes — "interpolation between two approved frames keeps the middle honest" [Domer multi-image].
- **Prompt at the video step = motion + preservation clause only** (§2.2): subject/action/camera in a sentence or two, plus the explicit do-not-change-the-face clause; every extra instruction competes with "keep this face" [GlowShot; QuestStudio; Runway guidance via QuestStudio].
- **Run the three hard shots first** — profile/back in low light, extreme close-up with big emotion, wide two-shot — before the other 37; if they come back as the approved person, the rest is mechanical [ScreenWeaver].
- **Fallback when the video stage still won't hold the figure:** ship the performance and fix identity in post with the §3.5 face-swap repair pass, or re-cast generic footage onto the character via swap — both are documented, shipped-work routes, with the swap judged at its hardest second [MagicBoat; GetCreatorLink].

---

## COMPLETION

- **Sources:** 50 consulted, 40 cited above (creator/workflow guides: Domer ×3, RefVid ×2, ScreenWeaver, NodeTool, BulkImagen, HackerNoon, GlowShot, QuestStudio, LogicBalls, MagicBoat, Kling 4 guide, DreamDrive ×2, Predis, OpenArt, Renderforest, dev.to Starling; ComfyUI/adapter references: Apatero, AIOFM ×4, media.io, iImagined, Tecnobits, InSkillML, EmoteGen; platform behavior: ReelDouble, SYNTX, Higgsfield ×3, Prompt Architects, HiFiToolkit, Tom's Guide, Morphed, RunComfy, GetCreatorLink, vswp, AIListPrime, Motionize).
- **Top 5 transferable rules:**
  1. **Adhere in stills, animate the adherence.** Build a 3–6 image stack (frontal first + three-quarter + profile + full-body), generate and *grade* a still per shot, and only animate approved stills via image-to-video. Text-to-video re-casts the person every clip.
  2. **With a reference attached, text stops describing the face.** Prompt = slot-binding sentence with a keep-clause ("the man in Image 1 keeps his face exactly as shown") + a short frozen identity line pasted verbatim (age range, skin tone/ethnicity stated as visible facts, hair, build, one named-side mark) + shot/motion only. Beauty words, age words, extreme-emotion words and style-of-artist phrases all pull the face off the reference.
  3. **Know your dial's identity band.** img2img denoise 0.35–0.55 preserves the person (0.45 default); 0.6+ reinterprets the face; 0.8+ is a new person. IP-Adapter ~0.75 + FaceID ~0.6 (combined ≤1.5); PuLID 0.9 tight / 0.7 flexible, injected from step 0; Midjourney `--cw 100` = face+hair+outfit, `--cw 0` = face only. Too high anywhere = rigid, copy-pasted reference; too low = drift.
  4. **Budget motion and pixels at the video step.** Face ≥⅓ of frame height, 5-second clips, camera moves instead of head turns, no turn-away-and-back, start+end frames pinned for turns, and an explicit "preserve exact facial features in every frame" clause. Drift compounds per frame and concentrates in the clip's last second — trim tails rather than repairing them.
  5. **Rescue in this order: re-select, re-run, re-anchor, swap.** Generate 20–40 stills and select; re-run identical prompts before rewriting them; chain from approved frames; fix faces with a detailer pass (denoise ~0.4, identity re-injected in the separate prompt); and for a landed performance with a drifted face, swap identity in post (whole-clip / segmented / frame-led) *after* motion is locked. For real public figures, expect Veo/Sora/Seedance-class filters to refuse real-face references outright — the working routes are a trained identity carried in as a bound element, or generate-the-performance + post-swap.
