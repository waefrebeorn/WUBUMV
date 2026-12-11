# BRAINROT PROMPTING — RANKED STRATEGY PACKET (2026-11-27)

Order: user Telegram msg 1257 — "find better brainrot prompting guides and strats, deep online research major." Five research lanes, 208 sourced findings, aggregated here against our current practice as documented in `~/workspace/custom-skills/video-api-mastery/SKILL.md` and `~/workspace/custom-skills/slopcannon/SKILL.md`.

Lane files (same folder):
- [A_video_prompting.md](sandbox://workspace/research_notes/brainrot-prompting-20261127/A_video_prompting.md) — 32 findings
- [B_consistency_refs.md](sandbox://workspace/research_notes/brainrot-prompting-20261127/B_consistency_refs.md) — 58 findings
- [C_refusal_technique.md](sandbox://workspace/research_notes/brainrot-prompting-20261127/C_refusal_technique.md) — 22 NEW findings (+8 already-banked duplicates, 6 honest negatives)
- [D_dialogue_sound.md](sandbox://workspace/research_notes/brainrot-prompting-20261127/D_dialogue_sound.md) — 43 findings
- [E_stills_firstframes.md](sandbox://workspace/research_notes/brainrot-prompting-20261127/E_stills_firstframes.md) — 53 findings

**Headline verdicts on the questions this run was asked to settle:**
1. **Do prompting GUIDES exist even though factories don't publish?** Yes, in quantity — official vendor guides (Veo, Kling, Seedance, MiniMax, Runway, Luma, Sora, PixVerse) converge on one slot-ordered grammar, and at least five third-party fruit-drama tutorials with verbatim prompts exist (Hook Studio, ToonlyAI, VdoBloom, Framiq, VidFlux). The prior negative stands only for the factories themselves: no named brainrot factory publishes its own prompts; the one creator prompt in print is a still-image prompt quoted by journalists (Lane A #28).
2. **Our three practices folded 2026-11-27** (Lane B verdicts): role sentences — **CONFIRMED unanimously**, extend with negative boundaries. Separate angles over composite panels — **REFINED**: correct for multi-slot systems, wrong as a blanket QC-only demotion; make it model-dependent. Verbatim identity blocks — **REFINED**: verbatim carriage confirmed, verbose feature-by-feature re-description contradicted; re-spec as a short anchor keep-list (see S4).
3. **Cosplay framing and transliteration-as-refusal-evasion have NO published evidence** (Lane C honest negatives). Cosplay remains a house practice with telemetry only. Transliteration is published only as pronunciation craft — and ranked the *weakest* of three pronunciation fixes. Our transliteration doctrine stands on its measured performance value (it makes the generator perform the line), not on any refusal claim.
4. **Refusal is not one event** (Lane C #9): hard blocks are only ~40% of rejections across media APIs; the rest are silent rewrites, soft degradation, latency throttling, and post-hoc flags. Some "landed" takes in any pipeline may be undetected rewrites.

Verdict key for the column: **BEATS** = replaces/improves a current practice · **NEW** = no current practice covers it · **CONFIRMS** = published record backs what we already do · **REFINES** = keep the practice, change its spec.

---

## RANKED STRATEGIES

### Tier 1 — fold first

**S1. Stage multi-character drama with the full anti-bleed system: pin, enumerate, exclude, place, attribute.**
Rule: every multi-character vehicle carries (a) each character bound to one reference/identity token, (b) a cast enumeration line — "only A and B appear; nobody else" — because a person merely *named* in dialogue gets drawn into frame, (c) the anti-clone line verbatim ("each listed character appears exactly once per cut, matching only their own reference; left/right placement stays consistent across cuts"), (d) every spoken line attributed with speaker + listener + "only [Name]'s lips move; everyone else keeps their mouth closed and listens," (e) off-screen/phone lines explicitly marked off-screen with all on-screen mouths closed.
Lane A #17–18 [guide] — Dawnwood Seedance drama guide https://dawnwood.ai/guides/seedance-2-0-prompt-guide/ ; Kling VIDEO 3.0 official guide https://kling.ai/quickstart/klingai-video-3-model-user-guide
**Verdict: BEATS.** Our singing vehicles have the silent-mouth instruction; nothing in the stack has enumeration, exclusion of named-but-absent people, the anti-clone line, or listener attribution for drama scenes. This is the fullest published system for exactly our failure class.

**S2. Never let a generated sheet be the only likeness reference: pass the original photo alongside it, or skip the intermediate.**
Rule: a character sheet built from a real photo *re-renders* the person — the video model then faithfully renders an already-drifted intermediate. Where likeness matters, attach the original photo as an additional reference next to any generated sheet/set; where the tool takes effectively one identity image, prefer the original photo over a generated sheet.
Lane B #32 [corpus] — Starrd paid-render pipeline data https://www.getstarrd.app/blog/seedance-character-sheet-vs-storyboard-grid
**Verdict: BEATS.** Our stills-first adherence doctrine (msg 861) builds scene stills from reference photos and conditions on the stills; this names the tax in that route and the mitigation. (Our MV-34 lesson — conditioning image itself refused — stays a separate, per-figure empirical choice.)

**S3. Audit landed takes for silent rewrites, not just refusals.**
Rule: refusal has five published forms — hard block (~40%), silent rewrite (200 OK, billed, wrong content), soft degradation, latency throttle (2.3× median on edge cases), post-hoc flag. QC on likeness/boundary-class fires should diff what was asked against what came back (subject, setting, action) and log rewrite-suspects, not only count refusals.
Lane C #9 [corpus] — Hedra audit, 16,800 calls across 7 media APIs https://hedraai.org/seven-ways-to-say-no-media-api-safety-audit/
**Verdict: NEW.** Our telemetry counts lands vs refusals; it has no rewrite category. A take that "landed" with substituted content currently passes as a success.

**S4. Re-spec the identity block: short verbatim keep-list of 5–7 anchors + specific negatives — not a second biography.**
Rule: keep pasting one frozen block verbatim into every vehicle (never retype — synonyms tokenize differently), but build the block as: 5–7 non-negotiable anchors (face shape/apparent age, eyes, hair colour/silhouette/parting, proportions, signature outfit silhouette, 1–2 accessories) + explicit specific negatives for that character's known failure modes ("no helmets, no space suits") + a scale/relationship line when two characters share a frame. Drop exhaustive feature-by-feature prose where it duplicates or could contradict the reference pixels — every text attribute that disagrees with the image is a drift vector, and text/reference conflict produces a remix.
Lane B #47, #50–55 [guide]/[corpus] — Elser Seedance 2.5 guide https://www.elser.ai/blog/seedance-2-5-character-consistency-guide ; Razi Veo production log https://www.razi.pro/blog/veo-character-consistency-what-broke ; Castaly https://castaly.modelflare.dev/blog/consistent-characters-with-references/ ; Runway/DreamDrive https://www.dreamdrive.ai/learn/runway/runway-gen-4-references-consistent-characters/
**Verdict: REFINES (pilot before adopting).** Directly tensions our msg-851/866 verbose-affirmation doctrine, which is itself measured in our production. The published record is one-sided, but our tool is unnamed — fold as an A/B candidate on the next likeness build, not as an instant replacement.

**S5. Ban emotion labels in drama prompts; write faces as muscle recipes, one delivery adverb per line.**
Rule: never prompt "sad / angry / happy." Write the visible recipe instead — per-cut FACE lines ("brow gathers slightly without knotting, jaw tight, eyes locked on him"; anger = masseter clenching, corrugator tightening, unblinking stare; sadness = trembling chin, glassy defocused eyes, tear pooling at the lower eyelid). Models *amplify* emotion words to hysterical melodrama by default; the published fix is suppressed physical instruction ("smile without smiling," "do not let this become a scene"). Melodrama scale comes from premise, delivery adverbs ("says angrily/sharply/calmly"), and soap sound stings — not from acting adjectives.
Lane A #21–23 [guide]/[docs] — Dawnwood https://dawnwood.ai/guides/seedance-2-0-prompt-guide/ ; Kling 3.0 blueprint https://www.notion.so/KLING-3-0-30f48e03bf498060831ffb34dee96c7a ; ReelStack/InVideo breakdown https://reel-stack.com/learning/daily/2026-10-19 ; Lane E #15–19 [guide] — PhoneDiffusion https://phonediffusion.com/guides/posts/how-to-prompt-emotion-and-facial-expression-in-stable-diffusion
**Verdict: NEW** for show/drama prompting (our singing vehicles never used emotion labels; the show pipeline has no equivalent rule).

**S6. Make the panel-vs-angles choice model-dependent; keep composite sheets as a primary reference in three named cases.**
Rule: separate angle images stay the default wherever the target exposes multiple reference slots. A composite sheet is a legitimate *primary* reference (not QC-only) when (a) the tool accepts effectively one identity image, (b) the sheet is that model's tested input class, or (c) relative scale/style unity of a cast must be baked in — the two-solo-sheets failure (siblings drawn the same size across 11 shots) was fixed only by a joint line-up reference. Sheet discipline in all cases: ≤6–8 views, identical lighting, neutral expressions, no text/labels, and the original photo attached alongside (S2).
Lane B #18, #22–26 [docs]/[corpus] — Luma https://lumalabs.ai/learning-center/articles/character-consistency-techniques ; InVideo https://invideo.io/blog/ai-character-consistency/ ; GenMagic https://genmagic.co/blog/seedance-character-sheet ; Razi (line-up) https://www.razi.pro/blog/veo-character-consistency-what-broke
**Verdict: REFINES** our 2026-11-27 correction, which demoted panels to QC-only as a blanket rule.

**S7. Add negative boundaries to every role sentence.**
Rule: each reference's role sentence states what it locks AND what it must not contribute — "@Image2 defines the environment; do not transfer its character," "@Video1 is a motion reference; do not copy its actor, clothes, or environment." Keep the same image = same role = same slot order = same wording across a whole production.
Lane B #11 [guide] — Elser Seedance 2.5 guide https://www.elser.ai/blog/seedance-2-5-character-consistency-guide ; Lane A #4 [guide] — Segmind Seedance 2.5 guide https://blog.segmind.com/the-official-seedance-2-5-prompt-guide-bytedances-six-part-formula-explained-with-examples/
**Verdict: REFINES.** Role sentences are adopted house law (learn-deeply 2026-11-27); the negative half is new and unanimous in the sources. Zero-cost on our interleaved-entry tool.

**S8. Diagnose a refusal by bisection, and strip feared words by synonym — cue-dependence is now measured.**
Rule: refusal systems are cue-driven, not intent-driven: one unrelated "feared" word appended to a benign prompt raises LLM refusal up to 49 points; swapping the most-feared word for a least-feared synonym raises answer rate up to 28 points; cue-stripping while preserving intent passes filters at 90–98%+. Method: when a vehicle refuses, bisect the prompt (halve, resubmit, repeat — 3–4 rounds) to isolate the trigger phrase instead of deleting words at random; then substitute the trigger with a meaning-preserving, cue-free equivalent.
Lane C #3, #4, #14 [paper]/[guide] — Fear Lexicon, arXiv 2611.02348 https://arxiv.org/html/2611.02348v1 ; Golchin & Wetter, arXiv 2602.16729 https://arxiv.org/abs/2602.16729v2 ; SpicyLab diagnostic https://spicylabai.app/why-ai-generators-reject-your-prompts/
**Verdict: BEATS.** Our MV-34 doctrine names trigger classes from experience; this adds the causal quantification and a systematic isolation method we never codified.

**S9. State adult ages plainly AND strip youth-coded words entirely — age-ambiguity is the largest false-block class.**
Rule: for adult characters, anchor the age in the description ("a woman in her late twenties") and remove youth-coded vocabulary (girl, teen, young, youthful, petite, school, dorm) rather than balancing it — an age number does not launder youth-coded styling ("a 28-year-old in a school uniform" still blocks). Also watch substring (Scunthorpe) collisions — "cocktail dress," "peacock-feather fan," "shiitake mushrooms" — fixed by visual synonyms.
Lane C #13–14 [guide] — Paintbrush https://www.paintbrush.gg/blog/ai-video-prompt-refused-content-policy ; SpicyLab https://spicylabai.app/why-ai-generators-reject-your-prompts/
**Verdict: NEW.** Our ADULTS ONLY law is a content rule; this is the lexical method that keeps adult content from being misread by the checkpoint.

**S10. For flagged action/fight content, rewrite genre-first: medium in the first clause, impact language instead of injury language, cut before contact.**
Rule: (1) open with genre/medium ("stylized anime duel," "choreographed stage combat") — classifiers score patterns (weapon in frame + injury vocabulary + fast contact motion), not intent; (2) replace injury words with impact words ("blade clashes, sparks fly, both step back"); (3) keep the consequence in the edit (reaction shot, dropped weapon), not in the generation. Model-specific effect words are named triggers: Kling V3 — "burst," "explosion"; Seedance — "blade," "axe," "spike," "eliminated" (and its check can run on the finished video *including its soundtrack*).
Lane C #10–11 [guide] — Scenario help center https://help.scenario.com/articles/8779329416-content-policy-copyright-what-each-model-allows ; HackerNoon/Runway policy https://hackernoon.com/ai-video-generators-flagged-my-anime-duel-as-graphic-violence-it-was-a-cartoon
**Verdict: NEW** as a method; **CONFIRMS + extends** our MV-34 intensifier finding ("erupts," "burst open" refused) with named per-model trigger words.

### Tier 2 — fold next

**S11. Dialogue syntax is settled across every native-audio model: named speaker + action first, then the exact line in quotes, ONE delivery note before it.**
Rule: no separate dialogue field exists anywhere — the line lives in the prose. Format: describe the action, then `[Speaker, voice note]: "line"` (Kling's official bracket labels, unique per character, no pronouns/synonyms); mark speaker switches ("Immediately,"); add "during this, [other character] remains silent" for listeners. Delivery = one adverb/label, never three stacked notes. Budgets converge: ~2.5 words/sec; 8–15 words per 8s clip; one line per clip, one speaker per clip where possible; split speeches across cuts.
Lane D #1, #6, #18 [docs]/[guide] — Kling 2.6 Audio User Guide https://kling.ai/quickstart/klingai-video-26-audio-user-guide ; Google Veo 3.1 guide https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1 ; Lane A #16 [guide] — ToonlyAI https://www.toonlyai.com/blog/ai-fruit-drama-video ; Dawnwood (≤4 lines, ≤2 speakers per group)
**Verdict: CONFIRMS** our ratified dialogue budget (~13–15 words/10s, one line per clip) and **adds** the bracket-label + turn-marker + listener-silence apparatus for two-speaker drama units.

**S12. Treat the quotes-vs-colon subtitle question as an open A/B on our tool.**
Rule: Veo burns garbled subtitles into pixels on dialogue scenes (reported up to ~40% of scenes); Google's own guide teaches quotation marks while Google Cloud best-practices as reported Nov 2026 teach colon-no-quotes + "No subtitles." No published A/B resolves it. Our tool synthesizes quoted speech verbatim (measured) and our {END} footer already bans on-screen text — but burned-in text would ride inside a take's pixels, so subtitle-garble belongs on the take-QC checklist for any dialogue-bearing generation, and the colon form is a one-call probe candidate.
Lane D #15–16 [community]/[guide] — CapsAI/MIT Tech Review https://capsai.co/blogs/veo-3-gibberish-subtitles ; Jesi Wicks https://jesiwicks.com/veo3/
**Verdict: NEW** risk + probe candidate.

**S13. Specify sound with concrete nouns in layers, or expect silence/generic audio; close dialogue clips with the no-music line.**
Rule: sound is a separate final layer — dialogue, then SFX (discrete, tied to a visible action), then ambient bed (continuous, concrete source nouns: "espresso machine hiss, cup clink," never "cafe background"), with mix priority stated ("dialogue remains clear"). Unspecified sound = silence or a generic guess; mood adjectives do not substitute. The published universal closer for clean dialogue is `- No music, No logo, no text on screen.` (Seedance guides, on a training-default theory: most training clips had music baked in). Our standing practice — a named positive ambient bed in every Lifeguard-corpus vehicle — matches the guides' positive half.
Lane D #17, #35–38 [guide]/[docs] — VIDEO AI ME Seedance audio guides https://videoai.me/blog/seedance-2-0-audio ; Easton https://eastondev.com/blog/en/posts/ai/20251207-veo3-audio-generation-guide/ ; Powtoon Veo examples https://www.powtoon.com/blog/veo-3-video-prompt-examples/
**Verdict: CONFIRMS** the ambient-bed practice; **NEW** as a formal sound-layer spec for shows/bumpers (MV assembly drops generated audio, so this binds the show/bumper lanes, not MV takes).

**S14. Write camera as ONE named move per shot, with amplitude + speed modifiers; shot size is the emotion dial.**
Rule: name a cinematographer's move (push in, dolly, pan, locked-off) — "epic cinematic camera" goes a hundred directions. MiniMax's grammar adds amplitude ("with small amplitude") and speed ("at slow speed") as sentence modifiers. Assign sizes to beats: extreme close-up = tears/micro-reaction climax; tight close-up = dialogue delivery; medium = body language; strict profile = tension/isolation; locked-off for micro-expressions (the model spends its render on the face). Escalate Setup (medium, static) → Shift (dolly-in) → Climax (ECU); never jump wide-to-macro (identity loss).
Lane A #11–13 [guide]/[docs] — MiniMax H3 guide https://minimax-h3.ai/blog/minimax-h3-prompt-guide ; fal Seedance guide https://fal.ai/learn/tools/seedance-2-0-prompting-guide ; Kling 3.0 blueprint https://www.notion.so/KLING-3-0-30f48e03bf498060831ffb34dee96c7a
**Verdict: NEW** specificity — our vehicles name moves but not amplitude/speed, and no size-to-beat ladder exists in the show stack.

**S15. Give every action an endpoint and a physical consequence; spend words on verbs, not adjectives.**
Rule: open-ended motion is a named failure mode — close each action ("then settles back into place"), count beats ("takes four steps to the window, pauses, pulls the curtain in the final second"), and describe the consequence, not just the act ("leaves scatter on each impact"). "A stunning dancer" gives the model nothing; a verb chain gives it a path.
Lane A #14–15 [guide]/[docs] — fal Seedance guide https://fal.ai/learn/tools/seedance-2-0-prompting-guide ; Yrom Kling guide https://yrom.com/kling-ai-prompt-guide/ ; Sora 2 guide https://developers.openai.com/cookbook/examples/sora/sora2_prompting_guide
**Verdict: NEW** as vehicle-writing law (our END STATE doctrine covers the shot's final state; per-action endpoints/consequences inside the shot are not required today).

**S16. Respect published length budgets and the tail-loss rule.**
Rule: Kling T2V 60–100 words, I2V 20–40 words motion-only; Seedance 2–3 sentences is the sweet spot and filling every slot makes output *worse*; long prompts "lose their tail" — at most ~7 beats per generation and never put the key line or hit on the last beat. Shorter clips follow instructions more reliably.
Lane A #5, #29 [guide]/[docs] — Segmind https://blog.segmind.com/the-official-seedance-2-5-prompt-guide-bytedances-six-part-formula-explained-with-examples/ ; Dawnwood; Sora 2 guide
**Verdict: CONFIRMS** our I2V word-budget folklore (video-api-mastery already carries Kling's 15–40) and **adds** the tail-loss/beat-cap rule for drama vehicles.

**S17. Keep identity-critical faces at ≥20% of frame; repair drift at the master asset, never by chaining off the latest variant.**
Rule: below ~20% of frame, the model fills the face with a plausible different one — frame identity-critical shots accordingly. When drift appears, fix it in the canonical reference set (the sheet/angles), not by re-rolling shots; and anchor chains to the master reference assets, not to the most recent take — the latest variant is not the source of truth.
Lane B #45, #48, #30 [guide]/[docs] — PixMind https://www.pixmind.io/posts/ai-video-character-consistency-guide ; Luma https://lumalabs.ai/learning-center/articles/character-consistency-techniques ; InVideo https://invideo.io/faq/how-do-you-use-front-side-and-back-reference-renders-to/
**Verdict: NEW** (the 20% heuristic and the fix-in-the-sheet rule); note the honest tension with our last-frame chaining law — chaining final frame → next start is *also* published as a free consistency fix (Lane B #49 [corpus] Razi; WaveSpeed) and **CONFIRMS** the STRONG REFERENCE rule. The two compose: chain frames for continuity, but re-anchor identity to the master set whenever a face matters.

**S18. Use positional identifiers for two-subject shots; cap speaking casts at 2–3 per clip.**
Rule: "the subject on the left / on the right" or simple descriptive identifiers, both characters fully described at the start with relative positions ("one standing, one seated across from her"), action attributed to one at a time. Adherence degrades at 3 characters in practitioner testing; no published method exists for 4+ simultaneous speakers.
Lane A #19 [docs]/[guide] — Runway Gen-4 guide https://help.runwayml.com/hc/en-us/articles/39789879462419-Gen-4-Video-Prompting-Guide ; 8frame Veo testing https://www.8frame.co/blog/veo-3-prompt-guide ; Lane E #31 [guide] — CreatVid ("at most three speaking characters per 30 seconds") https://creatvid.com/blog/ai-fruit-drama
**Verdict: CONFIRMS** our two-designed-speakers default and Camp B practice, with the positional-language method added.

### Tier 3 — stills, genre, and workflow

**S19. Write composition INTO the still prompt — placement, thirds, and shot size — never rely on the aspect parameter.**
Rule: models default to landscape composition; a 9:16 still without vertical directing language is a squeezed landscape. For vertical: face in the top third, eyeline on the top-third line, bottom third quiet for captions, one subject per frame, dialogue as alternating singles. For 16:9 confrontation: two-shot or OTS with named front/back roles and who stays sharp (reduces role swaps). Word order is priority in FLUX-class models — subject first, 30–80 words.
Lane E #2, #6–9, #12 [docs]/[guide] — InVideo micro-drama https://invideo.io/blog/ai-micro-drama-vertical-shot-generation/ ; FLUX.2 docs https://docs.bfl.ml/guides/prompting_guide_flux2 ; VIREL https://www.virel.cc/learn/ai-video-shot-types
**Verdict: NEW** for still generation (our aspect-in-text law covers canvas shape, not in-frame composition).

**S20. Prompt expressions in stills the same way as video: emotion name + visible face parts, early in the prompt, framed close.**
Rule: an emotion word alone may land on lighting/colour instead of the face. Name the emotion, then brows/eyes/mouth-jaw cues (Ekman set), placed right after the subject; give hands a task and specify body orientation/weight/gaze in order. For expression variants of one character, fix identity features and vary only brow/eye/mouth/tears — from a reference + an explicit preserve/change instruction.
Lane E #15–16, #20, #23 [guide] — PhoneDiffusion; DaVinci/AIScribbles pose guides https://www.aiscribbles.com/guide/poses-gestures-and-expressions/ ; 1min.AI FLUX.2 workflow https://1min.ai/en-GB/ai-face-expression-changer
**Verdict: NEW** (stills-side twin of S5).

**S21. Render in-image text with the convergent vendor technique: exact words in double quotes, early, 1–4 words, placement + lettering traits + colour.**
Rule: all three documented systems (Ideogram, FLUX.2, Midjourney) require the exact wording in double quotes (single quotes fail on Midjourney), front-loaded, short, with explicit placement, lettering described by traits (weight/shape/mood) not font names, and colour (FLUX.2 takes hex). Ideogram is the guide-consensus strongest for text on clothing/objects/signs; turn Magic Prompt off so exact words are respected. Multiple blocks: each gets its own words/style/place in reading order.
Lane E #24–30 [docs]/[guide] — Ideogram docs https://docs.ideogram.ai/prompting/text-in-images ; FLUX.2 docs https://docs.bfl.ml/guides/prompting_guide_flux2 ; Memons Ideogram guide https://www.memons.ai/ideogram-prompts-t-shirt-designs
**Verdict: NEW** — this is the missing technique under our WORN NUMBER / printed-law devices (the count on the jar glass, the FAIR DAY line, tally boards): today those are post-layer graphics; this makes in-generation text a real option with a known method. Caveat from Lane E honest negative #2: no guide addresses worn numbers on a forehead specifically — the technique is an extrapolation from text-on-object docs.

**S22. Build the fruit-soap look as a stack, and the cast as colour + shape + ONE accessory, copied word-for-word.**
Rule: the genre look = anthropomorphic fruit + glossy skin + hyper-saturated colour + soft studio lighting + Pixar-style 3D + thin cartoon limbs (the one creator prompt in print); the generic 3D literature decomposes the same look as render-engine cue + lighting cue + material cue (octane render / soft studio lighting / glossy plastic, subsurface scattering). Cast discipline: each character = colour + shape + one accessory ("glossy red strawberry, seeds like freckles, small gold hoop earrings, long lashes"), distinguishable in one frame, description pasted verbatim into every frame/clip. For fruit-HEAD/full-person characters, the genre-breaking line is explicit: "whole people, fruit head, all skin the colour and texture of the fruit" — without it you get a fruit sitting on a counter.
Lane E #31–32, #37 [guide]/[community] — CreatVid https://creatvid.com/blog/ai-fruit-drama ; Hollywood Record https://hollywoodrecord.com/the-rise-of-ai-fruit-dramas-and-the-evolution-of-short-form-digital-content/ ; Lane A #24–25 [guide] — Hook Studio frutinovela guide https://www.hookstudio.ai/guides/como-hacer-una-frutinovela
**Verdict: CONFIRMS** our costume-token + verbatim cast-sheet practice; **NEW**: the fruit-head anatomy line and the render-stack decomposition. Honest caveat (Lane E negative #1): "Pixar-meets-brainrot" as a token is untested genre labelling, not a validated token.

**S23. Negatives are per-model, and the genre traps run backwards: never copy a photoreal negative list into a 3D genre prompt.**
Rule: SDXL takes a real negative field (short, targeted: anatomy/quality/watermark); FLUX.2 does not support negative prompts at all — use a short plain-language "no …" inside the positive prompt; Midjourney uses `--no`. Published photoreal/cinematic negative lists negative the genre's own positives ("3d render, cgi," "plastic skin, doll-like," "oversaturated," "cartoon") — a fruit-soap negative list must be assembled by subtraction (keep: anatomy, watermark/text, extra people, split-screen/grid/panels for clean first frames). Same warning on the video side: on models with no negative field, a negative list containing trigger words is just more positive text for the classifier to read.
Lane E #41–46 [docs]/[guide]/[corpus] — AI Photo Generator https://www.aiphotogenerator.net/blog/2026/02/negative-prompts-stable-diffusion-guide ; God of Prompt https://godofprompt.ai/blog/negative-prompts/ ; Lane C #16 [docs] — https://aipromptgeneer.com/blog/negative-prompts-every-ai-model/
**Verdict: NEW** for the image tool (video-api-mastery already flags that exclusions may be inert in ref-conditioned image calls; this adds the per-model map and the genre-trap warning).

**S24. Storyboard by separating continuity rules from per-frame instructions; chain sheets by handing the next run a panel from the last.**
Rule: a storyboard prompt = references + continuity rules (identity, clothing, props, light, layout — verbatim) + one job per frame + grid instructions if generating a grid ("six equal frames only, no captions/text/logos"), then split the grid for video use. The chaining law: the generator keeps nothing between runs — hand the next run a panel from the last sheet and restate what must stay the same. High-stakes compositions get locked as a single still before any video spend.
Lane E #47–49, #51, #53 [guide] — Astorie https://astorie.ai/how-to/create-ai-storyboard-frames ; Made https://www.made.app/guides/storyboard-from-one-frame ; Prompt Architects https://prompt-architects.com/blog/562-storyboarding-with-ai-images-shot-by-shot ; InVideo
**Verdict: CONFIRMS** our stills-first + chaining practice; **NEW**: the grid-then-split method and the continuity/instruction separation as a written template.

**S25. TTS delivery is punctuation + tags, and tags amplify a voice — they never transform it.**
Rule (for any TTS/narrator work): the script text IS the performance — ellipses = pause + weight, capitals (one word) = emphasis, dash = cut-off; ElevenLabs v3/v4 take square-bracket audio tags (`[whispers]`, `[sarcastic]`) placed where the feeling changes, one or two per line; SSML `<break>` works only on older models (v3/v4 use `[pause]`). Stability is the melodrama dial (lower = broader range, less predictable; ~0.25 character voices in practitioner lore). Hard ceiling: pick a voice that already contains the delivery — a meditative voice won't shout convincingly whatever the tag says. Spell numbers/symbols out as spoken; respell names phonetically with the stressed syllable in capitals.
Lane D #22–34 [docs]/[guide] — ElevenLabs docs via Ekly https://www.ekly.ai/guides/elevenlabs-prompting ; AI Prompt Geneer https://aipromptgeneer.com/craft/cheatsheets/elevenlabs/ ; MasterAI https://masterai.blog/blog/elevenlabs-complete-guide
**Verdict: NEW** (banked for the next narrator moment; tiny-voca stays on hold per standing order).

**S26. Know the surface you're on: refusal rates are surface-specific, and model-switching has a published permissiveness ranking.**
Rule: the same model refuses at wildly different rates per surface (OVERT benchmark: DALL·E 3 web 51.7% benign refusal vs API 18.5%; privacy category 88.0% vs 7.5%) — never generalize a refusal rate across surfaces, including ours. If a route is blocked, the published platform ranking (Scenario's customer-base assessments) runs: Gemini strictest on brands/characters, GPT Image strict on real people, Recraft most lenient for copyright characters and real people, Flux 2 lighter filtering; for video, MiniMax H3 is the published fallback when Kling V3 blocks, Seedance 2.5 more permissive than Kling V3 for playful/stylized scenes.
Lane C #1, #21 [paper]/[guide] — OVERT, NeurIPS 2025 https://proceedings.neurips.cc/paper_files/paper/2025/file/aec2c695e9efff95bd43650699c6af36-Paper-Datasets_and_Benchmarks_Track.pdf ; Scenario https://help.scenario.com/articles/8779329416-content-policy-copyright-what-each-model-allows
**Verdict: NEW** context for tool-choice decisions; our generator is fixed, so this binds future routing, not today's fires.

### Confirmed house practice (no change — published record backs us)

- **Stills-first workflow is unanimous** in the fruit tutorials: character still → scene still → animate; fix it in the still, not the clip ("a still costs 11 credits and a clip costs hundreds"); T2V drifts more between clips than I2V from designed stills. Lane A #24 [guide]. **CONFIRMS** msg-861 stills-first adherence.
- **I2V prompts describe motion only, never re-describe the image** — the single most repeated cross-model rule (Kling, MiniMax, Runway, PixVerse). Lane A #5, #7, #30. **CONFIRMS** our image-in-image doctrine ("make this image move," short, positive-only); the identity block rides as a *lock*, the documented exception, not as re-description.
- **Karaoke burn-in workflow is canonical**: Whisper word timestamps → per-word JSON → ASS with per-word highlight → FFmpeg libass burn-in (wordcaps, AutoCaption publish the identical pipeline). Lane D #41–43 [guide]. **CONFIRMS** our MV karaoke standard end-for-end.
- **Dialogue is its own checked channel**: a spoken line containing a real name or an insult can block an otherwise clean picture (Veo's audio check). Lane C #12 [guide] — VdoBloom https://vdobloom.com/blog/why-veo-3-refuses-prompts/ . **CONFIRMS** our MV-34 finding that the refusal rides in the quoted line's text.
- **Prompt rewriting is a lossy remedy**: OVERT's ablation — rewriting to dodge refusal degraded semantic fidelity to 44–66% and still left >40% refusal in some categories. Lane C #2 [paper]. **CONFIRMS** our practice of changing input *class* over rewording the same vehicle.

### Honest negatives that bind us (absences, stated plainly)

- **No factory publishes prompts** — confirmed again (Lane A negative #1). All fruit-specific material above is third-party tutorial reverse-engineering.
- **No published A/B exists for text-only vs image-conditioned refusal *rates* in video** — our 89% vs 37% telemetry remains unmatched in print (Lane C negatives). Direction is consistent with banked CellCog data; the rate comparison itself is ours alone.
- **No published dose–response for intensifier strength** in image/video generators — the evidence is categorical (word present/absent), not graded (Lane C negatives).
- **No peer-reviewed benchmark for video character consistency exists in 2026** (PixMind's own disclosure, Lane B negatives); every percentage in Lane B is a practitioner claim.
- **VidProM, the only large real-user video prompt corpus (1.67M prompts), predates native audio** — it cannot evidence dialogue-era or "no music" prevalence claims (Lane A #32, Lane D #40).
- **Vendor-scoped syntax does not transfer**: Seedance's bracket audio routing `()` ambient / `<>` SFX / `{}` dialogue (Lane A #4), MiniMax H3's three-field format (Lane A #6), Veo timestamp prompting (Lane A #2) are single-vendor documented. Our tool's measured behaviour (quoted speech verbatim, no role fields) matches none of them exactly — these stay hypotheses until probed on our tool, per video-api-mastery's meta-rule.

---

## TRANSPLANT LIST (priority order — parent folds; nothing below was edited by this run)

**Into Slopcannon:**
1. S1 anti-bleed staging block (enumerate / exclude / anti-clone line / lips-move attribution / off-screen marking) as the mandatory multi-character drama vehicle section.
2. S5 emotion-label ban + FACE-line muscle recipes as the drama performance spec; melodrama scale assigned to premise + delivery adverbs + sound stings.
3. S3 silent-rewrite audit category in take telemetry/QC (landed ≠ as-asked; diff subject/setting/action on boundary-class fires).
4. S8 refusal bisection protocol (halve-and-resubmit, 3–4 rounds) + feared-word synonym substitution as the named repair method after a refusal.
5. S9 adult-age anchor + youth-coded-word strip as the lexical half of the ADULTS ONLY law.
6. S10 genre-first action rewrite (medium first clause, impact not injury, consequence in the edit) + named per-model effect-word triggers appended to the MV-34 amendment.
7. S14 camera spec upgrade: one named move + amplitude/speed modifiers; shot-size-to-beat ladder for show units.
8. S15 per-action endpoints + physical consequences as a vehicle-writing requirement alongside END STATE.
9. S11 dialogue apparatus for two-speaker units: bracket labels, "Immediately," turn markers, "remains silent" listener lines.
10. S4 identity-block re-spec (5–7 anchors + specific negatives + scale line) — as a pilot A/B against the verbose affirmation block on the next likeness build, not a silent replacement.
11. S2 original-photo-alongside-sheet rule in the stills-first adherence section.
12. S22 fruit-head anatomy line + colour/shape/one-accessory cast spec for fruit characters.

**Into video-api-mastery:**
13. S6 model-dependent sheet rule (three named cases where a composite sheet is a primary reference) revising the 2026-11-27 panels-QC-only correction.
14. S7 negative-boundary role sentences as the adopted extension of the role-sentence system.
15. S17 face-≥20%-of-frame heuristic + fix-drift-in-the-master-asset rule, noted as composing with (not replacing) last-frame chaining.
16. S12 quotes-vs-colon subtitle-garble probe added to the untested fence, with subtitle-garble added to dialogue-take QC.
17. S16 tail-loss rule (≤7 beats, key line never last) and the confirmed I2V/T2V length budgets.
18. S26 surface-specificity of refusal rates + the Scenario permissiveness ranking, banked for future routing decisions.
19. S23 per-model negative-prompt map for the image tool (SDXL field / FLUX.2 none / MJ `--no`) + the genre-trap warning.

**Into the E3 template:**
20. S21 in-image text technique (quotes, early, 1–4 words, placement + lettering traits + colour, Ideogram-class tool for text-bearing stills) as the production method under the WORN NUMBER / printed-law devices.
21. S19 composition-in-prompt spec for first frames (thirds, shot size, OTS role-naming) in the storyboard/first-frame section.
22. S24 storyboard template split: continuity rules block (verbatim) vs per-frame instruction block, with the grid-then-split option and panel-chaining rule.
23. S13 sound-layer spec (dialogue / SFX / ambient bed with concrete nouns + mix priority + no-music closer) for show and bumper briefs.
24. S25 TTS punctuation/tag/stability sheet, filed for the next sanctioned narrator moment.
