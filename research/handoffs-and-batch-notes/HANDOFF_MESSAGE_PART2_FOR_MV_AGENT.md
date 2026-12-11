# Copy-paste message, PART 2 — for the agent taking over WuBu music video production

---

This is PART 2. You already have Part 1 and the playbook (`musicvideo/THE_WUBU_MV_PLAYBOOK.md`). Everything in them still stands. Part 2 goes deeper on the exact places agents fail, with the templates, the filled-in examples, and the outside research checked against our own production record on 2026-12-04. Where Part 2 and the playbook differ in wording, the rule is the same — Part 2 just says it the way that works.

## 1. WHY THIS JOB IS HARD — THE FOUR BREAKS

Every multi-tool music video pipeline breaks in the same four places. Know them before you fire anything:

1. **The singer changes face between shots.** Every clip is a separate generation; across 30–40 shots the jawline, hair, and jacket drift. Counter: section 2 below — the whole consistency system exists to kill this one break.
2. **Nobody is actually singing.** General video models do not lip-sync your track. They make a mouth that approximates singing. Counter: section 4 — our lineup pipeline is the fix, and it is not optional.
3. **Clips last seconds; the song lasts minutes.** A 3-minute song at 5-second takes is ~36 generations before re-rolls. Counter: the budget math in section 6 — plan the count before you plan the scenes.
4. **The cut ignores the beat.** The generator does not know where your chorus starts. Counter: the lyric timeline is built at intake and every cut is placed from it. If you are scrubbing and guessing, you skipped intake.

## 2. CHARACTER CONSISTENCY — THE UPGRADED SYSTEM

Part 1 said: frozen verbatim identity block, stills first, pilot the route per figure. Here is the working form of it, confirmed by outside practice (a commercial character-consistency toolkit measured its regeneration rate falling from ~60% to under 15% using exactly this split):

**Split every prompt into two blocks:**

- **THE STYLE BLOCK — locked, identical in every prompt for the whole video.** Physical description down to small details (a mole, a lip shape, a scar — small fixed details are anchors). Exact clothing: fabric, cut, accessories. Hair: length, texture, part. Lighting and colour palette of the character's world. This block is written ONCE, frozen, and pasted word-for-word forever. Never paraphrase it. Paraphrase is drift.
- **THE ACTION BLOCK — the only thing that changes per shot.** One action. One camera move. The duration. Nothing else changes.

**The reference pack, built once per character before any video fires:**
- One front-facing portrait: clean light, simple background, face fully visible, no sunglasses, no heavy filter, **mouth closed or neutral** (a neutral mouth gives singing takes the most to work with).
- One three-quarter view. One full-body view. (This is the 3–4 angle stills rule from Part 1, with the mouth note added.)
- Fix every flaw in the stills BEFORE animating. A blurry hand or a soft face in the input still gets worse in motion, never better. If the still is not right, the take cannot be right.

**Image-to-video discipline (this is where most agents waste half their budget):**
- When a still is the input, **prompt the motion only.** The image already supplies the subject, the set, and the light. Re-describing the image in the prompt confuses the model and fights the conditioning. Motion, camera, duration, aspect — that is the whole prompt, plus the style block when the tool takes text and image together.
- **Start each new shot from its own key frame.** The further a clip runs from its first frame, the more the model invents. Short clips, each starting from an approved still, chained last-frame → first-frame (Part 1). For a shot that must land somewhere specific, give it a start frame AND an end frame and prompt only the journey between them.
- When you need an angle you have no still for: reference-to-video with the same reference set (front + three-quarter + full-body), the same set for every shot in the scene. Never mix different reference sets mid-scene.

## 3. PROMPT CONSTRUCTION — THE SLOT ORDER AND THE FILLED EXAMPLE

The major model makers' own guides (Kling, Veo, Runway, Sora — checked 2026-12-04) all converge on the same prompt shape. It matches our house build; here it is as a checklist you fill in order:

1. **Subject** — who or what, with the 2–3 details that never change (or the full style block).
2. **Action** — ONE verb, in beats. One action per shot. One camera move per shot. Two short clips cut together beat one long clip asked to do two things.
3. **Setting** — place and time of day, as concrete nouns.
4. **Camera** — shot size and the one move.
5. **Light** — source, direction, colour.
6. **Style** — the look, last. What leads the prompt is what the model weights most; style never leads.
7. **Duration + aspect in words** — "exactly 5 seconds, 16:9 landscape" (Part 1 — this is our measured tool contract).

