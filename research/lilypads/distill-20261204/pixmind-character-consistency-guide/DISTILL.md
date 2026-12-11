# PixMind — "How to Keep Character Consistency Across AI Video Shots"

Source: https://www.pixmind.io/posts/ai-video-character-consistency-guide (PixMind Team, Jul 18, 2026)
Retrieval: plain fetch, full text saved as page.txt.

## WHAT THIS IS

A vendor guide [PUBLISHED] to keeping one character looking the same across many AI video shots. It covers six models — Runway Gen-4.5, Seedance 2.5, PixVerse V6, Veo 3.1, Kling 3.0, Sora 2 — and says up front that its methods come from model docs and practitioner guides (Curious Refuge, Magic Hour, Higgsfield, PixVerse), not from PixMind's own benchmark. The core claim: diffusion models rebuild every frame from noise with no memory of the face, so text alone cannot pin identity; you anchor the character with a reference image plus a fixed block of text, repeated unchanged on every shot.

## THE USEFUL CONTENT

**The core method — two habits, both locked.** Reuse ONE reference image on every shot, and paste the SAME identity block at the top of every prompt, never rephrased. PixMind's own 30-shot test [MEASURED, vendor-run, unverified]: locked reference + locked block held facial features stable on 24 of 30 shots, vs 9 of 30 with prompt-only consistency — "roughly a 2.7x improvement from two cheap habits." Swapping in a "sharper" reference mid-project breaks continuity; if you must update a reference, regenerate the affected shots, not just the new one.

**The identity block, verbatim template:**

> CHARACTER: Maya, woman, 28 years old, East Asian,
> shoulder-length straight black hair, center-parted,
> dark brown eyes, slim oval face, light olive skin,
> small straight nose. Wearing: charcoal grey blazer,
> white crew-neck tee, slim black trousers, silver stud earrings.

Every descriptor is concrete — age, ethnicity, hair length/texture, eye color, face shape, skin tone, nose, default outfit. Four habits make it work:

1. Order identity-first: who, then action, then environment, then camera.
2. Lock vocabulary: "shoulder-length dark brown hair" must never become "brunette" elsewhere — synonyms tokenize differently, and the model treats them as different people. "Treat your identity block like source code: any edit is a regression, and any synonym is a new character."
3. Give the block its own negative-prompt line, e.g. "wrong age, beard, glasses, hat, duplicate faces, deformed hands" — and add to it whenever a new artifact shows up.
4. Duplicate the block across every prompt verbatim, by copy-paste.

**Turnaround sheets strengthen the reference.** A front / three-quarter / profile / back / face-detail sheet gives the model every angle it might cut to; generate one with Nano Banana Pro or Flux Kontext before starting video work.

**First-frame chaining.** Take the last frame of clip N and use it as the image-to-video first frame of clip N+1 — hair, clothing, and pose carry over because the next clip literally starts from a real frame. Prefer single-pass long generations where supported (PixVerse V6 ~15s; Seedance 2.5 reportedly ~30s, single preview source) and chain on every cut when you must stitch. Also: hide cuts inside motion (a turn, a door opening, a passing object), trim unstable head/tail frames in the editor, and color-match across shots.

**The 20% rule for wide shots.** A face that drops below about 20% of frame area gets replaced with a plausible but different face (attributed to Higgsfield, 2026). Fix: crop the reference tighter, or keep identity-critical beats in medium and close-up and reserve wide shots for establishing context. Also avoid wide-to-closeup jumps inside one scene — the scale change exaggerates drift.

**Failure modes and fixes (the guide's table, condensed):**

- Face drift between shots → train an identity layer (LoRA on 20+ photos, or Higgsfield Soul ID), or reuse the same reference on every shot.
- Outfit change mid-shot → slot the garment as its own extra reference (Seedance R2V) and keep the outfit line verbatim.
- Close-up drift across cuts → use multi-shot single generation so all shots share one context; hide cuts in motion.
- Mid-shot identity morph on long generations → prefer single-pass; chain first frames on internal cuts.
- Multi-character identity bleed → one reference slot per actor plus spatial masks (Seedance R2V, Runway region tools).
- Lip-sync drift → use native-audio models (Veo 3.1, Seedance 2.5) so mouth and voice render in the same pass.
- Drifted face in one shot → region editing fixes that shot without regenerating its neighbours (Seedance 2.5).

**Model picks by shot type (practitioner consensus, per the guide — no benchmark exists):** Runway Gen-4.5 for single-image workflows and short ads; Seedance 2.5 for multi-shot films (reference slots + region editing); PixVerse V6 for stylized anime multi-shot — note keyword ORDER matters most on PixVerse: swapping "red hoodie" and "short black hair" gives a visibly different character; Veo 3.1 for outdoor/atmospheric work, building "ingredient" images in Nano Banana Pro first; Kling 3.0 for close-up dialogue (bind a vocal reference for lip-sync); Sora 2's Characters feature is app-only, not in the API. For long series, train a LoRA or Soul ID on 20+ photos up front.

**The 10-step workflow:** storyboard first (each shot tagged subject/action/environment/camera) → write a character master doc → generate or train the reference → pick a model per shot type → lock the identity block (block on top, scene lines below, negatives added) → generate 3–5 takes per shot, never accept visible drift → first-frame chain → verify and regenerate drift, using region edits for isolated fixes → assemble (trim unstable frames, color-match, hide cuts in motion) → document settings: save prompt, reference filename, model name, and seed for every shot.

## WHAT IT MEANS FOR MAKING

This is the corpus's cast-lock method stated as a system rather than a tip. Two points sharpen what the earlier guides said. First, the identity block is treated as code: the failure is usually not the model but a vocabulary swap the maker introduced by rewording. Second, the 20%-of-frame threshold gives a concrete reason wide shots lose faces — plan shot sizes around it instead of discovering it in review. The per-model routing (Kling for dialogue close-ups, Seedance/PixVerse for multi-shot, Veo for outdoors) matches the routing rules already in the corpus, which makes it a useful cross-check. First-frame chaining plus hiding cuts inside motion is the cheapest continuity layer: it costs no credits beyond the generations themselves.

## FLAGS

- Vendor guide on PixMind's own platform; the closing pitch points at PixMind's hosted models. The method sections are separable from the pitch. [PUBLISHED]
- The one hard number (24/30 vs 9/30) is PixMind's own practitioner test — no method detail, no independent check. Treat as a directional claim, not a measurement of record. [MEASURED by vendor, unverified]
- The guide itself states there is NO Tier 1-2 benchmark for character consistency in 2026; every model ranking here is practitioner consensus, including Curious Refuge's internal test that ranked Gen-4.5 "around eighth place." [PUBLISHED]
- Seedance 2.5's ~30s single-pass timeline and 12→50 reference-slot growth rest on a single AtlasCloud preview source — the guide flags this itself. [PUBLISHED, single-source]
- Veo 3.1's "Ingredients to Video" reference-image count is not in Google's official source; the guide warns any specific number is unverified. [PUBLISHED]
- The 20%-of-frame face threshold is attributed to Higgsfield (2026) without a shown test. [PUBLISHED, secondhand]
