# THE SINGING TAKE GUIDE — how WuBu got generated characters to actually sing

The single hardest thing in this work, and the thing a new agent gets wrong: making the person on screen **actually perform the song** — mouth opening and closing on the words, face working, body in the performance — instead of standing in a nice scene pointing, kicking, waving, and doing things while the song plays over them.

A video where the character does not sing is not a music video. It is a screensaver with a soundtrack. This guide is the complete craft of the singing take: why the standing-around failure happens, the exact prompt construction that prevents it, the mouth-state system, the performance-direction language, and how WuBu verified singing actually happened. Everything here is measured on WuBu's own generator or paid for in WuBu's productions (MV-1…MV-34); where a rule comes from outside research, it is marked.

Companion documents: `THE_WUBU_MV_PLAYBOOK.md` (the whole method), `HANDOFF_MESSAGE_FOR_MV_AGENT.md` (Part 1), `HANDOFF_MESSAGE_PART2_FOR_MV_AGENT.md` (Part 2), `PART3_RESEARCH_NOTES.md` (sources for this guide).

---

## 1. THE DISEASE — WHY CHARACTERS STAND AROUND

A take comes back with the character present, the scene right, and **no singing**. Five causes, each with its own fix. Diagnose before re-firing; re-firing the same prompt shape reproduces the same disease.