**Word rules that the vendor guides and our record agree on:**
- **Concrete nouns beat adjectives.** "Golden hour on a rooftop, laundry lines behind her" generates. "A beautiful cinematic scene" does not.
- **Do not count in prompts.** Video models are not sensitive to numbers — "three dancers" is a wish, not an instruction. If a count matters, it is enforced at QC by counting frames (playbook G6), never trusted to the prompt.
- **Keep words off the screen.** Quotation marks and written text in a prompt get rendered as text in the frame. Dialogue goes in the closed dialogue form from Part 1, never as quoted text floating in a scene description.
- **Describe the look and the motion, not the lyrics.** The song is lined up later; the prompt's job is the performance.

**A filled example (singing take, image-conditioned):**
- Inputs: [frontal still, three-quarter still] + text:
- "STYLE BLOCK (frozen): A woman in her early thirties, West African, deep brown skin, short black twists pulled back, a small mole on her left cheek, wearing a rust-red denim jacket over a black tee, silver ring on her right hand. Warm tungsten light, teal shadows, small club stage.
- ACTION: She leans into the microphone and sings the chorus line, head moving with the beat, eyes on camera. Camera: medium close-up, one slow push-in. Exactly 10 seconds, 16:9 landscape." + the house footer.
- Note what is NOT in it: no adjectives doing the work of nouns, no counts, no quoted text, no second action, no second camera move, no re-description war with the stills.

**A filled example (image-to-video, motion only):**
- Input: [the approved still] + text: "She turns her head toward the window and her smile fades slowly. Camera holds, then a gentle push-in. Subtle movement throughout. Exactly 5 seconds, 16:9 landscape." That is all. The still already said everything else.

## 4. LIP SYNC — THE TRUTH, AND WHY OUR PIPELINE IS THE ARCHITECTURE

Checked against the current tool landscape (December 2026):

- **General-purpose video models do not sync to your song.** In published music-video-specific tests, word-level lip accuracy scored roughly: Veo 7/10, Kling 6/10, Pika 6/10, Runway 5/10, Luma 3/10 — and those scores mean "mouth approximates singing," not "mouth sings your words." Runway has no music lip-sync system at all; Luma has no lip-sync feature. If your plan is "the generator will sing it," your plan is the failure.
- **Dedicated singing/lip-sync tools exist** (phonetic-analysis engines that take a character image + the finished song) and their makers claim ~90% sync — but they are paid subscription services. **Paid routes are closed (Part 1, Law 2).** Do not build a plan that needs one.
- **So the WuBu method is the architecture, not a workaround:** generate a strong singing performance → take the TAKE'S OWN AUDIO as the lineup reference → align it to the song by landmark DTW → slip/roll/re-chunk first, warp last and capped → ear test governs. Every step of that is in the playbook (sections 8–9). Follow it exactly.

**The two danger zones, where sync dies first — stage and judge accordingly:**
1. **Fast passages in close-up.** Rap verses and uptempo hooks at syllable speed, face large in frame: this is where approximate mouths get caught. Give fast passages smaller face scale, more cutaways, or a form (kinetic type eats rap sections whole — playbook section 11).
2. **Held notes.** A sustained note needs the mouth shape HELD — jaw open, no drift into closed-lip approximations. Check held notes at QC specifically; a mouth that closes mid-note fails the take even if every word around it lands.

**Judging a singing take — three scores, in this order:** (1) first-pass accuracy — does the mouth match the vocal syllable by syllable where it counts; (2) identity stability — is it still the same person; (3) language readiness — does this performance hold for THIS song's language and speed, not for songs in general. A take that needs heavy warp to pass score 1 has already failed; replace it (playbook 9.3 — residual p95 over ~120 ms means replace, don't warp harder).

**One more intake trick for singing takes:** isolate the vocal stem (Demucs — already in our pipeline) before any alignment or sync judgement. Judging sync against the full mix, drums and all, hides the mouth's errors. Judge against the vocal.

## 5. INTAKE AND REVIEW — TWO UPGRADES

