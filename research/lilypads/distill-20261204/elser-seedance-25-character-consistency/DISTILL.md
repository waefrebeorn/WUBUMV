# Elser AI — "Seedance 2.5 Character Consistency Guide: References, Prompts, and Scene Extensions"

Source: https://www.elser.ai/blog/seedance-2-5-character-consistency-guide — Elser AI blog, dated August 28, 2026 [PUBLISHED]. Fetched in full, plain-fetch route, 2026-12-05.

## WHAT THIS IS

A production-method guide for keeping one character identical across shots and episodes in Seedance 2.5. Its opening claim: "Character consistency is not one problem. A model can preserve a face but change the outfit, preserve the outfit but alter body proportions, or keep both while changing the character's apparent age." [PUBLISHED] It treats consistency as a system — identity specification, reference selection, prompt discipline, shot design, review, repair — rather than a prompt trick. ByteDance's stated Seedance 2.5 capacity, as reported here: up to 30 image, 10 video, and 10 audio references per generation, multi-round extension, and timestamp-level editing [PUBLISHED].

## THE USEFUL CONTENT

**1. Write a three-tier identity specification first** [PUBLISHED]:
- Tier 1, non-negotiable anchors: face shape and apparent age; eye color and spacing; hair color, silhouette, parting; body proportions; signature outfit silhouette; one or two distinctive accessories. "Keep the list short. Five strong anchors are easier to preserve than 25 equally emphasized details."
- Tier 2, controlled variables (may change when the story requires): expression, pose, hair movement, jacket open/closed, dirt/rain/damage, lighting color.
- Tier 3, scene-dependent: reflected light, particles, temporary props, contact shadows — these belong to the environment, not the character.

**2. Build a reference pack that resolves ambiguity** [PUBLISHED]: neutral portrait (clear face, relaxed expression, even light); full-body front view; three-quarter view; side view; back view; expression sheet with clearly labeled emotions; accessory close-up only if the prop is a major anchor. Do NOT use a dramatic action illustration as the only face reference (foreshortening, motion blur, colored light, occlusion all hide neutral identity). Never mix generations made from different character descriptions — "small differences accumulate into an ambiguous average." If the design changes, make a new canonical pack and archive the old one. More references only help when they agree; the FAQ says do not use all 30 slots by default.

**3. Assign every reference a role, in the prompt** [PUBLISHED]. Verbatim pattern:
> @Image1 is the canonical face reference.
> @Image2 defines full-body proportions and the complete outfit.
> @Image3 defines hairstyle from the side and back.
> @Image4 defines the brass compass accessory only.
> @Video1 is a motion reference for the running cycle; do not copy its actor, clothes, or environment.
> @Image5 defines the moonlit station environment; do not transfer its character.

**4. One character lock, pasted unchanged into every generation** [PUBLISHED]. Verbatim example:
> Character lock — Mira: original 22-year-old anime courier; oval face; warm amber eyes; short silver hair with a straight left-side part and one narrow braid behind the right ear; slim athletic proportions; fitted navy flight coat with muted-gold seams; black gloves; small brass compass fixed at the throat. Preserve apparent age, facial geometry, eye color, hairstyle silhouette, body proportions, coat design, and compass in every shot.

Never vary the wording: "Do not call the hair 'silver' in one prompt, 'white' in another, and 'platinum lavender' in a third... to a generative system they are separate instructions." Pair it with an allowed-variation paragraph, verbatim pattern: "Allowed variation: natural wind in hair and coat; determined-to-relieved expression change; wet fabric from rain. No haircut, makeup change, jewelry change, color shift, or costume redesign." A wet/damaged outfit is described as a state of the same garment — "the same navy coat, now wet at the shoulders" — never as a new clothing description [PUBLISHED].

**5. Plan camera angles around identity risk** [PUBLISHED]: the hardest cuts stack changes (wide→extreme close-up, front→profile, calm→fast action, daylight→colored night). Introduce them progressively: neutral medium three-quarter shot → wider action shot, same screen direction → close-up after the action settles → profile only after identity is established → extreme angle as a deliberate hero shot. A coat passing the lens can hide a cut but "can also give the model permission to redesign what reappears" — restate the character lock right after any major occlusion or scene transition.

**6. Judge three consistencies separately** [PUBLISHED]: character identity (face geometry, age, eye placement, hairline, proportions — "color alone is not identity"); outfit continuity (collar shape, sleeve length, seams, fasteners, footwear, accessory position — "'Black fantasy outfit' is too vague"); rendering style (line weight, facial simplification, texture, shading, depth of field, saturation — the same design in two styles reads as two people).

