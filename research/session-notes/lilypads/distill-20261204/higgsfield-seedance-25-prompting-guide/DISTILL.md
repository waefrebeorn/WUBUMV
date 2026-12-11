# Distill — Higgsfield: "Seedance 2.5: Complete Prompting Guide (Full Prompt Library)"

Source: https://higgsfield.ai/blog/seedance-2-5-prompting-guide

## WHAT THIS IS

Higgsfield's own prompting guide for ByteDance's Seedance 2.5, published 2026-08-13 [PUBLISHED]. Three parts: the model's stated specs, an 11-part labeled prompt structure, and a library of 10 fully worked example prompts (seaside drama, action heist, product commercial, epic landscape, noir, multi-character K-pop performance, UGC product reaction, fantasy action, horror, observational documentary), each printed in full with its settings and a short "why this combination" note, closing with a findings list ("What the Testing Shows") and an FAQ.

Stated specs [PUBLISHED]: clips up to 30 seconds; native audio (ambience, foley, score) generated in the same pass; up to 50 multimodal reference images per generation; region editing to fix one spot without a re-render; native output up to 1080p; any aspect ratio from 9:16 to 21:9.

## THE USEFUL CONTENT

**The structure.** One continuous block of text in labeled sections, in this order: GLOBAL STYLE → SCENE → CHARACTERS → LOCATION → FIRST FRAME AND BLOCKING → shot-by-shot breakdown → OPTICS → CAMERA → PHYSICS → LIGHTING → AUDIO last. The guide's own summary: "Most working Seedance 2.5 prompts follow the same shape: one visual rule at the top, one sound rule at the bottom, and everything in between broken into shots." And: "Skip a section and the output tends to fail in a specific, predictable way." In the breakdown, each shot is labeled "Shot 1", "Shot 2", and so on, with shot type and action, ending in "Hard cut" wherever a cut belongs — "Pacing gets built here, not in a separate field." A vague LOCATION is named "the most common reason a multi-shot sequence starts drifting between cuts."