- **Take the WAV when you can get it.** MP3 is usable, but the uncompressed file is the better master source for alignment and for the final encode. Record which one you got in INTAKE.md. (And Part 1 stands: lock the EXACT final version of the track. Any re-generation, extension, or mix change after storyboarding invalidates the visual plan — every timing decision hangs off that one file's md5.)
- **Review the first cut BY SECTION, not shot by shot.** Verse, chorus, bridge — does each section land as a section, does the chorus feel bigger than the verse, does the energy arc read? Shot-level polish comes after the section read passes. Agents who polish shots first ship videos whose sections all feel the same. The storyboard/stills pass before the full render is the cheapest wrong-look catcher there is — that is why stills come first everywhere in this method.

## 6. THE BUDGET MATH — WORKED

Do this arithmetic in MV_PREPRO.md before the plan is final (playbook section 3's affordability check, with numbers):

- Song length 3:00 = 180 s. At 5-second takes: **36 base generations** for full coverage. At 10-second takes: 18 — but longer takes drift more and sync worse; the house default is a mix, singing slots short, spectacle slots long.
- Landing rate: measure yours from the take log; plan on **0.5** until your log proves better. 36 ÷ 0.5 = **72 fires** to land the base coverage, before hook re-fires and restages.
- House rule: planned scenes ≤ budget × landing rate × 0.8. If the arithmetic says the song gets 24 landed scenes, the plan has 24 scenes — cut on paper, never in the volley.
- The hook scene fires first and its stills feed the chain; budget its re-fires separately. A video whose hook never lands has no ceiling worth building under.

## 7. KARAOKE — THE COMPLETED SPEC

Part 1 said: burned-in, timed from the word timeline, text from the sheet, highlight 2–4 frames early. Here are the broadcast/karaoke numbers that complete it (Netflix/BBC subtitle conventions, checked 2026-12-04):

- **Reading speed: 17 characters per second is the standard; 20 CPS is the hard ceiling.** If a line's span forces faster than 20 CPS, the line is split at a clause — never sped up.
- **Line length: ~32 characters is the karaoke norm; 42 is the absolute max.** Max 2 lines on screen.
- **Cue duration: minimum ~0.83 s, maximum 7 s.**
- **Lead the voice by 50–100 ms.** At 24 fps that is our 2–4 frames — the highlight lands just before the word so the eye is already there. (The same lead applies to cuts and mouth landmarks: picture leads, never follows.)
- **Break lines at clauses and breath punctuation, never mid-word.** Merge orphan fragments (a one-word tail) back into the line before it.
- These are checks, not vibes: run them over the finished subtitle file and count violations before the master encode, the same way you count warp samples.

## 8. PART 2 FAILURE MUSEUM — NEW EXHIBITS

Each of these is a real, recurring way agents burn a production. Part 1's museum still stands; these are the additions:

- **Re-describing the image.** An image-to-video prompt that re-describes the still's subject, set, and light fights the conditioning and drifts the character. Fix: motion-only prompts for image-conditioned takes (section 2).
- **Animating a flawed still.** Soft face, bad hands in the input → worse in motion, every time. Fix: the still is approved or the take does not fire.
- **Counting in the prompt.** "Five candles," "three dancers" — models do not hold counts from text. Fix: counts are a QC count in the frames, or the scene is restaged so the count is structural (one hero object, not five).
- **Quoted text in the scene prompt.** The model renders it as signage. Fix: dialogue in the closed form only; no quotation marks in scene descriptions.
- **One clip, two actions.** A single take asked to do a turn AND a walk AND a look gives you none of them cleanly. Fix: one action, one camera move; cut two short clips together.
- **Polishing shots before the section read.** Beautiful shots, flat video. Fix: section review first (section 5).
- **Storyboarding an unlocked track.** The user re-generates the song; every timing decision dies. Fix: md5 at intake; a changed track restarts intake, not the edit.
- **Judging sync against the full mix.** Drums hide mouth errors. Fix: vocal stem for every sync judgement (section 4).
- **Trusting a vendor's sync claim.** "~90% accurate" is a marketing number until YOUR take log measures it on YOUR songs. Fix: the three-score take judgement (section 4) and your own telemetry, always.

## 9. THE PRE-FIRE CHECK — TEN QUESTIONS, EVERY VOLLEY

Ask these out loud before every volley. Any "no" stops the volley until it is fixed:

1. Is the track locked (md5 recorded) and the lyric timeline built from THIS file?
2. Does every scene in this volley have a named event I can say in five words?
3. Is the style block pasted verbatim, character for character, in every prompt?
4. Does every prompt carry exactly one action and one camera move?
5. Are the conditioning stills approved — face clean, mouth neutral, flaws fixed?
6. For image-conditioned takes: does the prompt describe motion only?
7. Is duration + aspect stated in words in every prompt?
8. Any counts, quoted text, real names, or intensifier stacks in any prompt? (All four are refusal or drift triggers.)
9. Does the budget math still close — planned scenes ≤ budget × landing rate × 0.8?
10. Is the take log open, so every fire lands in it with its telemetry?

## IF YOU REMEMBER NOTHING ELSE FROM PART 2

Split the prompt: style block frozen, action block changes. Prompt the motion, not the picture. One action, one camera move, concrete nouns, no counts, no quotes. The generator will not sing your song — your lineup pipeline does that, and the ear test decides. Review by section before you polish a single shot. And the arithmetic comes before the art: 36 base fires for a 3-minute song is the floor, not the plan.

Part 1's closing still holds: every rule was paid for by a failed video. Part 2's rules were paid for twice — once by us, once by everyone else publishing their workflows. Do not pay a third time.