**7. Multi-shot prompt structure** [PUBLISHED]: header line naming the references → character lock pasted unchanged → a separate style lock ("polished cinematic anime, precise facial linework, restrained violet-and-gold palette, realistic cloth motion, consistent lens language") → timed shot blocks (0–5s / 5–10s / 10–15s / 15–20s, each one shot, same screen direction carried across) → a closing continuity restatement listing every anchor plus explicit bans ("No duplicate character, outfit substitution, accessory movement, or style change"). "The repeated detail may look redundant to a writer. It is useful to a generator because identity is a hard constraint, not background flavor."

**8. Extensions need a state handoff** [PUBLISHED]: where the character is, facing direction, what they hold, current expression, what changed since the reference, and the unchanged anchors. Verbatim pattern: "Extend from the final frame. Mira is inside the train beside the closed door, facing right, breathing hard, with rain on her coat and her left hand holding the brass compass. Preserve the exact face, hair, braid, body proportions, coat, gloves, and compass from the preceding clip... Do not reset her to a dry outfit or introduce a new accessory." Compare the last clean frame of the old segment with the first stable frame of the new one.

**9. Diagnose drift with the failure matrix before regenerating** [PUBLISHED] (verbatim):
| Symptom | Likely cause | First correction |
| Face changes only in close-ups | insufficient facial reference or style shift | strengthen neutral portrait and style lock |
| Outfit changes after a cut | vague garment description | specify construction and transition state |
| Character looks younger | changing facial proportions or rendering style | lock apparent age and facial geometry |
| Hair grows during action | motion blur interpreted as shape change | add side/back reference and silhouette lock |
| Accessory moves sides | mirrored framing ambiguity | state exact body-relative position |
| Identity drifts slowly | repeated extension without canonical reset | reintroduce clean reference and state handoff |

Change one variable at a time — if references, prompt, and camera all change at once, you can't tell which fix worked.

**10. Timestamp-level repair** [PUBLISHED]: edit only the failing interval, naming what to restore and what to leave untouched. Verbatim pattern: "Edit 8.5–11.0 seconds only. Preserve motion, background, camera, lighting, and audio. Restore Mira's canonical face and short silver hairstyle from @Image1 and @Image3. Keep her navy coat and brass compass exactly as in the frames before 8.5 seconds. Do not change pose, timing, or environment." Targeted edits are "not guaranteed to be perfectly local" — inspect the boundaries around the edited interval.

**11. Consistency review** [PUBLISHED]: capture frames from every shot into a grid and review in this order — silhouette at thumbnail size; face at equal scale; outfit components; accessory side and placement; color under neutralized exposure; body proportions; style and line treatment. "A contact sheet reveals gradual drift that is hard to notice at playback speed."

## WHAT IT MEANS FOR MAKING

- The reusable core is model-agnostic: a short written anchor list, a canonical multi-angle pack whose images agree, role labels on every reference, one lock paragraph pasted word-for-word, and state handoffs on extensions. This matches and sharpens the corpus's sheet-based methods (#552, #564, #566) with two additions those guides lack: per-reference role assignment and the symptom→cause→correction matrix.
- Shot design is a consistency tool, not just style: sequence hard angle/lighting changes progressively and re-anchor after occlusions instead of stacking every change into one cut.
- Review by contact sheet in a fixed order (silhouette first, face second) is a concrete QC step that catches slow drift playback hides.

## FLAGS

- Vendor blog: Elser AI sells character/storyboard/editing tools and the guide repeatedly routes the reader into its product; the method is separable from the pitch, but no step is independently tested — there are no measurements, failure rates, or before/after results anywhere in the piece [PUBLISHED].
- Seedance 2.5 capability claims (30 image / 10 video / 10 audio references, multi-round extension, timestamp-level editing) are attributed to ByteDance/official materials by the guide and were not verified against ByteDance's own documentation in this pass [PUBLISHED].
- Timestamp-level editing is conditional in the guide's own wording — "if your Seedance deployment exposes the feature" — so availability varies by host/API [PUBLISHED].
- The worked example is a single anime character; transfer of the exact pack size and shot-progression advice to photoreal or 3D styles is plausible but unstated [INFERRED].
- Tension with #579 (Luma): that guide warns against combining multiple angles into one sheet; this guide's pack is separate labeled views plus an expression sheet, which is compatible — the shared rule is full angle coverage on plain backgrounds before the first scene [INFERRED].
