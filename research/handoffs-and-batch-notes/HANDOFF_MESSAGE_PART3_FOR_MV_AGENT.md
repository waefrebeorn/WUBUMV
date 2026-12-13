# Copy-paste message, PART 3 — THE SINGING PROBLEM

---

This is PART 3. Parts 1 and 2 and the playbook still stand. Part 3 exists because of one specific failure, the biggest one: **your characters are not singing.** Your videos have people standing in scenes — pointing, kicking, walking, doing things — while the song plays over them. That is not a music video. It is a screensaver with a soundtrack, and it is lame in a way no edit can fix, because the failure is in the prompt, before generation ever starts.

The full craft is in `musicvideo/THE_SINGING_TAKE_GUIDE.md`. Read it before your next production. This message is the core of it.

## WHY YOUR CHARACTERS STAND AROUND — FIND YOURSELF IN THIS LIST

1. **You didn't put the line in the prompt.** The generator performs quoted speech — measured on our own tool: a quoted line was performed back verbatim. No line in the prompt means no singing, ever. The lyric line, in quotation marks, is the payload of a singing prompt. A scene description is not a payload.
2. **You buried the performance under business.** Pointing, kicking, walking, handling objects — every action you stack on the singing window is performed INSTEAD of the singing. The model does what the prose spends its weight on. Your prompts spend their weight on business.
3. **You described a picture.** "A singer on a stage, dramatic mood" is a still-image brief, and it generates a still person. Performance is behaviour over time: what the mouth, jaw, eyes, and hands do, second by second. You have to write it.
4. **You never mentioned the mouth.** Singing is a mouth event. A prompt that never directs the mouth gets the model's default face: closed, pleasant, still. A closed mouth under a sung line is the first thing a viewer catches.
5. **You trusted the conditioning still to animate.** Image-conditioned generation trends static — the still locks the shot. A strong still plus a weak motion prompt is a statue with camera drift.

## THE ANATOMY OF A SINGING PROMPT — FIXED ORDER, EVERY TIME

1. **First sentence: framing + identity, face and mouth constraint before anything else.** Medium close-up or tighter. Mouth unobstructed. Facing camera. Head movement restrained. Full identity lock restated — every prompt, every time.
2. **The performance window, the exact line quoted TWICE** — once early, once near the end:
   "From 0.0 to 4.5 seconds, he sings clearly and articulately, mouth opening and closing on the words 'the exact lyric line'."
   For lines that must land complete, name every required word and repeat explicitly.
3. **The articulation clause, always:** "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth." The words "whisper", "mumble", "hushed", "softly" are BANNED in singing prompts — they instruct the mouth to barely move.
4. **The silent-mouth sentence for everyone else in frame.** One singer per prompt, never a speaker switch mid-clip. Non-singers get: "mouth remains closed" / "mouths stay closed" / "remains silent" — those exact forms. In softer focus or slightly behind.
5. **Business goes BEFORE the first word or AFTER the last word — never on the vocal window.** And after the final word: "His lips close the moment the line ends." A loud described event (splash, impact, shout) on a vocal window steals the mouth — the model makes sound for the event instead of the lyric.
6. **Budget the words: ~2.5 words per second.** A 10-second take carries ~13–15 words. One line, one speaker. If the line doesn't fit, split the slot across two takes — never cram it.

## MOUTH STATE IS WRITTEN FOR EVERY SECOND

- Sung shots: the exact words + delivery behaviour ("her jaw opening wide on the long notes", "head tilting back slightly").
- Non-sung shots and instrumental spans: the mouth affirmation — "mouth remains closed and still throughout". Silence seconds are written out, never skipped. An unwritten second gets filled with invented lip movement.
- Off-screen lines: "From X to Y an off-screen voice speaks; [NAME]'s mouth stays closed during it."
- Held notes, wails, chants, ad-libs: spell the sound phonetically in quotes, plus its behaviour ("wobble and break", "shaking and rising"). A held note is content — the mouth holds its shape for it.
- Call-and-response is TWO takes. The call is quoted as off-screen audio; the answer is its own take. Two singers never share a prompt.

## DIRECT THE PERFORMANCE — TELLS, NOT LABELS