1. **The line is not in the prompt.** WuBu's generator synthesizes quoted speech verbatim — measured in the lab: a quoted line was performed back exactly (ASR probability 0.994). With NO speech instruction, the audio outcome is a lottery: an invented line, or near-silence, under identical conditions. A prompt that describes a person and a place but never gives them the words gives the model nothing to perform. **The lyric line, in quotation marks, is the payload of a singing prompt. No line, no singing.**
2. **The performance is buried under business.** The model performs what the prose spends its weight on. A prompt full of pointing, kicking, walking, and object business, with "sings" mentioned once, generates the business and drops the singing. Outside guides for dialogue models say the same thing in their words: do not bury the dialogue inside several unrelated actions; keep the action simple enough for the clip. **Every competing action on the vocal window is a tax on the mouth.**
3. **The prompt describes a picture, not a performance.** "A singer on a stage, happy, cinematic" is a still image brief. Models generate what is described: a person, standing, in a place. Performance has to be written as behaviour over time — what the mouth, jaw, eyes, and body DO, second by second.
4. **Image conditioning suppresses motion.** Measured in the published literature (Choi et al., KAIST, peer-reviewed): image-conditioned generation is measurably more static than text-only generation (one model's dynamic degree dropped 18.6%), because the detail in the conditioning image locks the generation early. A strong still + a weak motion prompt = a statue with camera drift. The fix is a performance-heavy prompt (below), and — a candidate axis, not yet house-measured — softening the reference when a take comes back frozen.
5. **The mouth was never directed.** Singing is a mouth event. If the prompt never states the mouth's job — open shapes on the syllables, jaw moving, lips closing when the line ends — the model defaults to its favourite face: closed, pleasant, still. A closed mouth under a sung line is a lie the viewer catches instantly.

## 2. THE ANATOMY OF A SINGING PROMPT (fixed construction order)

Every WuBu singing prompt is fully self-contained — identity, framing, and vocal ownership restated in every single prompt; consistency degrades faster than length hurts. The order is fixed:

1. **Framing + identity lock in the FIRST sentence — face and mouth constraint before anything else.** Medium close-up or tighter for singing; mouth unobstructed; facing camera; head movement restrained. Restate the full identity lock (face shape, hair, wardrobe, signature prop). Lip sync is only visible in medium shots and close-ups — in a wide shot the voice reads as off-screen, so wide shots are planned as cutaways, never as singing takes.
2. **The performance window, with the exact line quoted AT LEAST TWICE** — once early, once near the end:
   > "From 0.0 to 3.2 seconds, [NAME] sings clearly and articulately, mouth opening and closing on the words 'exact lyric line'."
   For completeness-critical lines, name every required word and every repeat explicitly ("including the word 'baby' in the middle, and the second time saying…"). The model drops what the prompt mentions once; the payload is repeated.
3. **The silent-mouth sentence, immediately after the vocal window,** for every other visible character (section 3 gives the exact forms). One primary singer per prompt — never ask one prompt to switch speakers mid-clip. If two characters share a frame, the non-singer sits in softer focus or slightly behind, and the closed-mouth rule is stated twice.
4. **The articulation clause, always:**
   > "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth."
   BANNED words in singing prompts: "whisper", "mumble", "hushed", "softly", "under breath" — each one instructs the mouth to barely move. Use instead: "clear", "open", "articulated", "visible jaw movement".
5. **Action ordering.** Any entrance, camera move, or secondary action goes BEFORE the first word or AFTER the last word — never stacked on the vocal window. Never stack a loud described event (splash, impact, shout, object interaction) on a vocal window: the model generates sound for the described event and the mouth follows that instead of the lyric. Camera: "steady camera" or "locked-off camera" unless a deliberate post-vocal move is required.
6. **End state + closure.** "After the final word, the mouth closes and stays closed for the remainder of the clip" — plus a stable end pose, so assembly has a clean frame to cut on. Close with the anti-text/anti-artifact stack ("no text, no logos, no extra limbs, no morphing").

**Word budget:** performed speech runs ~2.5 words per second. An 8-second clip holds roughly 8–15 words; a 10-second take ~13–15 words loaded. One line, one speaker per clip by default. If the line does not fit the window at 2.5 words/sec, the slot is split across two takes — the line is never crammed and never sped up.

**Prose order outranks timestamps.** The model follows the order of the shot's prose over numeric onsets. Entrances, reveals, and set pieces sit entirely before the first word or after the last. When a line conflicts with a staged event, MOVE THE LINE LATER in the prose rather than restating the timestamp harder. Self-check (the whale test): read the vehicle's prose in order and ask, at each sentence, what the mouth would be doing. If the answer is ever "something else", rewrite.

## 3. THE MOUTH-STATE SYSTEM

Singing is only half the mouth's job. The other half is every mouth that must NOT sing, and every second nobody sings. WuBu's system:

- **Mouth state is affirmed for EVERY shot, on a per-second timeline.** Sung shots quote the exact words with delivery behaviour. Non-sung shots close with a mouth affirmation. Silence seconds are written out, never skipped — an unwritten second is a second the model fills with invented lip movement.
- **Closed mouths are a closed set of forms.** Silent mouths are written ONLY as: "mouth remains closed", "mouths stay closed", "closed-mouth", "remains silent", "stays vocally silent". ("With mouth closed" is not a recognized form — it does not bind.) After every sung or spoken line, write the closure: **"His lips close the moment the line ends."** Lines end with ordinary punctuation — no ellipses (an ellipsis reads as trailing off, and the mouth trails with it).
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

> **THE SAME SLOT, HOUSE FORM:** "[Identity lock, verbatim.] Medium close-up, face large in frame, mouth unobstructed, a vintage chrome microphone on a stand in front of him, rooftop at night, city lights soft behind. From 0.0 to 4.5 seconds he sings clearly and articulately, mouth opening and closing on the words 'the city don't sleep and neither do I', clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth. He leans into the microphone as he sings, eyes on camera, jaw tight before the line, a breath held, then the words. His lips close the moment the line ends. From 4.5 to 10 seconds he stays at the microphone, mouth remains closed, swaying slightly to the beat, one hand raised, palm open, making a point to the camera. Steady camera. He sings the words 'the city don't sleep and neither do I' — nobody else sings. Exactly 10 seconds, 16:9 landscape. No text, no logos, no extra limbs, no morphing." + the house footer.

Note where the pointing went: AFTER the last word, in the mouth-closed span, where it can no longer tax the singing. Business is not banned — business is scheduled around the vocal window.

## 6. THE EVIDENCE — WHAT WUBU MEASURED

- **The MV-2 mouth census.** Early WuBu production measured all 27 takes of a video frame by frame (frames every 0.5s, picture only): only a minority of takes showed a mouth open across most of their length. The dominant pattern was a short visible-singing burst, then a closed-mouth gesture, a turn-away, or a smile-hold. One take never clearly opened its mouth in 10 seconds. Lesson, now law: **audio-word warping routinely stretched song words across picture that is visibly not singing — and no warp can put singing on a take that never opens its mouth.** The fixes that came out of that census are this guide: performance-window vehicles, mouth-verified anchors (section 7), and refire-or-restage for the never-sings take instead of warp heroics.
- **Quoted speech is performed verbatim** (lab V-01, performed back at ASR p=0.994) — the line in quotes is the strongest singing instruction the tool accepts. Unprompted audio is a lottery; never plan around it in either direction.
- **Transliteration performs.** Sung lines in prompt text are written phonetically, as performed, not as spelled — the generator performs what it can pronounce. A line refused in standard spelling landed when carried by transliteration only (MV-33); a transliterated hook was performed back in true wording (MV-34). The true lyric sheet stays the QC authority; transliteration lives only inside prompt text.
- **Plain verbs land; intensifiers refuse.** On the description-only route (MV-34), the takes that landed used plain verbs and solo staging; intensifier language ("erupts", "burst open", "TWICE… louder… BIGGER") and maximal crowd staging refused. Performance energy is written as tells and behaviour, never as stacked superlatives.
- **Mouth-openness is the measurable signal.** The visual feature for mouth motion is mouth OPENNESS (lip distance), never raw frame-difference in a mouth box — frame-diff correlated with shuffled controls at r 0.93, above the true mouth signal at r 0.698, so any sync or mouth measurement built on frame-diff is invalid. Measure openness or do not claim the measurement.

## 7. VERIFYING THE SINGING — QC FOR PERFORMANCE

A take is not a singing take because the prompt asked. It is a singing take when the frames prove it:

- **Sample the performance at 2s / 5s / 8s.** A take that performs only in its first two seconds is a 2-second take wearing a 10-second coat; plan its slot accordingly (playbook §8.1).
- **Find the first clearly-open frame (vis_first).** If the take's first visible singing starts after its first audio anchor, shift the scene's anchors to the visible singing — word identity outranks assumed timing. A take whose mouth never opens is unshiftable: restage or refire it; do not warp it.
- **The master gate reads mouth state at every line onset and every hook onset** — the singer's mouth must be open, on the word, at the onset. A phrase onset placed while the singer's mouth is shut fails the gate.
- **The mouth-lie cut is a named hard fail:** a singer change mid-phrase, or a cut to a closed or wrong mouth under a sung line. Not a nit, not disclosed-and-shipped — a fail.
- **ASR the take's own audio and compare against the sheet** (playbook G7): the take must sing the RIGHT words, not just move its mouth. Wrong-lyric overlap < 0.5 = reject.
- **Watch for burned-in garbled subtitle text** on dialogue/singing takes — a named reject class; ledger the sighting against the prompt syntax the vehicle used.

## 8. THE REFIRE LADDER FOR A NON-SINGING TAKE

One axis per re-fire (playbook §6), in this order:

1. **Add/strengthen the payload:** the exact line quoted twice, performance window stated with times, articulation clause present. (Most first failures are this.)
2. **Strip the competition:** move every non-singing action off the vocal window; cut the loud described events; simplify to singer + mic + camera held.
3. **Tighten the framing:** medium close-up or tighter, face ≥20% of frame height, mouth unobstructed, facing camera.
4. **Change the input class:** text-only ↔ image-conditioned; if image-conditioned takes keep coming back static, soften the reference (the motion-suppression axis — candidate, log the result) or fire the slot text-only with the full identity block.
5. **Restage the slot:** different staging of the same line (seated at the mic, standing at the stand, walking-toward-camera while singing — locomotion UNDER a vocal window only when the singing is already landing).
6. **Retire the slot to a form:** if the line will not perform after two denied rerolls, the slot becomes a cutaway or a visual form and the line is carried by the song and the subtitles (playbook §7.6 — refused hooks ship as wordless covers). The video ships whole; the lame standing-around take never ships at all.

---

*Sources: the Slopcannon production skill (vehicle construction, mouth-state doctrine, BP folds), the video-api lab audit (quoted-speech and conditioning measurements), the MV-2 mouth census and MV-33/MV-34 production records, and the 2026-12-04 outside research in `PART3_RESEARCH_NOTES.md`. Where this guide and a production folder disagree, the folder is the record; this guide is the method that came out of it.*
