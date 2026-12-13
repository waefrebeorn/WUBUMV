# Owen Doerr — "Lifeguard" (Flick Residency, Summer 2026) — lilypad study 2026-11-19

Node: Owen Doerr — "Lifeguard" — https://flick.art/blog/ai-music-visualizer
Rotation position: hop 2 from Dr. Dreams (category cross: prompt-transparent production → prompt-corpus discipline). Chain: Dr. Dreams (hop 1) → Owen Doerr / Lifeguard (hop 2) → hop 3 banked below, then FORCE-JUMP.
Sources read in full (2026-11-19): Flick "AI Music Visualizer" (the node's own page), Flick "AI Movie and Film Generator" (reads all 161 Tusk Hunters + all 69 Lifeguard clips; publishes four Lifeguard prompts verbatim), Flick "36 Seedance Prompts" (publishes the underwater Lifeguard prompt verbatim + the 2,043-prompt Seedance corpus counts), Flick drama guide (1,527 prompts / 17 films; Lifeguard listed with 183 canvas generations), Flick "AI Movie Poster Generator" (the Lifeguard title-embossed-into-the-set prompt verbatim), Flick horror-ideas page (the Lifeguard window/screen beat), Flick 35mm-look guide (the Lifeguard beach plate prompt verbatim + the "reuse one look line" step credited to Doerr). social.search returned no usable posts for Doerr; no social accounts were found or claimed. The film's own Flick page had no extractable text via the fetcher — every prompt fact below comes from Flick's published guides reading the public canvas, the same evidence class as the Dr. Dreams study.

## Who / what
- 4:35 short, Summer 2026 Flick Residency. Cut from **69 generated video clips**; 183 total generations on the canvas (video + images + voice). Video models: Seedance 2.0 for 66 of the 69 clips (canvas also lists MiniMax H3, GPT Image 2, Nano Banana Pro).
- Story: brothers Joe and Benji sit out a giant sandstorm inside a sealed metal chamber, while a memory of the lifeguard from Benji's childhood pulls at him. Two worlds alternate: the chamber in the storm (present) and the beach (remembered).
- It is NOT a music video — it is a drama/horror short. That is the point of the node: its prompt discipline is what a whole film looks like when the "no music" rule is treated as a header, not a hope.

## The prompt anatomy (the find)
Every Lifeguard shot prompt is built from the same fixed parts, in the same order:

1. **GLOBAL SETTINGS header** — duration, aspect ratio, the music negative, and a NAMED ambient sound bed, all in the opening lines of every prompt (short form: duration + "no background music, no score" + "ambient sound effects only" followed by the shot's specific sounds — sandstorm roar / wind / sand rattling the chamber; or waves / wind / a tower flag stirring).
2. **Start frame, preserved exactly** — the opening image is cited and the prompt orders it preserved as the shot's first frame.
3. **One job per reference** — each cited image gets exactly one verb-led job (sets the setting / sets the prop / is the character), the pattern Flick's Seedance guide generalises from this corpus.
4. **Camera lock** — locked-off and static, with the forbidden moves named; movement is assigned to the action, not the camera.
5. **Strict hex palette** — the colour grade is a list of hex codes with an explicit "no colours outside this palette" lock (see the two world-palettes below).
6. **MOTION section, timed** — a single timed block (e.g. 0–6s) of one-event sentences; dialogue shots add the audio file to sync to (below).

## Counted habits (Flick's canvas counts, not anecdotes)
- **69 of 69** prompts open with the duration and rule out background music / score.
- **68 of 69** fix the colour grade with a hex-code palette. (The single exception is not identified in any published guide — the discipline is 68/69, not a blind template stamp.)
- **62 of 69** lock the camera.
- **15 of 69** cite a character sheet by name — far lower than Catch Out's 22 of 29, because much of Lifeguard is chamber, storm, hands and props with no face to lock; citation follows need, the header does not.
- Corpus context: across 67 Flick films, 1,679 of 4,096 video prompts (41%) rule out music; in the drama corpus, 696 of 1,527 (46%); in the Seedance corpus, reference-to-video prompts say no music 79% of the time vs 25% for image-to-video. Lifeguard's 69/69 is the extreme end of a reference-to-video discipline, not a quirk.

## The node's question, answered
*What does 69/69 buy that Catch Out's 12/29 does not, and is the named-positive-sound variant stronger?*
- 12/29 is a per-shot decision, re-made (and forgettable) on every prompt; the shots that omit it are exactly the shots where a model-added score can slip in. 69/69 moves the rule into the GLOBAL SETTINGS header alongside duration and aspect — the three things no prompt is allowed to lack — so there is no prompt left to forget it on.
- The named-positive variant is not an alternative to the negative, it is its completion, and Lifeguard systematises it: every header pairs the negative with a specific ambient bed for that shot (storm roar vs waves vs a faint magical shimmer before a door CLANG). Dr. Dreams' best single prompt ("no music, just footsteps and diesel hum") is, in Lifeguard, simply the house form. Negative alone leaves a vacuum the model fills; negative + named bed fills it first.

## The two palettes are the world code
- **Chamber / storm (present):** deep teals and cool greys (six hexes from near-black teal to mid grey) plus warm amber and burnt sienna reserved for storm-light. The lifeguard's swimsuit is specified in the SAME burnt sienna hex (#BE704A) as the storm accent — the memory's central figure is colour-rhymed with the present's threat.
- **Beach (memory):** a five-hex bleach-bypass palette — bright aqua sea, dusty coral, warm sand, hazy sky blue, bleached white — introduced in the beach plate prompt with the look named first ("washed out warm film with a bleach bypass cross processed look… dreamlike remembered mood") and the exact hex list attached. Flick's 35mm guide turns this into a general step credited to Doerr: keep your look as one line and reuse it in every prompt so a long film cannot drift shot by shot.
- A palette switch IS the world switch: no transition effect is needed when the grade itself tells the audience which time they are in.

## Shots that teach the method
- **The storm exterior (6s, locked):** the chamber sits sealed and unmoving while the storm does all the moving — sand thickening and thinning but never clearing. Locked camera + hostile motion outside = the "everything alive in the shot is the storm" rule.
- **Hand, amulet, door (6s, locked):** all movement is assigned to three named things in order — the amulet's glow building then vanishing from the palm, the hand re-gripping the red bar, the hard push as sand blasts inward. A locked frame can still carry a three-beat action if each beat owns one object.
- **The dialogue shot (5s, locked):** the two lines are delivered as ONE combined audio file with a one-second gap of silence built into the file, and the prompt orders the mouth synced to it precisely; the performance is written as a held state (flat, sedated, a barely-there tightness around the eyes) with the silence between lines directed as part of the take, not an edit.
- **The underwater shot (12s):** the camera is locked-off — no pan, tilt or zoom — yet the whole rig sinks straight down for the full shot. The lifeguard ring splashes onto the surface, dips barely below the waterline and rides high, never sinking; the lifeguard dives in from frame left and grows toward the lens while the surface and the ring recede above. A locked camera can still travel on ONE axis if the axis is named and every other move is ruled out.
- **The horror beat:** a hand flickers against the chamber's one window for an instant — and then the window turns out to be a screen. Threat shown for a frame, not a scene; the doubt (what is outside? what is real?) does the work.
- **The title in the set:** the hatch door carries the film's title embossed in copper with exact casing specified letter by letter, a reframe prompt that goes front-on, keeps a sliver of the amber window at frame right, and crops the floor clutter out — key art and set are the same object, made on the same canvas.

## Took (mechanics only)
1. **THE HEADER IS THE CONTRACT.** Put the non-negotiables — duration, aspect, music negative + named sound bed — in a GLOBAL SETTINGS block at the top of EVERY prompt, not in the shots that happen to remember them. A rule that lives in a header cannot be forgotten on take 47. (WuBu transfer: our {END}-footer family gains a header twin — the locks a take must never lack belong at the top, where the model reads first.)
2. **NEGATIVE + NAMED POSITIVE, ALWAYS PAIRED.** "No music" alone leaves a vacuum; "no music, ambient only: [this shot's two or three sounds]" fills it first. Same shape for any banned thing: name what replaces it.
3. **PALETTE AS WORLD CODE.** Two worlds, two strict hex palettes, "no colours outside this palette" — the grade switch carries the world switch, and one hex deliberately rhymes across both worlds (the swimsuit = the storm accent) to bind them. Directly usable for MV world-hopping: assign each world a palette object at plan stage, hand it over the cut like colour state (corroborates the long-term-spatiotemporal study's "carry state across the block boundary").
4. **LOCK THE CAMERA, ASSIGN THE MOTION.** 62/69 locked; when a shot must move, it moves on ONE named axis (the sinking rig) with every other move ruled out. Motion belongs to named objects in named order.
5. **THE GAP IS IN THE FILE.** For two-line dialogue, build the pause into the audio asset (one combined file, one second of silence inside it) and sync to the file — timing that lives in an asset survives regeneration; timing that lives in prose does not. (Transfer note: Muse's video tool takes no audio file; the portable half is WuBu's own — bake pauses into the measured word grid / take plan, never hope a prompt's "then a pause" lands.)
6. **ONE JOB PER REFERENCE.** Each cited image gets one verb-led job and nothing else; a reference asked to do two jobs does neither reliably.
7. **SHOW THE THREAT FOR A FRAME.** The hand at the window is an instant, then the window itself is revoked. One-frame wrongness + a revoked certainty beats a held reveal — a bumper/hook device for MV cold opens under the FIRST-3 BLAM rule (the hit is the flicker, the hook is the doubt).
8. **REUSE ONE LOOK LINE.** The look is one reusable line/block pasted whole into every prompt of a world — drift is what happens between prompts that each paraphrase the look.

## Adjudicated OUT / not adopted
- Flick as a platform/tool (discipline transfers; pipeline stays Slopcannon/FFmpeg).
- Seedance lip-sync to a supplied dialogue audio file as a mechanism (Muse's video tool takes no audio; the gap-in-the-file principle transfers to the word grid, the conditioning does not).
- Generated voice / model score in any form (standing law: the user's Suno track is sole master audio; WuBu mutes clip audio regardless — the header discipline is adopted as prompt hygiene and as a gate-checkable contract, not because our takes ship their audio).

## Honest scope
Lifeguard's own film page returned no extractable text; the film was not watched. All counts and prompt texts are Flick's published readings of the public canvas (guides dated Oct 2026, canvases read 2026-10-17 / 2026-10-29), archived takes included — the same caveat Flick attaches to Catch Out. Four Lifeguard video prompts + the beach plate + the title-door prompt were read verbatim; the other 65 prompts are known only through Flick's counts. No Doerr social accounts were found (social.search: no usable results); none are claimed. The 68/69 palette exception is real and unexplained in the sources — recorded as a gap, not smoothed over.

## Today's rotation theme + banked form idea
Theme: **the header is the contract — hex-palette world-coding and the locked camera** (rotating away from the timed-beats / prop-product-shot theme of the Dr. Dreams run).

**THE BUOY** — blind draw "buoy" (secrets.choice from a ban-filtered pool; "buoy" appears in neither BAN_LIST.md nor any prior banked form). One lifeguard ring buoy is the continuity object for a whole MV: it floats on the surface in every world and NEVER sinks. Beach world: it bobs at the waterline. Underwater beat: the camera sinks away from it, the buoy receding above, silhouetted against the light — the seam is the growing distance, not a cut. Chamber/storm world: the same ring, embossed in copper on the door. The buoy is the surface-locked witness: worlds change, depths change, the ring stays at the top of the water. Lifeguard's own underwater prompt is the proof of concept (ring rides high, never sinks deep, while the locked rig descends). Test as a still-chain pair before volley use.

## Kevin Bacon hop (hop 3 — CHAIN CAP, after this node FORCE-JUMP)
**Alan Xiao — "Tusk Hunters" (Flick Residency, Summer 2026)** — https://flick.art/tools/ai-film-generator
Category cross: single-language header discipline (Lifeguard, English) → bilingual prompt architecture + layered sound design. Evidenced in today's sources: Flick's film-generator page reads Tusk Hunters and Lifeguard as its paired study — all 161 clips of Tusk Hunters (10:44) against all 69 of Lifeguard. Xiao writes his prompts in Chinese with the dialogue in Russian; 96 of 161 prompts give shot size and camera move their own headings; 130 of 161 cite a reference image by name; his sound design is written in three layers (bottom / middle / top) with the no-music rule stated in the sound section ("no score, no dialogue" as a layer spec, not a header). Model split: Seedance 2.0 ×110, Seedance 2.5 ×19, Kling 3.0 4K ×18. Use: what a prompt header becomes when it grows into a full shot-list page — headings, layered sound, and a second language as the prompt's working language. Not in SOURCES.md or LILYPAD_ROTATION.md as a studied/banked node before today; not a BAN_LIST endpoint. Chain: Dr. Dreams (hop 1) → Owen Doerr (hop 2) → Alan Xiao (hop 3) — **chain cap reached; the run after Xiao must FORCE-JUMP to a new branch.**