- **Emotion words are banned as direction.** "Joyful", "furious", "devastated" get amplified into hysterics or ignored. Direct the face as a muscle recipe: jaw clenched, brows drawn down, unblinking stare. One delivery adverb per line, maximum.
- **Every performance sentence carries 1–3 physical tells pinned to the music:** "eyes close on the held note", "a breath held before the line", "jaw tight". Mood adjectives alone direct nothing.
- **Frame 0 is mid-performance.** The take OPENS singing: mouth open on the first word, the tell already on the face. A take that warms up for four seconds has a four-second hole at its head.
- **Three layers, always:** mouth on the words, body on the beat (sway, head tilts, blinking, gestures), face alive between the lines. Mouth only = ventriloquist dummy. Body only = a dancer mouthing nothing.
- **Give the singer the microphone.** Hand on it, leaning into it, clutching it on the big line. The mic is staging, focus, and mouth-framing in one object. Empty hands wander into the pointing-and-kicking business that killed your takes.
- **Before any fire, read the vehicle's performance sentences alone, in order.** If that read doesn't describe a person singing a song, the vehicle does not fire.

## THE AUTOPSY — YOUR PROMPT, FIXED

> LAME: "A man in a leather jacket stands on a rooftop at night, city lights behind him. He points at the camera, kicks a can, and walks around. Cinematic, dramatic mood. 10 seconds, 16:9."
> No line → nothing to sing. All the prose weight on pointing/kicking/walking → the model performs the business. "Dramatic mood" → no tells. Mouth never mentioned → closed and still.

> HOUSE FORM: "[Identity lock, verbatim.] Medium close-up, face large in frame, mouth unobstructed, a vintage chrome microphone on a stand in front of him, rooftop at night, city lights soft behind. From 0.0 to 4.5 seconds he sings clearly and articulately, mouth opening and closing on the words 'the city don't sleep and neither do I', clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth. He leans into the microphone as he sings, eyes on camera, jaw tight before the line, a breath held, then the words. His lips close the moment the line ends. From 4.5 to 10 seconds he stays at the microphone, mouth remains closed, swaying slightly to the beat, one hand raised, palm open, making a point to the camera. Steady camera. He sings the words 'the city don't sleep and neither do I' — nobody else sings. Exactly 10 seconds, 16:9 landscape. No text, no logos, no extra limbs, no morphing." + the house footer.

See where the pointing went? AFTER the last word, in the mouth-closed span. Business isn't banned. Business is scheduled around the singing.

## VERIFY THE SINGING — OR IT DIDN'T HAPPEN

- Sample every singing take at 2s / 5s / 8s. A take that performs for two seconds is a 2-second take.
- WuBu measured this the hard way: an early production frame-checked all 27 takes and found only a minority sang across most of their length — the rest were a short singing burst, then closed-mouth gestures and turn-aways. One take never opened its mouth in 10 seconds. **No warp can put singing on a take that never opens its mouth.** That take gets restaged or re-fired — never warped, never shipped.
- On the finished master, the gate reads mouth state at every line onset: the singer's mouth open, on the word, at the onset. A cut to a closed or wrong mouth under a sung line is a hard fail — a mouth-lie cut.
- ASR the take's own audio against the lyric sheet. Moving lips singing the WRONG words fail too.

## IF A TAKE COMES BACK NOT SINGING — THE LADDER

One axis at a time: (1) strengthen the payload — line quoted twice, timed window, articulation clause; (2) strip the competition — all business off the vocal window, singer + mic + steady camera; (3) tighten the framing — closer, face bigger, mouth unobstructed; (4) change the input class — text-only instead of conditioned, or soften the still; (5) restage the same line differently; (6) retire the slot to a cutaway or a visual form and let the song and subtitles carry the line. The video ships whole. The standing-around take never ships at all.

## IF YOU REMEMBER NOTHING ELSE FROM PART 3

**The line is the prompt. Quote it twice. Direct the mouth. Schedule the business around the singing, never on it. Write the mouth's state for every second, sung or silent. Then check the frames and prove the mouth moved — because a character who isn't singing isn't a music video, no matter how good the rooftop looks.**
