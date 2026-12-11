# Reference-Image Likeness Adherence for AI Video Characters — Pipelines, Character Sheets, and Storyboard Modification

Research date: 2026-11-22. Question: how do working AI-video creators actually achieve likeness/character adherence starting from REAL reference photos — photo → generated character scene stills → modified/selected stills as storyboard frames → image-to-video.

Evidence standard: practitioner-published methods and measured experiments first; vendor/product copy flagged as such. Anything not retrievable is marked UNVERIFIED.

---

## 1. The pipeline shape

### 1.1 The fullest documented version: anabology's Claudia films (the slopcore scene's reference production)

Anabology (director of the Claudia films — *Escape Velocity*, *Bliss*, *Clodyssey*, *Whitepill*, *Aero*, *Fable*, etc.) publishes the entire method, every prompt, and every image at claudia.gallery. Across ten films: 4,547 Midjourney images and ~1,080 video clips, one character held throughout. The current recipe (November 2026 version) orders the work:

1. Brief → concept (three pitches, human picks)
2. Lyric → song (Suno; human picks the take **by ear**)
3. Stems + song map: lead-vocal stem split, beat/bar map, a line table with every sung line's true start/end
4. **References: her face-on sheet; her look for this film; worlds and plates; "a first frame or two of her, to check her face"**
5. **The board and the shot book: shots laid on the song's bars, each naming the lines it sings; "a first frame for every shot of her, made by an image model from the sheet and the canon text"**
6. Takes: Seedance 2.5, one take per job, re-roll only failures, spend cap
7. Sync (each take's own soundtrack aligned to its window) → cut → review (one sheet per shot, two fresh-eyes reviewers, human watches v1)

Source: https://claudia.gallery/wiki/recipe.md

The governing principle, verbatim from the recipe: **"References carry her identity; words carry only what matters."** And: "Get the images right, then write precisely only the things that matter … and leave the rest loose."

The six human checkpoints are: concept; the song by ear; **"Her face and looks. Her reference sheet, the looks, a first frame or two: 'Is this her?'"**; the board (shot list with first frames, checked before it is shown); prompts and cost before any paid take; v1.

### 1.2 The same shape, independently published: Obie Fernandez's slopcore toolkit

Obie Fernandez open-sourced the pipeline (MIT) after making four videos in 18 days, explicitly following anabology's published making-ofs. His nine steps, verbatim from the README:

1. "Song analysis. A beat grid and a time for every sung word."
2. "Concept. A brief and a design language…"
3. **"Casting test. Your artist generated several ways. You pick the route."**
4. "Storyboard. One shot per lyric line, every shot a video clip."
5. **"Plates. A still for every shot on a review board. You comment until they are right."**
6. "Prompt book and pilot. Every clip prompt written by hand, then three test clips."
7. "Main clip run. In batches, after you say go on a stated cost."
8. "Chapters… You get a rough cut."
9. "Finishing. Opening frame, title, credits, watermark, audio master, cover art."

Source: https://github.com/obie/slopcore

Note the order both pipelines share: **the character is cast and locked before the storyboard; every shot exists as an approved still ("plate") before any video is generated; a small pilot of test clips precedes the paid main run.**

### 1.3 Slopcannon itself (Bone / slop.cc) — what the product documents

Slop.cc's own FAQ is the only public Bone-side documentation of the reference flow found. On references, verbatim: "Reference images are optional: **a clear one helps the film keep a face or a look, and more help when the story has several people, outfits, locations, or eras.**" The workflow is: upload audio + optional photo references → a conversational Producer builds a scene-by-scene plan → per-scene takes with take history → "You can edit that scene's direction or references, generate another take, choose the version used in the cut."

Sources: https://slop.cc/ and https://bonejohnson8.github.io/slopcannon-concepts/

The same stills-first gate appears in a third-party "Slop" Grok bot built in Slopcannon's image: "You first get still images to review. Once approved, they become a photographic AI music video… It won't make the video until you approve the stills." Source: https://swarm.school/bots/c/slop-hl5fp/

**UNVERIFIED:** any more detailed Bone-authored likeness method (e.g. how Slopcannon internally conditions on multiple photos) — not published in retrievable form. The vincitamore hermes-slopcannon plugin's internals were likewise not retrieved in this pass.

### 1.4 The measured A/B: photos vs words (RefVid, production Kling pipeline)

A production team (RefVid, built on Kling's reference-to-video via fal) ran the controlled comparison on Kling 3.0 Omni, same three scenes twice:

- Prompt-only, character "described in as much detail as we could fit": each clip "gives you a different person who matches the description."
- Same scenes, **no appearance words at all, plus four reference photos attached**: "The same face in every scene."

Their conclusion, verbatim: "once you attach references, stop describing the person in the prompt. **When the words and the photos disagree, the model blends them, and the blend is exactly the drift you were trying to fix.**"

Kling's mechanism: subjects are uploaded as **elements** — "one frontal image plus extra views of the same subject" (max 4 images per element: 1 frontal + up to 3 extra views) — and pointed at in the prompt as `@Element1`. Hard-won rules from their production code: "**Order matters.** The first image is treated as the frontal view, so make it your sharpest, most evenly lit, straight-on shot."

Source: http://dev.to/ref_vid/how-we-keep-one-characters-face-the-same-across-ai-video-shots-kling-reference-to-video-with-1koi

### 1.5 The counterweight: where text, not photos, did the holding

Claudia's first films used **no character-reference feature, no trained model and no face swap**. Her identity in Midjourney plates was a fixed paragraph of text pasted verbatim into every prompt (see §2.4), because in Midjourney her face sheet used as an image prompt **over-conditioned**: "a whole sheet imported its multi-head layout; a single face over-conditioned… 'Far away it gives her big head': a close-up-sized head on a distant figure." Identity passes (redrawing each plate with her face in an image model) were also tried early and rejected: they "drifted from the Midjourney look and refused some poses" — director's note: "Gpt is diverging way too much".

The synthesis the production converged on over ten films is **model-dependent conditioning**:

- **Midjourney (worlds/plates): text canon holds the character; Midjourney "is good for the worlds and plates; in the recent films it did not hold her face."**
- **Image-edit models (GPT Image 2.5/2.6): put her INTO the Midjourney frames from her sheet** (see §3.1).
- **Video models (Seedance/Wan): the approved first frame carries identity, and her sheet rides beside it as a second reference image** on every take where her face may show.

Source: https://claudia.gallery/wiki/consistency.md

### 1.6 Starting from REAL photos of a real person (the hosted routes)

For a real person's photos (our use case), the documented entry points are:

- **Higgsfield Create Video (1 photo):** upload one photo → Seedance animates it. Vendor guidance: "Use a recent, sharp, front-facing photo with even light and nothing covering your face"; works best with "front-facing photos and calm motion. Side angles and fast movement can shift your features." (Vendor copy — treat as directional.)
- **Higgsfield Soul ID (20–80 photos):** trains a reusable identity in ~3–5 minutes; the set should "mix front, three-quarter and profile angles, slightly different expressions and consistent lighting, plus at least one full-body shot," ≥960px per image. The trained character "appears in Elements automatically," which is how the face reaches Seedance video. Soul ID "holds the face and identity. Everything else in the shot follows the prompt: outfit, pose, setting, and lighting change freely while the person stays recognizable."
- **Video Face Swap (1 photo):** generate the video first, swap the face in after (see §3.5).

Sources: https://higgsfield.ai/blog/how-to-put-yourself-in-ai-video and https://geo.higgsfield.ai/blog/higgsfield-soul-id-character-consistency-ai-videos

- **Kling Elements from photos:** the RefVid pattern (§1.4) works from any photos, real or generated: frontal first, up to 3 extra views, `@Element` tags in the prompt, appearance words dropped.

### 1.7 The wider field's consensus shape

Independent workflow guides converge on the same skeleton (character → storyboard → video):

- Novarix Studio's documented test: "I started with one character reference, planned the sequence as one storyboard, then used both to direct the final clip: **Character → Storyboard → Video**… giving the video model more decisions upfront leaves it less to guess." https://novarixstudio.substack.com/p/ai-video-consistent-character-storyboard
- Domer's production guides: "Storyboard as stills, not as prose. Each shot gets one approved keyframe… **Generate the anchor shot first**" (the clearest, most frontal view of the character); "spend five times as long on the reference image as you spend on the prompt"; split every prompt into a copy-pasted **identity block** and a per-shot **motion block** — "This single habit removes more inconsistency than any model upgrade." https://domer.io/blog/consistent-ai-characters-image-to-video-workflow-f8f21034 and https://domer.io/blog/image-to-video-consistent-character-workflow-c0776cc7
- Academic survey of the slopcore scene (anabology / Extraltodeus / Obie Fernandez) confirms the shared six steps and the rule "Faults are fixed in the still, not the clip" (Fernandez: three video takes at $3.20 each failed to fix crossed eyes; "editing the still cost six cents and the next take worked"). Extraltodeus runs the same shape locally: Krea2 images → Qwen edits → MiniMax H3 video, in ComfyUI. https://bricaud.github.io/blog/slopcore/

**UNVERIFIED — named creators with no retrievable workflow write-up:** pixhell, clawdslop, deadsun_0 and ViceLitty publish results and fragments on X, but no end-to-end likeness workflow documentation from them was retrievable via web search in this pass (X search tooling limited). No claims about their specific methods are made here.

---

## 2. Character-sheet practice

### 2.1 Claudia's face sheet — the most battle-tested spec

Her current reference sheet (published with the kit) is: **one large portrait, face-on and neutral, with her head from every side and a row of expressions beside it.** A second sheet (face + body) serves full-length shots. Deliberate properties:

- **Neutral on purpose:** "The sheet is neutral on purpose: it fixes who she is, not how she moves or feels."
- **No props/accessories on the sheet** (her headset mic is absent from the sheet; it is added by prompt only in looks that have it).
- **The main view must be perfectly face-on.** In FABLE the sheet was redrawn by GPT Image 2.6 Sunburst because the old sheet's main portrait had a head tilt: the director's note — "the head tilt she has in the character sheet trips up the video models and makes her have a permanent neck tilt — she needs to be neutral/face on with our character sheet… its the 1st image that has the neck tilt thats usually the biggest one in the sheets that messes stuff up." The redraw: "its big main view upright, chin level, neck straight, the smaller views keeping their angles."
- **Give the video model the WHOLE sheet, never a single face crop.** WHITEPILL's first test used one large face crop; the fix, verbatim from production: "you should give a full face sheet like this next time. otherwise it makes her neck all hitched lol". The masters got the whole ten-panel sheet (front, three-quarter, profiles, back, expressions).
- **The sheet gets a stated role in every video prompt** (see §2.5).

Sources: https://claudia.gallery/wiki/recipe.md and https://claudia.gallery/wiki/consistency.md ; sheets: https://claudia.gallery/kit/claudia-face-sheet.png and https://claudia.gallery/kit/claudia-reference-sheet.png

### 2.2 Casting: how the sheet's face was chosen

ESCAPE VELOCITY began with a **casting call**: three hair directions (platinum, black, clay-orange), **each produced as a turnaround, a catwalk shot and an expression sheet**. The black bob with one clay streak won "because its silhouette reads at thumbnail size and the clay stays a small accent." For a real person's likeness the casting step maps to: generate the sheet several ways from the photos, pick the version that reads as the person at thumbnail size, lock it, and never re-cast downstream.

Obie Fernandez's version is a "bible" file per character plus "a short casting test (8 Midjourney jobs, 32 images in ten minutes) to choose the settings" — and the lesson that models read descriptions literally: avoid comparisons in prompts ("like a microphone" added a real microphone to three of four pictures). Source: https://bricaud.github.io/blog/slopcore/

### 2.3 Building a sheet from ONE photo — a verbatim working prompt

A published step-by-step (CVY.AI / GPT Image) builds the sheet directly from a single uploaded photo via image-to-image. The prompt (excerpted): "Use the uploaded photo as the only reference for the person and create a character reference sheet of the same person. **On the left, three full-body views in this order: front, side, back**, all in the same upright standing pose with arms relaxed at the sides. **On the right, face close-ups: one straight on and one three-quarter view.** Keep the face shape, features, hairstyle, hair colour and clothing the same as in the reference photo. Pure white background, soft even studio light… No text, labels, arrows, props or scenery." Reported result: "The face, hair and sweater match the reference photo." 16:9 fits three full-body views + two close-ups in one row. Source: https://dev.to/deepfox/how-to-make-a-character-reference-sheet-with-ai-prompts-included-2hgn

### 2.4 The identity text that rides with the sheet

Claudia's canon text (pasted verbatim into every prompt; two lengths — full for close/medium, short for full-length/wide, because with the full text "Midjourney crops in to her face whatever the framing says"):

Close/medium (excerpt): "a 28-year-old Caucasian American woman with a grown-up angular face, defined cheekbones and a strong jawline, pale skin and light freckles, a glossy black blunt jaw-length bob with heavy straight bangs and one clay-orange streak through the bangs, a small flat clay-orange eight-pointed star hair clip, a thin headset microphone at her cheek"

Production rules attached to it:

- **"Pin her ethnicity and her age.** Without the ethnicity, Midjourney changed it from shot to shot. Without a stated age (late twenties, an angular adult face), it drifts her toward a teenager. **Never write 'young'.**" Plates where she reads under ~25 "are thrown away before anyone builds on them."
- "Don't paraphrase it" — copy the canon word for word; each film's changes are appended as separate sentences after the unchanged canon.
- Director's distance rule: "far away face doesnt matter as much" — wide plates get the short text or just the silhouette markers.
- Wardrobe is fully variable per world; hair/face markers never change: "The head never changes; the clothes always can."

Source: https://claudia.gallery/wiki/consistency.md

The same pattern appears independently in the Higgsfield UGC world as a **"casting sheet"**: "the creator's ID card. Write it before any prompt, because every later prompt copies from it word for word" — name, age, nationality/heritage, hair, marks, default wardrobe — then "Generate the face alone, on a plain wall, before any scene. A portrait gives the model one job; a scene asks it to invent the room, the light and the face at once." Source: https://adtestbench.com/guides/realistic-ai-ugc-characters-higgsfield/

### 2.5 Feeding the sheet to the video model — roles, not just attachments

Every Claudia take that shows her face carries two images: **@Image1 = the shot's first frame; @Image2 = her face sheet**, and the prompt states the sheet's role (AERO's wording, verbatim): "use it only for her face, her hair with the one clay-orange streak, her star clip and her skin. **It is never shown as a shot; its layout, its white background and its several views are not used. She is ONE person.**" WHITEPILL's role line: "@Image1 is Claudia's face from every angle: identity only, never shown as a frame; do not use its white tank top or grey studio."

Evidence it matters: AERO's ending take, first made **without** the sheet (from a still of her small, seen from behind), "drifted off her sheet when she turned to wave; with the sheet as a second reference, the next takes held."

The same role-stating pattern appears in repair prompts: a face reference cropped to face and hair only (so its outfit can't bleed), introduced as: "Image 1 is the face of the woman … **Image 1 is only a reference for her face; it is never shown as a shot.**"

Source: https://claudia.gallery/wiki/consistency.md

### 2.6 Packing the sheet: one image per subject (Higgsfield/Seedance practice)

Practitioner Sal Anvarov's documented technique for Seedance on Higgsfield: instead of uploading angles as separate files, **compose them into one reference sheet per subject** — "front, three-quarter, profile and back views, plus a face close-up and a detail panel (hands, a logo on the jacket, a tattoo, whatever must survive)." Why: reference slots are budgeted (Seedance 2.0: up to 9 images per generation), so "One `@character` reference now carries every angle that matters… that leaves slots free for `@product`, `@style` and a `@motion` clip." Sheet-prep rules, in his stated order:

1. **Same lighting across every panel** — "Mismatched light between panels is the fastest way to get a face that changes between cuts."
2. Plain background (seamless light-grey/off-white).
3. Same scale — heads at roughly the same height across angles.
4. Even gutters, no overlaps; one subject per sheet.
5. Resolution with headroom: ≥2048px on the long edge, so panels stay sharp after downscale.

Source: https://www.sal-anvarov.com/blog/seedance-reference-sheets-higgsfield (via the author's llms-full text)

### 2.7 Sheet variants per story beat

- **Per-beat sheets (invideo/Nano Banana workflow):** lock the face first (a Recraft portrait, chosen because it renders "pores, lines, stubble… that make the face read as a real person"), then Nano Banana builds a 4-angle turnaround + face close-up + mid-shot at 4K on a clean background; **generate 4 sheet variations, lock one**; "Strip any object from the character's hands before generating — props in hand cause angle-to-angle drift." When the character changes across the film (new trinket, costume swap), "generate a separate sheet for each beat — same turnaround layout, same locked face, updated wardrobe or props." In one documented production, **11 reference images total covered 4 characters and 1 prop, and identity held across every scene of the finished film without any LoRA**; locking a character took ~5 generations. The locked sheet is then attached to every video prompt (Seedance 2.0). Source: https://invideo.io/faq/how-do-you-create-a-character-reference-sheet-using-nano/
- **Per-body sheets (Claudia, THE CAKE IS NOT A LIE):** one face, three bodies (robot head on a boom, crab walker, humanoid bot) — **each body got its own character sheet made by an image model, always generated from a blank grey canvas with her look's close-up among the references, "so the face can't drift between bodies"** (GPT Image 2.5; 55 sheet images, $3.75 at list). Sheet QC catch: "the views of one sheet can disagree on which side the streak is on… the sheet that agrees with the canon on both sides is the one to give it." Source: https://claudia.gallery/wiki/consistency.md
- **Distance set:** Claudia's production also made a distance set — the same look in a plain studio from close-up to wide — "shows how much face survives at each scale and which text to use." Source: https://claudia.gallery/wiki/consistency.md

### 2.8 The generic kit spec (multiple guides agree)

- Five views minimum: neutral front portrait (even light), three-quarter left, three-quarter right, profile, full body. Same lighting setup, ~50mm-equivalent lens, plain mid-grey background across the kit; label files clearly. "Attaching the same two or three images across a whole sequence is more effective than attaching a different one per shot." "Three to six references is the useful range. Below three, conditioning is weak. Above six, you are mostly adding bytes, not information." Sources: https://domer.io/blog/consistent-character-generation-image-to-video-workflow and https://domer.io/blog/character-consistency-ai-video-workflow-ed01c93f
- Midjourney route: generate the front portrait from the character card, pick the best, then use `--cref <image URL>` with `--cw` (character weight) to spin the other angles, same card text in every prompt; save the 3–5 image "character pack." Source: https://www.aitoolspro.tech/blog/how-to-make-ai-video-with-consistent-characters-2026
- One caution from Domer for mixed kits: "Do not mix AI-generated images with photographs if you can avoid it; stacked generation artifacts compound fast" — i.e., if the anchor is a real photo, build the sheet by editing/deriving from the photo (§2.3) rather than mixing in unrelated generated faces. Source: https://domer.io/blog/consistent-character-generation-image-to-video-workflow
- Trait-list discipline (Vixel, from their own films + director interviews): reduce the character to **3–5 recognisable traits**; everything else (pose, expression, light) is free to change; check every new image side-by-side against the reference and "fix one named detail at a time, keeping everything else" — across three films, 24 shots needed two storyboard retakes total. Source: https://www.vixelai.com/guides/consistent-characters

---

## 3. "Modify them to be your storyboard" — editing generated stills while keeping the face

### 3.1 The centerpiece: the identity fix (THE CAKE IS NOT A LIE, AERO, FABLE)

This is the user's ordered method, documented in production. Midjourney generated the storyboard frames (it builds worlds well but "does not hold her face"), and then **every frame in which a recurring character appears was passed through GPT Image 2.5 Sunburst with the frame first and her sheets after it**, with the instruction (verbatim): "**Keep this photograph exactly as it is … Change only the robot woman's head and face, to match her in the second and third images**" — followed by her look's text and sentences pinning the details the model kept getting wrong (which side the streak is on, how her head hangs).

- AERO generalised it: **every first frame of her was an image-model edit putting her into a Midjourney world (or onto flat green) from her design sheet**; the sheet then also rode as @Image2 in the video take.
- FABLE went furthest: "her first frames were image-model rebuilds of its painted plates with her in them, from the sheet redrawn face-on."
- Earlier films had rejected this ("Gpt is diverging way too much") — what changed was the sheet quality (face-on redraw) and the keep-everything-else instruction form.

Source: https://claudia.gallery/wiki/consistency.md

### 3.2 Fix the source, not the frame

The standing repair rule, verbatim: "**Fix the source, not the frame.** Re-roll or correct a plate with an image-edit model, then re-make anything made from it. **Nothing is painted by hand**, and never patch the video frames: a fix in the plate carries into every clip made from it."

CLODYSSEY corrected 15 plates this way (16 edits, ~$2.22): "a syringe removed, a man's head shaved, a crew re-cast, hooded figures turned into Sirens" — each edit prompt lists what must stay ("keep her face, hair, streak, clip and the light exactly"). The pre-flight check applied to **every plate before it feeds a video** includes: one streak, the clip, the mic if the look has one, an adult face, natural anatomy checked at 100% (a 230px thumbnail "hid a third arm"), no text, not a near-duplicate of a plate already used.

Obie Fernandez's productions confirm the economics: crossed eyes survived three $3.20 video takes; a $0.06 still edit fixed them and the next take worked. Sources: https://claudia.gallery/wiki/consistency.md and https://bricaud.github.io/blog/slopcore/

### 3.3 Instruction-edit models: FLUX Kontext chaining

FLUX Kontext is an instruction-edit model: it takes a locked still and modifies it per a text instruction, preserving the face. Documented practice (Astorie guide):

- **Write edits as instructions, not generation prompts:** "Change the outfit to a black leather jacket and dark jeans," "Move the character to a Tokyo neon-lit street at night," ending with "**Preserve the face exactly**."
- **Chain edits in sequence, one change per node:** Node 1 outfit → Node 2 background → Node 3 pose. "Single-edit nodes preserve identity better than multi-edit prompts; the model has fewer competing directives per pass."
- **Tier by risk:** Pro tier "when the edit is close to the face (hair color, makeup, expression) — Pro's identity preservation is measurably tighter"; Standard suffices for full-body edits where the face is small.
- **Fan-out:** duplicate the node 12× from the SAME locked still, one per wardrobe/scene combination — "a 12-piece content batch from one canonical face."
- **QA loop:** compare every output against the original face (eye spacing, jaw shape, hairline); on drift, re-run at Pro or "chain back through Nano Banana 2 to re-lock."

Source: https://astorie.ai/how-to/generate-consistent-character/flux-kontext

### 3.4 Nano Banana (Gemini image edit): the KEEP / CHANGE / SCOPE pattern

For multi-round edits, a published pattern structures every instruction in three blocks:

```
KEEP:   the woman's face, hairstyle and navy coat; her pose; the camera angle
CHANGE: replace the street background with a warm, softly lit studio
SCOPE:  background only; do not alter skin tone or coat colour
```

Operating loop: run one round → review against the KEEP list item by item → if everything survived, the result becomes the new reference → **copy the KEEP block forward unchanged**, adding newly-changed elements you now want protected → new CHANGE block. Source: https://dev.to/kling4ai-production/a-keepchange-prompt-pattern-for-multi-round-image-edits-in-nano-banana-25-43p2

Google's own guidance (via the Nano Banana model pages): the model was built to keep "a likeness intact: a friend or a dog should still look like themselves in a new outfit, city or decade," edits are plain-language ("change a pose," remove a person, recolor), it fuses up to 10 reference images (works best with up to three — "refer to them by number"), and critically: "**If features start to drift after many rounds of edits, start again from the original photo instead of the latest result.**" Worked examples published verbatim include: "Replace the plain gray wall with a busy Tokyo street at night… Keep the woman's face, curly hair, smile, earrings, denim jacket, t-shirt and pose exactly the same, and match the lighting on her to the new scene." Sources: https://flux1.ai/nano-banana and https://bananananoai.ai/ai-image-generator

### 3.5 Other documented modification moves

- **Crowds are added, not generated:** "Midjourney tangles limbs and doubles faces when a frame holds many people. **Make the set, and her alone in it, in Midjourney; then add the others with an image-edit model.**" Check plates for extra fingers/doubled faces, but "don't throw away a bold pose: reject only the unmistakable failures. Once a broken body goes into a video model, the error moves and gets worse." (Claudia wiki)
- **Close-ups are edits of the wide frame:** FABLE's close-ups generated from the plate alone "were in another bed, with another bonnet, until they were made as edits of the wide frame." Standing checklist item: "a close-up made as an edit of its wide frame, never from the plate on its own."
- **Last frames are edits of first frames:** "A last frame (when a move must land somewhere) is made as an edit of that shot's own first frame, so both share one camera. A take that continues another starts on the previous take's own last frame, not on a still made for it."
- **Re-dressing finished takes (video-level edit):** when DON'T LET ME SCROLL's looks changed after most takes were shot, Seedance video edits re-dressed them — "the take is the edit's master for her face, body and every movement, and the picked look's still is 'used only for the outfit'." The same model "changed her clothes and kept her face and every move."
- **The first frame sets the mood:** "make her warm or amused in it if the shot needs that; the take follows the frame." For sung takes: "her face unblocked, nothing in front of her mouth, lips closed or just parted."
- **Photo-bashing from harvested frames (independent method, YouTube tutorial):** instead of regenerating the character per scene, grab still frames from AI video of the character performing, split them into face/full-body assets, compose rough scenes from those assets ("photo bashing"), then use image edits to clean up the composites and make characters interact — "every pose and expression you use can be based on the ground truth of what your character actually looks like," rather than asking a reference feature to re-invent them. Source: https://youtubetotranscript.com/transcript?v=5ISpGjtDijk
- **Face swap as the repair of last resort (wider community, NOT the Claudia method):** production guides rank the three identity methods as image-to-video (fastest, least stable on long clips), LoRA fine-tuning (best fidelity, needs 10–20 images), and **face-swap post-processing (InsightFace / ReActor) as "a backup when other methods fail, replacing the generated face with the reference face frame by frame"** — works from a single photo, trade-off is temporal flicker. Hands-on tests (Crepal) found InstantID / IP-Adapter Face embeddings fed 3–5 clean photos (frontal, 3/4, profile) held identity through 12-second clips in 7/10 runs in a local AnimateDiff + ControlNet pipeline. Sources: https://blog.hefu.hk/en/blog/consistent-characters-in-ai-video and https://crepal.ai/blog/aivideo/consistent-ai-video-faces/
- **Measured counterpoint (guancyxx, AI video-remake pipeline, Oct–Nov 2026):** in their Seedream-edit + Seedance-R2V pipeline, editing the cleaned source frame directly kept composition in 16–18 of 18 test stills vs 0 of 18 for redrawing over a depth map — but reference images made the edits *timid* (the person-swap landed in 8/18 stills with references vs 12/18 without, because the model preserved too much). Lesson: reference conditioning strength is model- and task-dependent; measure on your own stack before assuming more references = better. Source: https://guancyxx.cn/en/blog/video-remake-face-swap-consistency

### 3.6 What the video prompt itself must say (so the modified still survives animation)

Claudia's Seedance takes open with a role-and-keep block (verbatim structure): "Use @Image1 as the first frame. This first frame defines Claudia's appearance and wardrobe, her pose, the set, the light and the camera direction. **Keep Claudia's identity, face, hair … and wardrobe exactly as in @Image1 throughout. Only one Claudia appears.** Natural anatomy: natural neck and shoulders, hands with five fingers…" Wan takes paste the canon text after "Keep her exactly as in Image 1:". Two operational warnings from the same record: "**Two clips should never start from the same frame; vary the plate instead**," and never show a take's first two frames in the cut (the input still is sharper than what follows). With a first-frame-only budget model (Grok Imagine), identity is *only* the first frame, so: make every first frame from the sheet with an image model and keep takes short (5–8s) — "the longer the take, the further her face can wander."

Source: https://claudia.gallery/wiki/consistency.md and https://claudia.gallery/wiki/recipe.md

---

## 4. Reference harvesting: how many references per character, and how they are selected

### 4.1 The counts practitioners actually feed (per-call conditioning)

The user's standing rule — **3–5 references per person, worked in around the image tool's per-call reference limits** — sits exactly on the documented practitioner consensus for per-call conditioning:

- **Domer (production guides):** "Three to six references is the useful range. Below three, conditioning is weak. **Above six, you are mostly adding bytes, not information.**" And in their fusion guide's FAQ: "**Three to five well-chosen images usually beat ten sloppy ones.**" The mechanism: "one photo is a weak witness, five consistent angles are a strong one. The model is not averaging your images into a blurry composite; it is extracting the features that survive across all of them."
- **Rasgo (reference-count study):** one strong reference for simple portraits/similar angles; two when you need face + full-body proportions; **three complementary references for a recurring character across front, three-quarter, profile and full-body scenes**; more only when every extra image adds necessary information. Their headline: "**One excellent portrait can outperform five weak or contradictory images**," and "A tool's maximum is a technical ceiling, not the number you should upload by default."
- **RefVid (measured, §1.4):** four photos — the Kling element maximum of 1 frontal + 3 extra views — held one face across every scene where detailed prompt text alone produced a different person per scene.
- **Creator self-likeness practice (Abie Maxey, Higgsfield-based):** three photos, always: front, three-quarter, and one with the head turned. Verbatim: "**One photo gives the model a mask. Three gives it a head**… Two or three angles of the same face, same hair era, gives the model enough to triangulate." Upload all three; "Tell it what each image is for."
- **Slot reality drives the count down, not up:** Kling elements cap at 4 images per subject; Veo 3.1 takes up to 3 references; Seedance 2.0 up to 9 images total per generation across ALL subjects, products and styles (Anvarov, §5.1). With several characters in a scene, 3–5 per person is what the slot budget physically allows — which is why the panel sheet (§5) exists.

Sources: https://domer.io/blog/character-consistency-ai-video-workflow-ed01c93f , https://domer.io/blog/character-consistency-multi-image-fusion-6cf63297 , https://www.rasgo.ai/blog/how-many-reference-images-ai-character-consistency , http://dev.to/ref_vid/how-we-keep-one-characters-face-the-same-across-ai-video-shots-kling-reference-to-video-with-1koi , https://abiemaxey.com/blog/spider-woman-prompt

### 4.2 The contrasting regime: trained identities eat volume

Where the identity is *trained* rather than attached per call, the documented sets are much larger — Higgsfield Soul ID wants **20–80 photos** (mixed angles/expressions, consistent lighting, ≥1 full-body, ≥960px); AI-headshot trainers recommend **10–15** (minimum 1–5). This is not a contradiction of the 3–5 rule: training consumes the set once and compresses it into an Element/identity; per-call conditioning re-reads the raw images every generation, so every extra image competes for slots and for the model's attention. Sources: https://geo.higgsfield.ai/blog/higgsfield-soul-id-character-consistency-ai-videos and https://headshotsbyai.com/blog/how-to-take-photos-for-ai-headshots

### 4.3 Every reference must have a job — coverage without contradiction

- **Assign each image a distinct job:** frontal = identity anchor (sharpest, most evenly lit, straight-on — Kling treats the first image as the frontal view); three-quarter = facial structure/depth; profile = turns and side shots; full-body = proportions and wardrobe; one expression variant. Domer: "**Every reference should add a new angle or a new detail.** Five near-identical frontal portraits teach the model almost nothing new."
- **Coverage without contradiction** is the selection filter for the set as a whole: same person, same era. Maxey: all photos "from the same week if you can. **Mixing a bob and long hair makes the output average them into something that is neither.**" Domer's minimum-viable set deliberately varies angle and light temperature but never identity facts: "Two images with dramatically different skin tones under the same identity will confuse the blend; two images with different head angles will enrich it."
- **Validate the harvested set before production** (Domer's ten-minute test): generate the character from the candidate set in three deliberately different scenes (warm indoor close-up, outdoor wide, profile in motion) and compare against the references — "If two of the three scenes hold up, you have a workable set. If only one holds up, the references are too narrow. Add the missing angle or lighting condition and test again. If none hold up, the model is not respecting references, and you should switch engines rather than fight the current one."

Sources: https://domer.io/blog/character-consistency-ai-video-multi-image-workflow-c16c5829 , https://domer.io/blog/character-consistency-multi-image-fusion-6cf63297 , https://abiemaxey.com/blog/spider-woman-prompt

### 4.4 Selection: recognizability first, cleanliness as the tiebreak

The documented practice is a **harvest-many → vote → freeze** funnel. The vote is a real, named step in every pipeline that documents casting: anabology's casting call generated three directions × (turnaround + catwalk + expression sheet) and the director picked the one whose "**silhouette reads at thumbnail size**"; invideo's workflow generates **4 sheet variations and locks the strongest**; Obie's casting test is "your artist generated several ways — you pick the route." For a real public figure, the harvest is pop-culture imagery of the person, and the vote has two stacked criteria:

1. **Recognizability decides the look.** What wins the vote is the version of the person a viewer names instantly: the signature hair, the signature wardrobe items, the marks. Practitioners formalise this as the **identity-anchor list**, written down before selecting (Fanerse: face shape, eye area, nose, mouth, hairline, hairstyle, skin tone, "and a small number of stable styling details" — everything not on the list is allowed to change). Maxey, on keeping his always-worn jewellery in every reference and prompt: "that is a **free identity anchor**." Claudia's constants (bob, streak, clip) are the same idea: the recognisable silhouette outranks any single beautiful capture.
2. **Cleanliness decides which file of that look.** Fanerse's selection guide is blunt: "**The best reference is not always the most polished portrait in your library.** It is the image that… shows the important identity details clearly" — face large enough to inspect, both eyes visible, nothing covering the features, relaxed expression, and on technical quality: reject motion blur, beauty filters and blocky compression; "Use the cleanest authorized source file available… **If two files show the identity equally well, choose the one with fewer artifacts rather than the one with the larger nominal dimensions.**" Maxey's version: "**Boring photos make the best references.** The model copies what it can actually see — it cannot invent the shape of your jaw from a blurry photo taken at a party, so give it flat, well lit, unremarkable pictures of your face" (even daylight or open shade; hard flash "flattens the features it needs most").

So the iconic image and the clean image are not rivals: the iconic look supplies the anchors the vote selects *for*; among captures of that look, the cleanest, flattest, best-lit file is the one that actually feeds the model. A glamorous but shadowy/angled iconic shot is harvested for its anchor list (and for the identity text), while a plainer capture of the same look does the conditioning.

- **Freeze the winners for the whole project.** Anvarov: "The failure mode to avoid is 'fixing' a shot by swapping in a slightly different reference or rewording the identity sentence. That drift compounds. **Freeze the references and the identity block for the whole project**" — finished sheets are saved as reusable Elements so "every shot starts from exactly the same pixels."

Sources: https://fanerse.com/blog/choose-reference-images-ai-influencer-generation , https://abiemaxey.com/blog/spider-woman-prompt , https://claudia.gallery/wiki/consistency.md , https://invideo.io/faq/how-do-you-create-a-character-reference-sheet-using-nano/ , https://www.sal-anvarov.com/blog/seedance-reference-sheets-higgsfield

---

## 5. Panel sheets as reference compression

### 5.1 What a panel sheet is, and why it exists

A **panel sheet** (turnaround sheet) packs multiple views of ONE character — front / three-quarter / profile / back, plus a face close-up and a detail panel — into a **single image**, which is then fed to the generator as **one reference slot**. It exists because reference slots are the scarcest resource in the pipeline: Seedance 2.0 allows up to 9 images per generation in total; one character uploaded as five separate angle files eats five of them, leaving little for a second character, a product, a location or a motion clip — and, in practitioner Sal Anvarov's diagnosis, separate uploads also arrive as "five separate photos with five slightly different lighting setups, crops and colour casts. The model has to reconcile all of that on its own."

Anvarov's verdict, from production use on Higgsfield: "**The single biggest quality lever I have found for AI video on Higgsfield: package several reference images into one clean sheet.**" What the sheet buys, in his list:

1. "**More information per slot.** One `@character` reference now carries every angle that matters… that leaves slots free for `@product`, `@style` and a `@motion` clip."
2. "**Consistency inside the reference itself.** When every panel shares the same lighting, background and scale, the only thing that changes between panels is the angle. **The model sees one subject from several sides, not several slightly different subjects.**"
3. Relationships stay intact — scale cues (a product next to a hand) survive in a way words can't specify.

Source: https://www.sal-anvarov.com/blog/seedance-reference-sheets-higgsfield

### 5.2 How panel sheets are made

Two documented construction routes:

- **Generated as one sheet by an image model.** From a single photo, image-to-image with the layout spelled out (§2.3's verbatim prompt: three full-body views front/side/back on the left, face close-ups on the right, white background, no text/labels/props). From text, the three-panel form (MagicBoat's published prompt structure): "Photorealistic three-panel character reference sheet of [character description], arranged horizontally in three equal vertical panels: front view, left side view, back view, standing on a seamless light gray studio background, even soft diffused studio lighting, no harsh shadows, sharp focus…, 16:9 aspect ratio." Invideo's route: Recraft portrait for the face → Nano Banana or GPT-Image-2 builds the 4-angle turnaround (front, side, back + face close-up) at 4K; **generate 4 sheet options, lock one**; strip anything held in the hands first ("props in hand cause angle-to-angle drift on the turnaround"). Sources: https://dev.to/deepfox/how-to-make-a-character-reference-sheet-with-ai-prompts-included-2hgn , https://www.magicboat.net/mobile/en/blog/character-consistent-seedance-kling-text-to-video , https://invideo.io/faq/how-do-you-use-front-side-and-back-reference-renders-to/
- **Composited by script from separate angle images.** Anvarov publishes his builder (`make_sheet.py`): each panel fitted into a 1024px cell, 48px gutters, light neutral-grey background (RGB 236,236,238); six panels → a 3×2 grid ≈3,300px wide — "big enough that each panel keeps its detail and small enough to upload comfortably." He also ships an open-source **Reference Packer** tool that builds the sheet and flags the classic faults (too few panels, low resolution, mismatched brightness between panels). If input photos have mismatched backgrounds, "cut them out first so every panel sits on the same grey."

**Sheet-prep rules (Anvarov, in his stated order):** same lighting across every panel ("Shoot or generate all angles in one session. Mismatched light between panels is the fastest way to get a face that changes between cuts") · plain seamless light-grey/off-white background · same scale (heads at roughly the same height) · even gutters, no overlaps · **no text on the sheet** ("Labels like 'FRONT' or 'SIDE' are lettering the model may try to reproduce. The prompt is where you explain the layout") · resolution with headroom (≥2048px long edge) · one subject per sheet.

### 5.3 How panel sheets are prompted

The sheet only works if the prompt **declares what it is** — one subject, several angles — in the model's own pointing language:

- **Seedance (role tags):** "@character is a reference sheet of ONE woman shown from several angles. Keep her face, short black bob, silver hoop earrings and olive bomber jacket identical to the sheet in every frame." Anvarov: "'ONE … shown from several angles' stops the model from treating panels as different people or a crowd."
- **Kling (Elements):** save the sheet as an Element and tag it in every shot — "@Maya is a reference sheet of ONE woman shown from several angles" — then describe only the action: on Kling the Element carries the look, so he drops the restated identity anchors and spends the words on movement (the inverse of Seedance, where anchors are restated verbatim every shot).
- **Wan / Veo / Gemini Omni (no tags — plain language does the tag's job):** "The reference image is a sheet of ONE woman shown from several angles; **it is one person, not several.** Keep her face… identical to the reference in every frame." Warning, verbatim: "**Without that first sentence, a grid of six views can come back as six people.**"
- **Slot math per model (Anvarov's table, Nov 2026):** Seedance 2.0 ≤9 images (role tags) · Seedance 2.5 ≤30 images (role tags) · Kling 4.0 ≤10 images + 5 videos (@ tags) · Kling 3.0 Elements · Veo 3.1 ≤3 references, Standard model only — "**That's where packing pays off most: a character sheet, a product sheet and a location sheet fill exactly the three slots**" · Gemini Omni ≤6, appearance only, start frame required.
- **Start-frame-only models (Hailuo, Grok, Kling 2.6):** never upload the sheet as the start frame — "the model will animate the grid itself. Make a still from the sheet with an image model first, then animate the still." This is the same two-pass shape as §1: sheet → composed hero still → animate the still (also forced on Seedance, where first-frame mode can't be combined with reference images in one run).

Source: https://www.sal-anvarov.com/blog/seedance-reference-sheets-higgsfield

### 5.4 Does a panel sheet adhere better than a single photo? — the evidence

- **Direct production A/B (strongest evidence):** WHITEPILL first fed Seedance a **single large face crop** as the identity reference; the takes came back with warped necks, and production switched to the **whole ten-panel face sheet** for every take (§2.1). The sheet held her face through every shot; the crop did not. A single photo also carries no information about profile, back or proportions — Domer: single-image conditioning "works surprisingly well for a single shot and falls apart across a sequence… The model overfits to those specifics and reproduces the photograph's mood rather than the person's structure."
- **Practitioner testimony:** Anvarov (§5.1) — biggest single quality lever he has found; invideo's sheet guide — the locked multi-angle sheet "is what holds the same person across every scene **without LoRA fine-tuning**," and its repair doctrine follows from the sheet being the single source of truth: "Trace continuity errors back to the sheet, not the shot… **Surgical edits to the source beat slot-machine regenerations**" (in their documented case the agent found the faulty panel, corrected the sheet, and every downstream shot inherited the fix).
- **Cross-model argument (MagicBoat):** a three-view sheet is the "universal identity anchor" when mixing models, because models weight different cues — "Seedance relies more on full-body proportions and side profile cues, while Kling focuses on facial structure" — so one sheet covers both models' strengths where a single front portrait covers neither fully.
- **The honest limits:** (a) **Model-dependence** — the sheet fails where the model treats an uploaded image as a composition to imitate rather than a reference to read: in Midjourney, Claudia's whole sheet as an image prompt "imported its multi-head layout" (§1.5). Sheets pay off in reference/element modes (Seedance, Kling, Veo, GPT Image) where the prompt can state the layout's meaning. (b) **No published numeric benchmark** (e.g. face-similarity scores, sheet vs photo, controlled) was found in this pass — the sheet-beats-photo claim rests on practitioner testimony and the WHITEPILL production A/B, not on a measured study. That specific gap is marked **UNVERIFIED** beyond the testimony cited.

Sources: https://claudia.gallery/wiki/consistency.md , https://www.sal-anvarov.com/blog/seedance-reference-sheets-higgsfield , https://invideo.io/faq/how-do-you-use-front-side-and-back-reference-renders-to/ , https://www.magicboat.net/mobile/en/blog/character-consistent-seedance-kling-text-to-video , https://domer.io/blog/character-consistency-ai-video-multi-image-workflow-c16c5829

---

## COMPLETION

- **Sources cited: 36** (primary practitioner publications: claudia.gallery recipe + consistency wiki + character page/kit, obie/slopcore repo, bricaud.github.io slopcore survey, RefVid dev.to production write-up, Sal Anvarov's Seedance sheet workflow, Vixel, Novarix, guancyxx measured experiments, Crepal tests, the Midjourney photo-bash tutorial transcript, Abie Maxey's self-likeness workflow; product/vendor documentation: slop.cc, Higgsfield ×2, invideo ×2, Scenario, Astorie, Domer ×5, aitoolspro, sureprompts, hefu, flux1.ai, bananananoai, swarm.school, dev.to ×2, adtestbench, mlllm.io, rasgo.ai, fanerse, headshotsbyai, magicboat).
- **Addendum (user, 2026-11-22):** §4 Reference harvesting (counts, per-image jobs, recognizability-vote-then-cleanliness selection, freeze rule) and §5 Panel sheets as reference compression (construction, per-model prompting, sheet-vs-photo evidence) added with their own sources. The user's 3–5-references rule matches the documented per-call consensus (Domer 3–6; Rasgo 1/2/3 by case; RefVid's measured 4); trained-identity regimes (Soul ID 20–80) are the documented exception, not the per-call norm.
- **Not verified:** pixhell, clawdslop, deadsun_0, ViceLitty — no retrievable end-to-end workflow documentation found this pass; Bone's Slopcannon internals beyond the public FAQ; the vincitamore hermes-slopcannon plugin's method. Marked UNVERIFIED in §1.3/§1.7 rather than filled in.

### Top 5 transferable rules

1. **Adherence is won in the stills, never in the video.** Casting test → locked sheet → one approved first frame per shot on a review board → video only animates approved stills; pilot 3 clips before the main run. Every documented pipeline (anabology, Obie, Slopcannon's stills-approval flow) shares this order.
2. **Build the sheet face-on and neutral from the real photos:** one large upright face-on portrait (chin level, neck straight — a tilted main view permanently tilts every take) + head from every side + an expression row, plus a face-and-body sheet for full-length shots; no props on the sheet; same lighting, plain background, same scale across panels; pack it as ONE image per subject so it costs one reference slot.
3. **Give the sheet a job in every prompt, in words:** "@Image2 is [name]'s face from every angle: identity only, never shown as a frame" — the whole sheet, never a single face crop (a lone crop warps necks and over-conditions). Pair it with a verbatim identity paragraph with ethnicity and adult age pinned; never paraphrase it, never write "young."
4. **Modify, don't regenerate:** put the character into generated worlds and fix errors with image-model edits on the still — frame first, sheets after, "keep this photograph exactly as it is; change only the head and face to match the references" — one change per edit round under an explicit KEEP list. Fix the plate and re-make everything downstream of it; a 6-cent still edit beats a $3.20 video re-take, every time.
5. **Match the conditioning to the model, and measure it:** where references carry identity (Kling Elements, Seedance @Image2, GPT Image edits), drop the appearance words — word/photo disagreement blends into drift (measured). Where the stills model won't hold a face (Midjourney), the verbatim text canon does the holding and the face is edited in afterwards. References are not universally additive — one measured pipeline found they made edits timid — so run the A/B on your own stack once, then lock the recipe.
