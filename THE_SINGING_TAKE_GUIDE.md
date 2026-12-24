# THE SINGING TAKE GUIDE — how WuBu got generated characters to actually sing

The single hardest thing in this work, and the thing a new agent gets wrong: making the person on screen **actually perform the song** — mouth opening and closing on the words, face working, body in the performance — instead of standing in a nice scene pointing, kicking, waving, and doing things while the song plays over them.

A video where the character does not sing is not a music video. It is a screensaver with a soundtrack. This guide is the complete craft of the singing take: why the standing-around failure happens, the exact prompt construction that prevents it, the mouth-state system, the performance-direction language, and how WuBu verified singing actually happened. Everything here is measured on WuBu's own generator or paid for in WuBu's productions (MV-1…MV-34, MV-37, MV-38); where a rule comes from outside research, it is marked.

Companion documents: `THE_WUBU_MV_PLAYBOOK.md` (the whole method), `research/handoffs-and-batch-notes/HANDOFF_MESSAGE_FOR_MV_AGENT.md` (Part 1), `research/handoffs-and-batch-notes/HANDOFF_MESSAGE_PART2_FOR_MV_AGENT.md` (Part 2), `research/handoffs-and-batch-notes/PART3_RESEARCH_NOTES.md` (sources for this guide). Prompt law: `SAUCE/02_PROMPTS.md`, `SAUCE/11_BEFORE_AFTER.md`, `SAUCE/15_PLATES_AND_STORYBOARDS.md` (writing from the lyrics, stick-figure storyboard plates); sync law, newer and winning where they conflict: `SAUCE/24_SINGING_GATE.md`, `SAUCE/25_SYLLABLE_SYNC.md`, `SAUCE/26_TIME_MORPH_OTHER_SCENES.md`, `SAUCE/27_TIME_MORPH_BATCH2.md`; fill-in shapes: `templates/scene-plan.md`.

**Identity law, before anything below.** A real person is never described in prompt text and never named in a prompt: identity is likeness-in-image, each reference given one named job ("[Image1] only for face. [Image2] only for pose. [Image3] only for costume and light. [Image4] only for composition, ignore its text. Preserve identity throughout."), opened with "Use the likeness in image exactly: same man, same face, same costume as the reference images, likeness 101, do not redesign, do not beautify, do not change age." Attach identity sheets + one composition + max 2 guests; use the real sheets, never generated substitutes; the credit travels. An invented character is the opposite lane: a frozen canon paragraph pasted verbatim, marked `INVENTED CHARACTER — canon text:` wherever it appears, so canon text is never mistaken for a description of a real person. Every "[Identity lock, verbatim]" below means one of those two openings, chosen by track — never a fresh description written per take.

---

## 1. THE DISEASE — WHY CHARACTERS STAND AROUND

A take comes back with the character present, the scene right, and **no singing**. Five causes, each with its own fix. Diagnose before re-firing; re-firing the same prompt shape reproduces the same disease.

