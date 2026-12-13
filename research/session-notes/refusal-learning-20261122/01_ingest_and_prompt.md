# Refusal-Learning Wave — Angle A: How successful pipelines INGEST references and PROMPT likeness-bearing AI video

**Date:** 2026-11-22 · **Method:** web research only, no generation calls, no spend.
**Evidence labels used throughout:** **[DOC]** = documented in vendor/provider documentation or provider error taxonomy · **[MEAS]** = measured/reported from a named practitioner's own logged tests · **[PRESS]** = reported in journalism with named makers · **[VENDOR]** = claimed by a vendor selling the workaround, not independently verified · **[FOLK]** = community folklore, no published measurement.

---

## Executive summary — the one asymmetry that explains the 55%

The published evidence converges on a single structural fact: **on the strict engine class (Seedance 2.0/2.5, Veo 3.1, Sora 2), the likeness refusal is an INPUT-side check on the reference image's pixels, executed before any render starts, and it is deterministic — the prompt text is not what is being judged.** BytePlus's API returns it as HTTP 400 `InputImageSensitiveContentDetected.PrivacyInformation` with no task created, and "sending the same file again, or rewriting the prompt, does not change the result" [DOC — LaoZhang AI summary of BytePlus ModelArk behavior, https://blog.laozhang.ai/en/posts/seedance-2-api-real-people]. Google's own support answer says the system "evaluates the image pixel data and cannot distinguish between a highly realistic AI-generated avatar and a photograph of a real person" [DOC — https://support.google.com/gemini/thread/448752801]. FAL-routed providers say the same thing from the other side: when the error points at the image field, "changing only the text prompt may not help" [DOC — http://writingmate.ai/docs/plugins/video-generation-errors].

The November 2026 meme wave did **not** beat that check head-on. The documented cases show three legitimate routes around the wall, none of which is "a better affirmation block":

1. **They used engines whose product IS face-reference.** The viral Office/Jensen Huang parody was made on **MiniMax H3 via fal.ai** — a model with a dedicated subject-reference workflow that accepts reference images by design [PRESS — https://top5apps.ai/news/how-to-make-ai-video-that-looks-like-the-office-jensen-huang-dunder-mifflin-parody-minimax-h3/].
2. **They substituted faces into existing footage** (face-swap class tools), which never passes through a text-to-video input check at all [PRESS — https://www.thesunbulletin.com/nvidia-scandal-unleashes-a-flood-of-ai-generated-memes/].
3. **They carried identity in locked text + face-free references** — the method CellCog measured end-to-end on the strictest engine: describe the person, never upload the face; references carry the room, the wardrobe, the props [MEAS — https://cellcog.ai/blog/seedance-2-5-face-likeness-character-consistency/].

There is also a **second, separate check on the output side**, and it behaves oppositely: it is stochastic. ReelDouble's production error strings state it plainly: a finished video flagged by the output filter is "random on borderline scenes — hit Try Again; if it keeps happening, change the scene" [MEAS — https://reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse]. **Practical consequence: an instant pre-render refusal and a post-render flag are different failures with different remedies. Retrying an input-flagged request unchanged is wasted; retrying an output-flagged borderline scene once is rational.**

---

## Q1 — Reference ingestion: what working pipelines actually feed

### 1.1 The strict-engine measured table (the single most useful artifact found)

CellCog submitted each reference type **alone** to Seedance 2.5 and logged the verdict [MEAS — https://cellcog.ai/blog/seedance-2-5-face-likeness-character-consistency/]:

| Reference submitted alone | Result |
|---|---|
| Photoreal portrait made with an image model | **Refused** |
| Painterly digital painting of the same character | **Refused** |
| 3D render, realistic human features | **Refused** |
| The model's own previous segment's last frame, face visible | **Refused** |
| Environment plate of the room, no people | Accepted instantly |
| Prop close-up, no people | Accepted instantly |
| Clearly stylized soft-3D cartoon character | **Accepted** |

Corollaries they measured: the filter **never names the offending file** (with several references, remove them one at a time to find the culprit); it **false-positives on some face-free scenes** (rain on a window refused twice); re-sending is **deterministic**; "a stronger prompt is irrelevant because the check runs on the reference, not the text."

This maps directly onto WuBu's pattern: instant `integrity_check_failed` with the suspect still held constant while the staging/prompt changed is the signature of this input check, not of an output problem.

### 1.2 Face-free references still carry the world

CellCog's replacement discipline [MEAS, same source]: everything that is **not a person** still gets a reference —
- **Environment plate** generated once, passed in every scene set there (same room, light, window);
- **Prop reference** for the object that carries a story beat;
- **Wardrobe flat-lay with no body in it** — passes the filter and "pins colour and fabric more tightly than words";
- **Palette/style frame** for the grade.
Each reference's single job is **declared in the prompt** ("this image is the room; this image is only the desk") or the model lets one reference restyle the whole scene. The human rides on text inside a reference-anchored world.

### 1.3 The headless character sheet (consistency rationale, independent of any filter claim)

A technique "spreading through AI filmmaking circles this year" [MEAS — https://hackernoon.com/how-to-keep-an-ai-characters-face-consistent-across-different-scenes]: **stop putting the face on the same panel as the body.** A full-body reference's face occupies ~5–8% of the frame and loses the model's encoding budget to outfit/body detail, so identity drifts. The working sheet is:
- one full-body panel, face cropped at the neck or turned away — locks proportions/outfit/silhouette only;
- one **separate** tight face close-up, neutral expression, even lighting — locks identity only;
- one or two three-quarter views if the character appears in profile often;
- a short written note for anything a still can't carry.
"One image can't hold both jobs at once." Notably, the SYNTX three-panel sheet spec independently converges on the same geometry: center panel is the body **with head and neck removed**, flanked by a face close-up panel and a rear view [VENDOR — https://medium.com/@syntx.ai/why-do-ai-video-models-block-famous-characters-we-share-3-workarounds-df1440d5364c].

### 1.4 Element-library engines: frontal-first, up to 4 views, order matters

On Kling's reference-to-video (Elements), a subject is an **element**: one frontal image + up to three extra views, invoked in the prompt as `@Element1` [MEAS — http://dev.to/ref_vid/how-we-keep-one-characters-face-the-same-across-ai-video-shots-kling-reference-to-video-with-1koi; DOC — https://www.layer3labs.io/guides/make-an-ai-series-with-character-photos]. Measured lessons from RefVid's production code:
- **Order matters**: the first image is treated as the frontal view — make it the sharpest, most evenly lit, straight-on shot; a three-quarter in that slot yields a slightly turned face in every clip.
- Kling's own guidance: front / side / back / detail views; even flat lighting (harsh shadows read as features); plain background [DOC — https://kling.ai/blog/kling-3-subject-binding-character-consistency; https://predis.ai/resources/kling-3-character-consistency/].
- A 3–8s **video reference** is an alternative element type on Kling 3.0 Omni, extracting appearance + movement [DOC — kling.ai blog above].

### 1.5 Subject-reference engines: one optimized portrait, not a sheet

MiniMax's S2V (subject-reference) workflow takes **one** face photo as identity anchor; the prompt controls scene, posture, expression, lighting [DOC — https://minimax-ai.chat/models/minimax-hailuo-s2v-01/; https://wiro.ai/models/minimax/image-to-video-hailuo-01-subject]. MiniMax's own workflow guidance for the master reference [DOC — https://blog.hailuoai.video/knowledge/historical-parody-series-s2v-character-consistency]:
- **Medium close-up portrait** is the most effective anchor;
- **Flat, neutral lighting** (no baked-in shadows to fight the target scene);
- **Neutral/resting expression** — high-emotion references lock the model into that expression;
- **Simple solid-color background** so the process prioritizes the silhouette.
MiniMax H3 (the model behind the viral Office parody) accepts **up to 9 reference images**, but **not references and a first/last frame in the same request** — per shot you choose identity (references) or continuity (frames) [MEAS — https://openmicrodrama.com/models/hailuo].

### 1.6 Reference hygiene rules from an I2V studio

FicReel's published reference rules [MEAS — https://www.ficreel.com/learn/reference-image-guide] — note these are for plain image-to-video identity hold, and they **conflict** with panel-sheet practice (see §5):
- Front-facing and lit; eyes visible; no hard shadow across the face;
- **Half-body or closer** — in a full-body wide shot the face is a handful of pixels and the model invents it;
- **One subject** — no group photos, **no collages**, no screenshots with UI; every extra face is a second identity to drift toward;
- Clean/plain background; matching aspect ratio; sharp, not stylised into mush;
- Up to three references per shot, and **every reference in one shot should be the same person under the same conditions** — disagreeing references get blended into someone who resembles none of them (corroborated by RefVid: "when the words and the photos disagree, the model blends them").

### 1.7 Provenance: whose output the still is matters on at least one platform

BytePlus documents three legitimate input routes for Seedance [DOC via https://blog.laozhang.ai/en/posts/seedance-2-api-real-people]: (1) a **trusted output from your own account** — an original Seedance/Seedream output, unedited, <30 days old, can be re-fed; (2) a preset digital character (`asset://`); (3) an authorized real-person asset. Edited, compressed, forwarded, or cross-account files lose trusted status. **Conflict to note:** CellCog measured the model's *own last frame* being refused on Seedance 2.5's public API [MEAS] — so the trusted-output route appears to be surface/account-dependent, not universal. This is exactly the kind of thing to A/B rather than assume.

### 1.8 Contested vendor claims: grid / blur / clay overlays on the sheet

SYNTX.AI (a reseller) publishes three sheet treatments it says it has "tested countless times" for Wan 3.0 [VENDOR — Medium article above]: (1) a fine square grid overlay (~80 columns) over the whole character sheet; (2) a gentle uniform Gaussian blur preserving identity cues/silhouette; (3) a **gray clay (matcap) render** conversion — "in our tests, this method worked every single time." **Counterpoint on the record:** the LaoZhang/BytePlus summary states that "masking, grids, noise layers, face-swap tools… are filter evasion, which the BytePlus GenAI Acceptable Use Policy prohibits" for Seedance [DOC]. These claims are unverified by any independent source found, are engine-specific (Wan, not Seedance), and sit in a policy grey zone on at least one platform. They are reported here as published claims for the parent's judgment, **not** as recommended practice; the headless-sheet geometry in §1.3 achieves a related separation of face/body jobs on consistency grounds alone.

---

## Q2 — Prompt construction: what the successful systems do differently

### 2.1 The slop.cc anatomy (Bone's published character system)

Every slop.cc character page has the same structure [DOC — https://slop.cc/characters/dj-fentanyl-5e663648e690, https://slop.cc/characters/chinese-bone-b6b8d48b5a2f, https://slop.cc/characters/deep-singer-b9ba0e563649]:

- **A versioned character record** (e.g. SC-48E690 · v1, "Version 1 locked") with **6 published references** ("the lookbook");
- **One designated primary reference**: "dj_card.jpg · primary look · v1 — **the reference every scene is checked against**";
- **A short identity block explicitly labeled "paste into every prompt."** The actual blocks are *compact single paragraphs of pure visual inventory*:
  - Deep Singer's entire identity block is one line: "Approximately 225 pounds, brown beard and mustache, red and black flannel shirt, blue jeans, brown boots, no glasses, no hat, 3 inch brown hair, 25 years old, Caucasian."
  - Chinese Bone's is ~60 words: build, hair, mustache, glasses, face expression, then outfit head-to-toe, ending with a signature prop ("Often holds a metal grill spatula").
  - DJ Fentanyl's is ~70 words, same grammar.
- **Personality, voice & performance, world/lore live in separate wiki sections that are NOT pasted into prompts.** The prompt gets only the visual inventory; the canon gets everything else.
- **A "Keep / avoid" section** — explicit negatives as part of the identity asset (Deep Singer: "No glasses, no neck beard, no hat"), mirrored inside the block itself.
- **An agent package**: each character ships a SKILL.md + character record for agents, whose workflow separates *canonical character traits* from *scene direction* and instructs: build the scene keeping scene direction separate from canonical traits [DOC — https://slop.cc/characters/deep-singer-b9ba0e563649/SKILL.md?version=1].

**What this does that neither a verbose affirmation block nor a freeform compact paragraph does:**
1. **Identity text is inventory-only** — age/build/hair/face/wardrobe/props/negatives. No narrative, no personality, no affirmation rhetoric, no repetition-for-emphasis inside the pasted block.
2. **The block is locked and versioned**; scenes vary around it, it never gets reworded per scene.
3. **Negatives are first-class** (keep/avoid), stated once, in the block.
4. **One primary reference is designated** as the check reference, out of a 6-ref lookbook — references have a hierarchy, not a pile.
5. **Scene direction is a separate layer** from identity, by packaging design.

### 2.2 The locked-text-block discipline on strict engines

CellCog's identity block for a recurring described character is the same shape (~35 words: name, age, build, hair incl. grey/parting, facial hair, wardrobe down to sleeves and shoes) with three rules [MEAS — cellcog.ai above]:
1. **Cover what drifts** — apparent age, build, hair, facial hair, skin, wardrobe *including lower body and shoes even when the shot won't show them* (lower-body clothing is regenerated wrong most often);
2. **Paste verbatim into every prompt; never paraphrase** — "a synonym is a new character, and the model will oblige";
3. **Version it** — changing the block makes every prior segment a different person.
Google's Veo best-practice guidance independently recommends the identical discipline: name the character, describe body/hair/face/voice, copy the complete description unchanged into every scene prompt [DOC, cited in CellCog].

### 2.3 When references are attached, STOP describing the person

RefVid's measured A/B on Kling 3.0 Omni [MEAS — dev.to above]: same three scenes, (a) maximally detailed appearance prompt, no refs → three different people; (b) **four reference photos + scene prompts with NO appearance words at all** → same face in every scene. Their rule: "once you attach references, stop describing the person in the prompt. When the words and the photos disagree, the model blends them, and the blend is exactly the drift you were trying to fix." This is the inverse of belt-and-suspenders carriage (verbose text + refs simultaneously) — on element engines, dual carriage is a *drift source*, and the prompt's job shrinks to action/setting/camera plus the `@Element` tag.

### 2.4 Lock/vary separation

Kling-workflow guidance formalizes the split [MEAS — https://predis.ai/resources/kling-3-character-consistency/]: a two-column sheet — **Lock** (face shape, skin tone, eye color, hairstyle, outfit, one signature item) vs **Vary** (action, camera, location, time of day). Locked traits live in the references/element; varied traits live in shot prompts; "keep them apart and most of the weird stuff stops." Plus a five-line identity sheet (name, face, hair, outfit, signature item) reused for references, element naming, and negatives.

### 2.5 Names in prompt text are their own tripwire

Independent of images: ReelDouble's error taxonomy has a distinct refusal for prompt text, and its guidance is that **naming a famous character (or brand/song) in the prompt can trip the copyright filter even when the picture is fine** — remove the name, describe instead [MEAS — reeldouble.com above]. This corroborates WuBu's existing description-only, no-proper-names rule from an unrelated studio's production logs.

### 2.6 Reference dominance over negative prompt text

CellCog [MEAS]: "Anything visible in a reference beats any 'no X' in the prompt" — a plate showing lit phone screens produced lit screens four generations running despite escalating "screens off" prompts. Constraints that *add* something absent from the reference are honored; constraints that *remove/invert* something visible lose silently. Two strikes, then stop re-rolling: edit the element out of the reference, or patch in post. **Implication for WuBu: a defect visible in a conditioning still cannot be prompted away — regenerate/fix the still.**

---

## Q3 — Staging choices that pass (and read as footage)

### 3.1 The measured framing table (described characters, strict engine)

CellCog, same character block, same model [MEAS — cellcog.ai above]:

| Shot | Verdict |
|---|---|
| Static straight-on medium close-up / close-up | Reads as AI on sight (smoothed skin, rigid grips, hand-object warping) — their one such shot was rejected by the reviewer as "very AI-ish" |
| Side profile, side-lit | **Strongest** human shot; reads as filmed footage |
| Medium-wide, subject ≤ ⅓ of frame height | Face too small to betray itself |
| Over-the-shoulder, shallow DoF | Character present, no face risk |
| Hands and objects only | Flawless; often the most cinematic frame |

Rules that fall out: **nothing tighter than a medium shot on a described human; cut human beats against object shots; keep hand-to-object contact slow and simple.** Drift shows in the face first, so the film never dwells there.

### 3.2 What the viral Huang wave actually staged

- **The Office parody** (@MandelDuck, 6.05M views in ~2 days): shot-by-shot analysis found **five talking heads = 47% of runtime**, longest unbroken shot 15s (the model's per-request limit), clips of 5–15s, seated mockumentary interviews — "half of a mockumentary is one person sitting still and talking, which is the shot AI video handles best"; shaky documentary camera covers model weaknesses [PRESS/MEAS — top5apps.ai above]. Made with **MiniMax H3 reference images on fal.ai**, ~2 hours total, posted 2h26m after the news broke.
- **Music-video restages**: Huang + "Alice" inserted into **APT.** (pink room), **Hotline Bling**, **Careless Whisper**, Shaggy's "Wasn't Me" (with Bezos/Branson/Musk likenesses also singing) [PRESS — https://www.fastcompany.com/91639444/jensen-huang-wife-and-alice-huang-featured-in-realistic-ai-memes]. The staging grammar is **room-restage**: copy the famous video's set, palette and blocking; the recognizability of the *room* carries half the joke, and the original's framing (often medium shots, performance staging) comes with it.
- **Face-swap substitutions**: the Usher "Confessions Pt. II" video — maker "took five minutes to find four images of Mr. Huang on Google and feed them into an AI tool to substitute Mr. Huang's image for Usher's in the video"; the Coldplay kiss-cam — open-source substitution tool, made from bed on a phone [PRESS — thesunbulletin.com above]. No generation-engine input check is involved in this route at all.
- **Signature-garment economy**: in nearly every documented case the likeness is carried by hair + glasses + **the black leather jacket** — a minimal, instantly readable trait triad, usually at medium framing, not by forensic facial detail at close range.

### 3.3 The tension to manage

The frontal close-up lip-sync monologue (the @gnormieee specimen's Act 1 shape) is precisely the framing CellCog's table ranks worst *for a text-described character on a strict engine*. The wave's close-up talking heads worked because they ran on **subject-reference engines** (MiniMax H3/S2V class) where identity is anchored by an accepted face reference, not described. **Framing advice is engine-regime-dependent**: profile/OTS/medium-wide discipline is the strict-engine (described-character) regime; frontal talking heads are the subject-reference-engine regime. Mixing regimes — frontal close-up + described character + photoreal still on a strict engine — stacks every measured risk factor at once.

### 3.4 Ensemble vs solo

No published measurement isolates ensemble size as a *refusal* variable. What is documented: multi-subject reference is a capability limit on some engines (S2V: one human face per request [DOC — wiro.ai above]); FicReel warns group photos/collages as *references* create competing identities [MEAS]; and the wave's ensemble pieces (the "Wasn't Me" group sing) were built per-person and composited/restaged rather than generated as one group reference [PRESS]. Treat "ensembles refuse more" as **[FOLK]** until WuBu's own telemetry says otherwise — but "one identity per reference, composite ensembles" is documented practice.

---

## Q4 — How the screening actually weighs inputs: documented vs speculation

### Documented [DOC]

1. **ByteDance's stated policy**: "using real human portraits as subject references requires identity verification or prior legal authorization" (Seedance launch post, via CellCog). The public API offers no verification path, so in practice a face in a reference = refusal.
2. **Seedance 2.0/2.5 do not support direct upload of reference images/videos containing real human faces** (BytePlus portrait guide, quoted by LaoZhang and GenMagic — https://genmagic.co/blog/seedance-real-person-error). The check is at input, returns within seconds, before render; on the API it is HTTP 400 `InputImageSensitiveContentDetected.PrivacyInformation`, no task ID created.
3. **The checker judges what the picture looks like, not its provenance or the person's identity** — it does not recognize *who* it is; a realistic AI-made face is refused like a photo (Adobe Firefly forum case; Google support: pixel-data evaluation). "May contain a real person" is a realism estimate, not an identification.
4. **Prompt rewording does not change an input-image verdict** (LaoZhang; GenMagic; FAL/Writingmate docs all concur). Text-side filters exist but are a *separate* refusal class (names/brands — ReelDouble taxonomy).
5. **A separate output-side check exists and is stochastic on borderline scenes** (ReelDouble's production error strings: "it is random on borderline scenes").
6. **Provenance routes exist on BytePlus**: trusted same-account outputs (<30 days, unedited), preset digital characters, authorized assets (see §1.7 — with the CellCog conflict noted).
7. **Clearly stylized characters can pass the input check** where realistic faces cannot (CellCog measured; ReelDouble: "a flatter, more stylised design gives the filter less to mistake"; Seedance refuses even its own returned frames when a realistic face is visible).

### Vendor-claimed [VENDOR]

8. SYNTX's grid/blur/clay sheet treatments for Wan 3.0 (§1.8) — self-reported tests by a reseller; contradicted in policy terms by the BytePlus AUP summary; no independent replication found.

### Speculation / folklore [FOLK] — explicitly NOT established

9. **Exact face-size thresholds** ("face under X% of frame passes"): no engine publishes a threshold; ReelDouble notes "none of the engines publish exactly where the line sits." Face-small-in-frame is a *quality* finding (CellCog) and a plausible screening correlate, but as a refusal rule it is unmeasured.
10. **Labeled panels / panel sheets as a screening variable**: no published evidence that labels on a sheet affect the input check either way. (FicReel's anti-collage rule is about identity drift in I2V, not refusal.)
11. **Solo vs group as a refusal variable**: unmeasured (see §3.4).
12. **"The first frame is weighted more than other references"**: plausible given I2V mechanics, but no published screening evidence found; what *is* documented is Kling's *consistency* behavior (first element image = frontal view), which is a generation property, not a screening property.

---

## Ranked A/B list — concrete technique changes for WuBu, with evidence

**A/B-1. Split the reference stack by job: face-free world references + locked text identity (strict-engine scenes).**
Environment plate, wardrobe flat-lay (no body), prop reference, palette frame — each with its job declared in the prompt; identity carried ONLY by a locked verbatim text block. *Evidence:* CellCog's measured table — every face-bearing reference refused, every face-free plate accepted instantly; the method carried a recurring character across 12 segments [MEAS]. This is the highest-confidence change available.

**A/B-2. Rebuild the character sheet headless: body panel faceless + separate face panel.**
Full-body panel cropped at the neck/turned away (proportions + outfit only) and a separate tight face close-up (identity only), replacing any single full-body still whose face sits at 5–8% of frame. *Evidence:* HackerNoon's practitioner account + token-budget logic [MEAS]; SYNTX's sheet spec independently uses a headless center panel [VENDOR]. Test: same scene fired from old sheet vs split sheet; grade identity hold + refusal rate.

**A/B-3. Stylization step on conditioning stills: clearly stylized (soft-3D / illustrated) vs photoreal.**
Generate the conditioning still one stylization step away from photoreal while keeping the trait triad (hair/glasses/signature garment) intact. *Evidence:* CellCog — stylized soft-3D character accepted where photoreal, painterly AND realistic-3D versions of the same character were all refused [MEAS]; ReelDouble corroborates the realism gradient [MEAS]. Directly targets WuBu's A− photoreal stills that keep dying.

**A/B-4. Carriage inversion test: refs attached → strip ALL appearance words from the prompt.**
Fire matched pairs: (a) refs + verbose identity text (current belt-and-suspenders), (b) refs + action/setting/camera only. *Evidence:* RefVid's measured Kling A/B — appearance text + refs blend and drift; refs alone held the face [MEAS]. Also de-risks the text-side name/copyright tripwire (§2.5).

**A/B-5. Adopt the slop.cc prompt anatomy verbatim as a format: locked inventory-only identity block + keep/avoid negatives + designated primary reference.**
Rewrite WuBu's identity blocks to the Bone format: one compact paragraph, visual inventory only (build/hair/face/wardrobe head-to-toe/signature prop/negatives), versioned, pasted unchanged into every prompt; personality/world text moved OUT of prompts into the canon file; one of the lookbook references designated "the reference every scene is checked against." *Evidence:* slop.cc's published production system across its whole character catalogue [DOC]; CellCog's verbatim-paste discipline and Veo's official guidance converge [MEAS/DOC].

**A/B-6. Framing package for described-character scenes: profile / OTS / medium-wide, face ≤ ⅓ frame height, nothing tighter than medium.**
Restage the repeat-refuser scenes (the ones refusing across multiple peaks from the same still) in this package before touching the still or text again. *Evidence:* CellCog's five-framing table [MEAS]; the wave's room-restage grammar shows medium performance framing carries likeness jokes without close-ups [PRESS].

**A/B-7. Refusal forensics protocol: one-variable isolation + refusal-class logging.**
When a multi-reference request refuses instantly, re-fire removing one reference at a time to identify the flagged input (the filter never names it); log every refusal as input-class (deterministic — never retry unchanged) vs output-class (stochastic — one retry is rational). *Evidence:* CellCog's isolation procedure [MEAS]; ReelDouble's two-class error taxonomy [MEAS]; BytePlus error shape (no task ID = input reject) [DOC]. Turns WuBu's refusal telemetry from anecdote into a per-input dataset.

**A/B-8. Provenance test: chain the generator's own accepted outputs as references vs external stills.**
Where the engine surface allows, feed a prior accepted output (unedited) as the conditioning reference for the next scene of the same character, vs the current external-still route. *Evidence:* BytePlus documents a trusted-output route (<30 days, same account, unedited) [DOC]; CellCog's contrary measurement on one surface is exactly why this is an A/B and not an assumption [MEAS].

**A/B-9 (flagged, parent decision): SYNTX sheet treatments (grid overlay / uniform blur / gray-clay render) on Wan-class engines.**
*Evidence:* vendor self-report only [VENDOR]; BytePlus AUP summary classifies grids/masking as evasion on Seedance [DOC]. Listed for completeness because it is the most-cited "workaround" in the current literature; recommend treating as out-of-bounds unless the parent rules otherwise — A/B-1/2/3 attack the same problem from the input-design side without degrading the reference.

---

## Sources

1. https://blog.laozhang.ai/en/posts/seedance-2-api-real-people — BytePlus ModelArk refusal mechanics, error code, trusted-output routes, AUP note.
2. https://cellcog.ai/blog/seedance-2-5-face-likeness-character-consistency/ — measured refusal table, locked text block, face-free references, framing table, reference dominance.
3. https://genmagic.co/blog/seedance-real-person-error — refusal wording across surfaces; checker judges appearance, not provenance.
4. https://reeldouble.com/learn/ai-cartoon-famous-person-why-engines-refuse — studio error taxonomy; output check stochastic; names-in-prompt tripwire; stylization gradient.
5. https://medium.com/@syntx.ai/why-do-ai-video-models-block-famous-characters-we-share-3-workarounds-df1440d5364c — three-panel sheet spec; grid/blur/clay claims [VENDOR].
6. https://support.google.com/gemini/thread/448752801 — Google: pixel-data evaluation; stylized avatars less likely to trigger.
7. http://writingmate.ai/docs/plugins/video-generation-errors — FAL/provider validation: image-field rejections not fixed by text changes.
8. https://slop.cc/characters/dj-fentanyl-5e663648e690 · https://slop.cc/characters/chinese-bone-b6b8d48b5a2f · https://slop.cc/characters/deep-singer-b9ba0e563649 — identity blocks, lookbooks, primary reference, keep/avoid.
9. https://slop.cc/characters/deep-singer-b9ba0e563649/SKILL.md?version=1 — agent package workflow; canon vs scene-direction separation.
10. http://dev.to/ref_vid/how-we-keep-one-characters-face-the-same-across-ai-video-shots-kling-reference-to-video-with-1koi — Kling elements A/B: refs + no appearance words; order matters.
11. https://www.layer3labs.io/guides/make-an-ai-series-with-character-photos · https://kling.ai/blog/kling-3-subject-binding-character-consistency · https://predis.ai/resources/kling-3-character-consistency/ — Elements construction, lock/vary separation.
12. https://blog.hailuoai.video/knowledge/historical-parody-series-s2v-character-consistency · https://minimax-ai.chat/models/minimax-hailuo-s2v-01/ · https://wiro.ai/models/minimax/image-to-video-hailuo-01-subject · https://openmicrodrama.com/models/hailuo — S2V master-reference spec; H3 reference limits.
13. https://top5apps.ai/news/how-to-make-ai-video-that-looks-like-the-office-jensen-huang-dunder-mifflin-parody-minimax-h3/ — Office parody: MiniMax H3 on fal, shot analysis (47% talking heads, 5–15s clips).
14. https://www.thesunbulletin.com/nvidia-scandal-unleashes-a-flood-of-ai-generated-memes/ · https://www.fastcompany.com/91639444/jensen-huang-wife-and-alice-huang-featured-in-realistic-ai-memes — meme-wave cases: face-swap substitutions, MV room restages.
15. https://www.ficreel.com/learn/reference-image-guide — I2V reference hygiene (one subject, half-body+, no collages).
16. https://hackernoon.com/how-to-keep-an-ai-characters-face-consistent-across-different-scenes — headless character sheet; face token-budget argument.
17. https://www.seedance.tv/blog/seedance-firefly-real-faces-blocked — Firefly surface: reference restriction, text-prompt faces still allowed.