**What their testing showed** (the guide's six findings, near-verbatim):

- "Reference images hold identity across cuts more reliably than a text description does" — a locked reference survives hard cuts, lighting changes, and camera moves that cause drift.
- "Genre and lighting settings do more work than most of the prompt text itself. Changing genre alone shifts pacing, contrast, and camera behavior even when the written scene description stays identical."
- "Multi-character scenes are the hardest category to keep consistent. The more faces in a single shot, the more reference material each one needs to avoid drifting into a generic face by the third or fourth cut."
- "The shot-by-shot breakdown format outperforms a single continuous scene description for anything with more than one camera angle. Vague transitions between shots are the most common cause of a sequence falling apart."
- "50 references is a ceiling worth using deliberately, not maxing out by default. A cluttered reference set with too many competing faces, props, or locations produces a less coherent result than a smaller, carefully chosen set."
- "The GLOBAL STYLE and AUDIO sections function as guardrails more than instructions. Explicitly excluding what shouldn't appear, modern artifacts, music, dialogue, prevents more failures than adding more positive description does."

FAQ adds: prompt length is "as long as the scene needs"; use one reference per element that must stay consistent; if sections are dropped, keep GLOBAL STYLE, the shot breakdown, and AUDIO.

**Devices the 10 examples share, worth copying:**

- **Named LOCKS.** Sections headed like rules: "MEMBER COUNT LOCK (critical): The group has exactly four members, never five, never six. No fifth member, no extra unnamed dancer, no background double, no duplicated or cloned member." / "STILLNESS LOCK: Both remain seated on the rock shelf for the entire video. Nobody stands, nobody hugs, nobody kisses, nobody's hands leave the blankets." Most examples close with a POSITIVE LOCKS section restating what must not change.
- **Timed event tracks for background motion.** The drama prompt schedules the sea to the tenth of a second: "1.2s, WAVE 1 strikes the forward boulders, bursting spray to 12 percent of frame height… 5.0s, WAVE 3, 8 percent, its hiss fading out just before she speaks, a relative lull holds under her line." Dialogue is placed the same way in the ACTION TIMING block: "At 5.4s she says, soft and unsteady: 'I will always love you.'" — one short line per segment, each in its own segment.
- **Blocking in coordinates, with the reverse angle spelled out.** "THE WOMAN seated screen-left, x 42%, head at y 44%. THE MAN seated screen-right, x 58%… Reverse-angle note for Segments 2, 3 and 4: with the camera crossed to the seaward side, THE WOMAN appears screen-RIGHT and THE MAN screen-LEFT. They never swap sides."
- **Lens lock per segment, in field-of-view degrees.** Noir: "LENS LOCK SEGMENT 1: 84° diagonal field of view… SEGMENT 4: 18° diagonal field of view, classic telephoto… No lens drift mid-segment." The documentary holds one 47° lens for all 30 seconds and changes framing only by stated camera distance per segment (5m, 2m, 3m, 2.5m, 7m).
- **One mechanic, stated once as a rule.** The commercial: "THE WORLD-PAINT EFFECT (critical staging): The recolor spreads only from her footfalls… Every wave travels with honest radial speed, repainting surfaces it crosses and staying." The fantasy fight: "She only cuts. She never stabs… Every cut has four parts: she pulls the sword back and her shoulder loads up, she turns her upper body and the sword sweeps forward in a curve edge first…" — with exactly five sword actions listed by timestamp, and slow motion allowed at exactly two named moments.
- **Continuity as one-way accumulation.** The knight "gets dirtier and never gets clean again," each stage listed (soot, then ash, then a scorch mark, then a nick in the blade). The UGC cookie "only shrinks… never regrowing." Noir wetness "only accumulates, never resets." The documentary's crowd count is the clock: roughly 40 people → 60 → 100 → 15–20 → 5–6 across the five segments.
- **Anti-plastic texture blocks.** The action prompt: "TEXTURE AND REALISM (critical, defeats the plastic look)… NOT 3D-render, NOT plastic CGI sheen, NOT glossy synthetic, NOT video-game look," plus named imperfections — gate weave, halation, lens breathing, chromatic aberration. The documentary uses a "BEAUTY WITHOUT RETOUCHING LOCK": skin "shows everything, visible pores, a developing sunburn, salt drying to a faint white bloom… No airbrushing, no skin smoothing, no glamour retouching, no beauty filter."
- **Colour by percentage.** Action: "60 percent cold steel-blue and gunmetal-grey… 30 percent matte black… 10 percent warm focal pop (her coral-orange hair…)".
- **Audio written as a timed soundscape, exclusions last.** Drama: "wave impacts exactly at the event track times… one distant gull cry at 8.6s. The two scripted lines are the only words. No music, no narration, no subtitles." K-pop: "Music added in post, no generated vocals, no words, no melody from the model. Mouth motion is rap cadence, not synced to specific words."

## WHAT IT MEANS FOR MAKING

This is the most complete Seedance 2.5 prompt grammar in the corpus so far, and on the load-bearing points it agrees with the other Seedance guides already distilled: references do the consistency work, not re-description; dialogue stays short and sits inside the action; audio is directed by name; exclusions are stated as named bans. What it adds that the shorter guides do not have: (1) per-segment lens locks in field-of-view degrees instead of focal-length names; (2) second-by-second event tracks that schedule background motion — waves, gusts, crowd size — with the same precision as the action, including a deliberate quiet beat under a spoken line; (3) "locks" as a named closing device — a final section that restates the invariants (cast count, geography, what only accumulates) after all the description is done.

It also shows the real prompt-length cost of a 15–30 second multi-shot piece in this grammar: the worked examples are very long, and the length is spent on timing, blocking, and exclusions, not on quality adjectives — the one place adjectives pile up is the texture blocks, and there they name specific film defects to imitate. For our own prompt writing the portable core is: labeled sections in the fixed order, one named rule per mechanic, a timed action block, a locks section at the end, audio last.

## FLAGS

- Vendor guide: Higgsfield sells access to Seedance 2.5. "Tested across multiple generations" is the vendor's claim — no test counts, prompts-per-category numbers, or failure rates are published, and the produced videos were not independently checked for this distill [PUBLISHED claims, unverified].
- The 50-reference ceiling sits against the other Seedance 2.5 guide in this corpus (Segmind), which put the practical ceiling far lower and named 8 subjects as the real limit. This guide itself warns against maxing references out; treat 50 as a stated product ceiling on Higgsfield's offering, not a working recipe.
- The specs (30s, 1080p, region editing, 50 references) are Higgsfield's claims for its own product surface; the page links no ByteDance documentation, and model behaviour may have changed since the August 2026 publication date.
- Retrieval notes [MEASURED, about this fetch]: the horror example as retrieved ends after the antagonist description — no shot breakdown or locks section was captured for it; and the fantasy example's AUDIO section came through as a one-line summary rather than prompt text, which reads like an extraction artifact. Both gaps are left as they stand, not filled in from elsewhere.
- Named films and directors are invoked inside the action prompt as style references ("Christopher Nolan's Tenet for practical altitude weight…") — quoted here as the guide's own practice, not endorsed as a rights position.