1. **The line is not in the prompt.** WuBu's generator synthesizes quoted speech verbatim — measured in the lab: a quoted line was performed back exactly (ASR probability 0.994). With NO speech instruction, the audio outcome is a lottery: an invented line, or near-silence, under identical conditions. A prompt that describes a person and a place but never gives them the words gives the model nothing to perform. **The lyric line, in quotation marks, is the payload of a singing prompt. No line, no singing.**
2. **The performance is buried under business.** The model performs what the prose spends its weight on. A prompt full of pointing, kicking, walking, and object business, with "sings" mentioned once, generates the business and drops the singing. Outside guides for dialogue models say the same thing in their words: do not bury the dialogue inside several unrelated actions; keep the action simple enough for the clip. **Every competing action on the vocal window is a tax on the mouth.**
3. **The prompt describes a picture, not a performance.** "A singer on a stage, happy, cinematic" is a still image brief. Models generate what is described: a person, standing, in a place. Performance has to be written as behaviour over time — what the mouth, jaw, eyes, and body DO, second by second.
4. **Image conditioning suppresses motion.** Measured in the published literature (Choi et al., KAIST, peer-reviewed): image-conditioned generation is measurably more static than text-only generation (one model's dynamic degree dropped 18.6%), because the detail in the conditioning image locks the generation early. A strong still + a weak motion prompt = a statue with camera drift. The fix is a performance-heavy prompt (below), and — a candidate axis, not yet house-measured — softening the reference when a take comes back frozen.
5. **The mouth was never directed.** Singing is a mouth event. If the prompt never states the mouth's job — open shapes on the syllables, jaw moving, lips closing when the line ends — the model defaults to its favourite face: closed, pleasant, still. A closed mouth under a sung line is a lie the viewer catches instantly.

## 1A. WRITE FROM THE LYRICS FIRST — THE LINE DECIDES THE TAKE

The lyrics are the script (SAUCE/15). Before any singing prompt, build
the lyric table: one row per line — exact words | visible meaning that
second | who | prop/set. If a line plays, its meaning is visible that
second; literal first; dirty double meanings stay in the words, not the
picture; a repeated line gets the same action, bigger each time; a line
with nothing to show gets a reaction, not an invented event. State the
joke in one plain sentence before storyboarding anything. Singing and
action are separate takes cut together: the singing take performs the
line to camera, the action take (staged on a stick-figure direction
plate — photoreal set, stick figures, no face/costume/likeness in the
plate, one visible event, camera stated; SAUCE/15 §§4–5) shows what the
line means, mouth closed, ending facing camera. Never invent a plot on
top of lyrics that already say what happens, and never storyboard a
likeness keyframe where a stick plate is the tool: the plate carries
where and what, the references carry who.

## 2. THE ANATOMY OF A SINGING PROMPT (fixed construction order)

Every WuBu singing prompt is fully self-contained — identity, framing, and vocal ownership restated in every single prompt; consistency degrades faster than length hurts. The order is fixed:

1. **Framing + identity lock in the FIRST sentence — face and mouth constraint before anything else.** Medium close-up or tighter for singing; mouth unobstructed; facing camera; head movement restrained. Restate the full identity lock in its track's form: Track A (real person) the likeness opening plus one-job binds, with no description of the person; Track B (invented) the marked canon paragraph verbatim (face shape, hair, wardrobe, signature prop). Lip sync is only visible in medium shots and close-ups — in a wide shot the voice reads as off-screen, so wide shots are planned as cutaways, never as singing takes.
2. **The performance window, with the exact line quoted AT LEAST TWICE** — once early, once near the end:
   > "From 0.0 to 3.2 seconds, [NAME] sings clearly and articulately, mouth opening and closing on the words 'exact lyric line'."
   For completeness-critical lines, name every required word and every repeat explicitly ("including the word 'baby' in the middle, and the second time saying…"). The model drops what the prompt mentions once; the payload is repeated.
3. **The silent-mouth sentence, immediately after the vocal window,** for every other visible character (section 3 gives the exact forms). One primary singer per prompt — never ask one prompt to switch speakers mid-clip. If two characters share a frame, the non-singer sits in softer focus or slightly behind, and the closed-mouth rule is stated twice.
4. **The articulation clause, always:**
   > "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth."
   BANNED words in singing prompts: "whisper", "mumble", "hushed", "softly", "under breath" — each one instructs the mouth to barely move. Use instead: "clear", "open", "articulated", "visible jaw movement".
5. **Action ordering.** Any entrance, camera move, or secondary action goes BEFORE the first word or AFTER the last word — never stacked on the vocal window. Never stack a loud described event (splash, impact, shout, object interaction) on a vocal window: the model generates sound for the described event and the mouth follows that instead of the lyric. Camera: "steady camera" or "locked-off camera" unless a deliberate post-vocal move is required.
6. **End state + closure.** "After the final word, the mouth closes and stays closed for the remainder of the clip" — plus a stable end pose, so assembly has a clean frame to cut on. Close with the anti-text/anti-artifact stack ("no text, no logos, no extra limbs, no morphing").

**Word budget:** words ≤ 2.5 × vocal-window seconds (the seconds actually sung, not take duration; an 8s clip with business margins typically holds 8–15 words because its window is ~3–6s). A 10s take is not 25 words — its vocal window decides. One line, one speaker per clip by default. If the line does not fit the window at 2.5 words/sec, the slot is split across two takes — the line is never crammed and never sped up.

**Prose order outranks timestamps.** The model follows the order of the shot's prose over numeric onsets. Entrances, reveals, and set pieces sit entirely before the first word or after the last. When a line conflicts with a staged event, MOVE THE LINE LATER in the prose rather than restating the timestamp harder. Self-check (the whale test): read the vehicle's prose in order and ask, at each sentence, what the mouth would be doing. If the answer is ever "something else", rewrite.

## 3. THE MOUTH-STATE SYSTEM

Singing is only half the mouth's job. The other half is every mouth that must NOT sing, and every second nobody sings. WuBu's system:

- **Mouth state is affirmed for EVERY shot, on a per-second timeline.** Sung shots quote the exact words with delivery behaviour. Non-sung shots close with a mouth affirmation. Silence seconds are written out, never skipped — an unwritten second is a second the model fills with invented lip movement.
- **Closed mouths are a closed set of forms.** Silent mouths are written ONLY as the closed set (SAUCE/02 §4): "mouth remains closed", "mouth remains closed and still", "mouths stay closed", "remains silent", "stays vocally silent". ("With mouth closed" is not a recognized form — it does not bind.) After every sung or spoken line, write the closure: **"His lips close the moment the line ends."** Lines end with ordinary punctuation — no ellipses (an ellipsis reads as trailing off, and the mouth trails with it).
- **Off-screen lines** take the timed form: "From X to Y an off-screen voice speaks; [NAME]'s mouth stays closed during it" — or "says in an off-screen voiceover".
- **Instrumental and non-vocal spans** are written positively: "mouth remains closed and still throughout", or the full silent-scene form: "nobody speaks, shouts or calls out; only breathing, impacts and footsteps". During non-vocal moments the character still lives — smile, breathe, blink, sway — but the mouth rests. Random lip movement over an instrumental is as much a failure as a still mouth over a lyric.
- **Call-and-response is two takes, never one prompt.** The call is quoted as OFF-SCREEN audio in the timed form (the responder's mouth closed during it), then the answer is performed in its own take with its own tells. Two singers never share a prompt.
- **Non-lexical sounds are spelled, not skipped.** Held notes, melisma, wails, chants, ad-libs are prompted the way lyrics are transliterated: the sound itself spelled phonetically inside quotation marks, PLUS its behaviour ("wobble and break", "shaking and rising"). A held word is content, not a gap — the prompt describes what the held sound DOES, and the mouth holds its shape for it.

## 4. PERFORMANCE DIRECTION — TELLS, NOT LABELS

The difference between a performer and a mannequin is direction. WuBu's rules:

- **Emotion words are banned as performance direction.** "Furious", "devastated", "joyful" get amplified by the model into hysterics or dropped entirely. A face is directed as a **muscle recipe**: anger = jaw muscle clenched, brows drawn down, unblinking stare; sadness = trembling chin, glassy eyes, a tear pooling at the lower lid. Melodrama scale comes from the premise plus ONE delivery adverb per line — never from stacked emotion adjectives.
- **Every performance sentence carries 1–3 physical tells pinned to musical events:** "eyes close on the held note", "jaw tight, a breath held before the line", "head tilting back slightly on the long notes", "her jaw opening wide on the long notes". Never a mood adjective alone; never pure jaw mechanics alone — tells plus articulation.
- **Frame 0 is mid-performance.** A sung take OPENS performing: mouth open on the first word, the tell already on the face, the physical state (sweat, strain, grin) present from the first frame — stated in the prompt as a performed state, not a warm-up. A take that starts standing and starts singing at second 4 has a 4-second hole at its head.
- **The performance is continuous, in layers.** Outside production prompts that work say it outright: the singer "should never feel static" — gentle swaying, head tilts, blinking, hand gestures, hair and shoulder movement — while the mouth tracks the syllables, and the face stays alive in the gaps. Write all three layers: **mouth on the words, body on the beat, face alive between the lines.** A prompt that directs only the mouth gets a ventriloquist dummy; only the body gets a dancer mouthing nothing.
- **The microphone is a performance anchor.** A singer with a mic — hand on it, leaning into it, clutching it with both hands on the big line — performs; a singer with empty hands wanders into gestures. WuBu's recurring characters carry signature props for this reason; the mic stand is staging, focus, and mouth-framing in one object.
- **The performance-section review.** Before any fire, read the vehicle's PERFORMANCE sentences alone, in order, as their own pass. If that read does not describe a person singing a song — where the mouth opens, what the face does, when the lips close — the vehicle does not fire. A section nobody read does not fire.

## 5. THE AUTOPSY — A LAME PROMPT AND ITS FIX

The failure the user keeps seeing, in prompt form:

> **LAME:** "A man in a leather jacket stands on a rooftop at night, city lights behind him. He points at the camera, kicks a can, and walks around. Cinematic, dramatic mood. 10 seconds, 16:9."

Why it fails, clause by clause: no line is given, so nothing can be sung (cause 1). The prose spends its weight on pointing, kicking, walking — the model performs the business and drops the rest (cause 2). "Dramatic mood" is a label with no tells (section 4). No mouth is ever mentioned (cause 5). The camera and framing never put a face where singing could be seen.

> **THE SAME SLOT, HOUSE FORM:** "[Identity lock, verbatim — Track A likeness opening + binds, or Track B marked canon paragraph.] Medium close-up, face large in frame, mouth unobstructed, a vintage chrome microphone on a stand in front of him, rooftop at night, city lights soft behind. From 0.0 to 4.5 seconds he sings clearly and articulately, mouth opening and closing on the words 'the city don't sleep and neither do I', clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth. He leans into the microphone as he sings, eyes on camera, jaw tight before the line, a breath held, then the words. His lips close the moment the line ends. From 4.5 to 10 seconds he stays at the microphone, mouth remains closed, swaying slightly to the beat, one hand raised, palm open, making a point to the camera. Steady camera. He sings the words 'the city don't sleep and neither do I' — nobody else sings. Exactly 10 seconds, 16:9 landscape. No text, no logos, no extra limbs, no morphing." + the house footer.

Note where the pointing went: AFTER the last word, in the mouth-closed span, where it can no longer tax the singing. Business is not banned — business is scheduled around the vocal window.

## 5A. THE CAMERA FACTS AND THE BAN LISTS (every singing prompt)

A singing prompt that directs the mouth and then writes "cinematic" has directed half the shot. State the real-camera 7 as facts, locked in the production bible and restated per shot where they change:

1. **Light source** — position, direction, where shadows fall. Never just "cinematic lighting".
2. **Focal length** — 24 environment, 35 natural, 50 eye, 85 portrait, 135 compressed. Singing close-ups usually 85mm.
3. **Camera position** — height, distance, side.
4. **Real human detail** — pores, stray hair, blinking, clothing creases. No plastic skin.
5. **Physical movement** — gaze moves before the head, fingers wrap before they lift, cloth lags behind the body.
6. **Camera move with a reason** — slight handheld is fine; no mechanical orbit. On the vocal window the reason is usually "steady camera" (section 2, step 5).
7. **One grade** across all shots. Never write "8K".

**Ban lists, consolidated.** (a) Mouth-stilling words: "whisper", "mumble", "hushed", "softly", "under breath" — use "clear", "open", "articulated", "visible jaw movement". (b) Hype and intensifiers: "8K", "masterpiece", bare "cinematic", "chaotic energy", "erupts", "burst open", "TWICE… louder… BIGGER", stacked superlatives, maximal crowd staging — measured refusal bait (section 6). (c) Emotion labels as direction: "furious", "devastated", "joyful", "dramatic mood" — write the muscle recipe and tells instead (section 4). (d) Freeze/horror trigger words and un-timed speech words ("stop cold", "freeze", "he does not sing") — write the concrete hold ("mouth remains closed", "lips pressed together"). (e) The footer stack, every prompt: "no text, no watermark, no logos, no extra limbs, no morphing, face unchanged from reference." Text is added in post or code, never asked of the generator.

**Plain refusal-safe verbs.** Energy is behaviour, not volume words. Write: sings, opens, closes, leans in, catches, presses, puts back, sits, stands, turns, hands, shakes his head, grins. Do not write: erupts, explodes, unleashes, dominates, destroys, goes crazy. Solo staging with plain verbs landed where intensifier language and maximal crowd staging refused (MV-34, section 6); when a scene refuses, bisect — characters separately, staging without the action, action without the hype words — before rewriting anything else.

**Before / after — camera clause.** BEFORE: "cinematic close-up, 8K, ultra detailed, dramatic mood." AFTER: "85mm, medium close-up, shallow depth of field, camera at chest height 1.5m to his right, slight natural handheld shake, afternoon window light from left, warm grade, low saturation, soft contrast, same grade as every other shot. Visible pores, stray hairs, clothing creases move with him. No plastic skin." Why: the after clause states facts a camera could have; "8K ultra detailed" gives a plastic face at higher resolution.

## 5B. PASTE-READY SHAPES — SINGING, ACTION, STICK PLATE

Construction order, fixed (section 2): likeness/canon + framing → binds, one job each → performance window, line quoted twice (or plate action) → silent mouths → articulation clause → business off the vocal window → real-camera facts → end state → duration/aspect → ban stack. Do not reorder; prose order outranks timestamps.

**Singing take (Track A shown; Track B swaps the opening for the marked canon paragraph):**

> Use the likeness in image exactly, likeness 101, do not redesign, do not beautify. [Image1] only for face. [Image2] only for costume and light. Medium close-up, face large in frame, mouth unobstructed, facing camera, [set], [light source and direction], 85mm, camera at [height, distance, side]. From 0.0 to [X] seconds he sings clearly and articulately, mouth opening and closing on the words '[exact line]', clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth. [Other character] mouth remains closed. His lips close the moment the line ends. [Business after the last word]. He sings the words '[exact line]' — nobody else sings. Steady camera, [one grade]. Exactly [N] seconds, 16:9 landscape. No text, no logos, no extra limbs, no morphing.

**Action take — the singing take's partner, never mixed into it.** Action is staged on a stick plate (photoreal set + black stick figure(s) showing the pose, no face, no costume, no likeness in the plate), then submitted with the likeness references. One visible event, plain verbs, mouth remains closed, ends facing camera — likeness drifts mid-turn and returns on the final camera-facing frame. Cut singing → action → singing to repair weak takes; each covers the other's weak part.

> Use the likeness in image exactly: same man, same face, same costume as the reference images, likeness 101, do not redesign. [Image1] only for face. [Image2] only for costume and light. Follow the stick-figure direction plate for staging and action only — no stick figure in the take. [One visible event]. [Guest reacts — one job]. Mouth remains closed. Ends facing camera, [button]. [Focal length], [light source], [camera position and move with its reason], [one grade]. Photorealistic, calm, no crash out. Exactly [N] seconds, 16:9 landscape. No text, no watermark, no extra limbs, no morphing.

**Stick plate (generate and check before any video):**

> 16:9 storyboard direction plate: [location, photorealistic set, light source and direction, visible lamps/windows placed]. [Stick figure position and pose, one action, reads at thumbnail size]. [Second stick figure + its one job, if any — max 2 guests]. Stick figures are drawn direction lines only, no face detail, no costume. Camera: [shot size, focal length, height, side, movement]. No text.

**Before / after — action.** BEFORE: "He does funny stuff with a wig in a palace, chaotic energy!!!" AFTER: the action shape above — plate staging, "wig blows off, he catches it mid-air, presses tube to forehead, puts wig back on, ends facing camera grinning. Mouth remains closed. Calm, no crash out. One visible event." Why: "funny stuff" is not an action a model can do, and hype words refuse or get ignored; the plate shows the deed and plain verbs carry it.

## 6. THE EVIDENCE — WHAT WUBU MEASURED

- **The MV-2 mouth census.** Early WuBu production measured all 27 takes of a video frame by frame (frames every 0.5s, picture only): only a minority of takes showed a mouth open across most of their length. The dominant pattern was a short visible-singing burst, then a closed-mouth gesture, a turn-away, or a smile-hold. One take never clearly opened its mouth in 10 seconds. Lesson, now law: **word-level retiming routinely stretched song words across picture that is visibly not singing — and no retime can put singing on a take that never opens its mouth.** The fixes that came out of that census are this guide plus the 2026-12-24 sync stack: performance-window vehicles, the singing gate (SAUCE/24), per-syllable anchors with time-morphed gaps (section 7A, SAUCE/25/26/27/28), and refire-or-restage for the never-sings take instead of retime heroics.
- **Quoted speech is performed verbatim** (lab V-01, performed back at ASR p=0.994) — the line in quotes is the strongest singing instruction the tool accepts. Unprompted audio is a lottery; never plan around it in either direction.
- **Transliteration performs.** Sung lines in prompt text are written phonetically, as performed, not as spelled — the generator performs what it can pronounce. A line refused in standard spelling landed when carried by transliteration only (MV-33); a transliterated hook was performed back in true wording (MV-34). The true lyric sheet stays the QC authority; transliteration lives only inside prompt text.
- **Plain verbs land; intensifiers refuse.** On the description-only route (MV-34), the takes that landed used plain verbs and solo staging; intensifier language ("erupts", "burst open", "TWICE… louder… BIGGER") and maximal crowd staging refused. Performance energy is written as tells and behaviour, never as stacked superlatives.
- **Mouth-openness is the measurable signal.** The visual feature for mouth motion is mouth OPENNESS (lip distance), never raw frame-difference in a mouth box — frame-diff correlated with shuffled controls at r 0.93, above the true mouth signal at r 0.698. The current tool's ROI frame-diff check (SAUCE/25) is therefore a falsifier, not proof: it can read INCONCLUSIVE and forbid a measured-sync claim, and on small/dark/bearded/profile faces it mostly does (SAUCE/26/27). SyncNet-style mouth/audio agreement is the evaluation bar; envelope correlation alone is not evidence (SAUCE/24).

## 7. VERIFYING THE SINGING — QC FOR PERFORMANCE

A take is not a singing take because the prompt asked. It is a singing take when the frames prove it:

- **Sample the performance at 2s / 5s / 8s.** A take that performs only in its first two seconds is a 2-second take wearing a 10-second coat; plan its slot accordingly (playbook §8.1).
- **Find the first clearly-open frame (vis_first).** Word identity outranks assumed timing — but song syllable onsets never move to fit a take (SAUCE/25). Anchors come from the take's own sung audio aligned word-by-word to the canonical song words; if the visible singing does not match those anchors, the take is wrong, not the song. A take whose mouth never opens is unfixable by retiming: restage or refire it.
- **The master gate reads mouth state at every line onset and every hook onset** — the singer's mouth must be open, on the word, at the onset. A phrase onset placed while the singer's mouth is shut fails the gate.
- **The mouth-lie cut is a named hard fail:** a singer change mid-phrase, or a cut to a closed or wrong mouth under a sung line. Not a nit, not disclosed-and-shipped — a fail.
- **ASR the take's own audio and compare against the sheet** (playbook G7): the take must sing the RIGHT words, not just move its mouth. Wrong-lyric overlap < 0.5 = reject.
- **Watch for burned-in garbled subtitle text** on dialogue/singing takes — a named reject class; ledger the sighting against the prompt syntax the vehicle used.

## 7A. AFTER THE TAKE LANDS — PER-SYLLABLE SYNC, TIME-MORPH ONLY

This section is the current law (2026-12-24, SAUCE/24/25/26/27/28) and
beats any older word-landmark, envelope, or chunk-warp advice anywhere
in this repo. A global lag/drift number cannot sync syllables, and
after-numbers computed from the same anchors used to retime are
circular — envelope retimes delivered as "lip-synced" were not.

1. **Singing gate first (SAUCE/24).** Only lips/SINGING slots with a
   known song span from the scene plan/cutlist (never find-start
   guessing, which aliases by beats). Contact sheet of the final
   viewed: singing to camera throughout, or it does not ship.
2. **Canonical song words, eyeballed.** Use the project's
   SONG_WORDS.json — search order project root first, then
   `work/analysis/` (MV-15…20), then stop and make canonical words
   by forced alignment; song-segment
   ASR in isolation hallucinates and drops words (MV-20 S09 shipped
   BAD 0/0 on a mishear — BAD counts do not replace reading the word
   list). Fix label spellings only, disclose every correction, never
   touch timings. Zero-duration words are dropped and overlapping ends
   clamped by the planner (SAUCE/27); garbles in the grid are yours to
   catch before running.
3. **One anchor per syllable** (`tools/c11/syllable_sync.py`): take and
   song words aligned by sequence, mismatches printed, alignment under
   80% refuses. A take that sings the line twice or fuller than its
   span goes through sub-span selection (SAUCE/25 wave 2): the better
   rendition is chosen, discarded prefix/suffix printed — verify the
   discard before trusting it. Still pick takes whose duration
   approximates the span; 10s takes against ~5s spans mostly refuse.
4. **Bands refuse, they do not warn-and-ship.** Per-syllable speed
   outside 25–300% is BAD-SYLLABLE; gap speed outside 25–200% is
   BAD-GAP; either refuses (exit 4) and the render is written
   `.REFUSED.mp4`, inspection only, never deliverable.
5. **Dead time is time-morphed, only.** Gaps and breaths get a plateau
   speed ramp through the take's dead span (direct / morph-fast /
   morph-slow / morph-borrow from the previous syllable's tail, keeping
   ≥80ms, onsets unmoved). Never a jump cut, never a fade or blend
   (ghosting), never a freeze — all three were tried and rejected by
   the user on 2026-12-24, and legacy cut anchors count as BAD-GAP in
   code. A hold is allowed only when there is literally no dead
   footage, and over 0.5s it is BAD-GAP. Every output frame is a real
   take frame; the renderer never blends.
6. **Verification is independent or it is inconclusive.** Mouth motion
   never builds the anchors. If mouth/envelope correlation is under
   0.3, or the best lag is not near 0, the tool prints INCONCLUSIVE
   and measured lip-sync must not be claimed — say so in the delivery
   message and let eye/ear decide. Most delivered batch clips read
   INCONCLUSIVE or lag-not-near-0 (SAUCE/26/27: 4 + 11 delivered,
   the rest refused); that honesty is the standard, not a failure to
   hide. Never re-retime on the same anchors to chase a better number.

## 8. THE REFIRE LADDER FOR A NON-SINGING TAKE

One axis per re-fire (playbook §6), in this order:

1. **Add/strengthen the payload:** the exact line quoted twice, performance window stated with times, articulation clause present. (Most first failures are this.)
2. **Strip the competition:** move every non-singing action off the vocal window; cut the loud described events; simplify to singer + mic + camera held.
3. **Tighten the framing:** medium close-up or tighter, face ≥20% of frame height, mouth unobstructed, facing camera.
4. **Change the input class:** text-only ↔ image-conditioned; if image-conditioned takes keep coming back static, soften the reference (the motion-suppression axis — candidate, log the result) or fire the slot text-only with the full identity block.
5. **Restage the slot:** different staging of the same line (seated at the mic, standing at the stand, walking-toward-camera while singing — locomotion UNDER a vocal window only when the singing is already landing).
6. **Retire the slot to a form:** if the line will not perform after two denied rerolls, the slot becomes a cutaway or a visual form and the line is carried by the song and the subtitles (playbook §7.6 — refused hooks ship as wordless covers). The video ships whole; the lame standing-around take never ships at all.

---

*Sources: the Slopcannon production skill (vehicle construction, mouth-state doctrine, BP folds), the video-api lab audit (quoted-speech and conditioning measurements), the MV-2 mouth census and MV-33/MV-34 production records, the 2026-12-04 outside research in `research/handoffs-and-batch-notes/PART3_RESEARCH_NOTES.md`, and the 2026-12-24 singing-gate / per-syllable time-morph record in SAUCE/24/25/26/27 (section 7A).* Where this guide and a production folder disagree, the folder is the record; this guide is the method that came out of it.*

## Jump cuts and blandness around singing takes (SAUCE/33)

Two singing close-ups never sit adjacent: coverage (reaction,
insert, wide) goes between, which is also the sing-act-sing repair
pattern. End state stays mouth-closed and stable, so the next shot
must differ in size or angle (~30° / one size step), match eyeline
and light side, and start mid-motion. The scene still needs one
specific lyric-literal event — singing is not the event. Lint the
plan: `python3 tools/c11/lint_prompt.py --strict PLAN.md`.
