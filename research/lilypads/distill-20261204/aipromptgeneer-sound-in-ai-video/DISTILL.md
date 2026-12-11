# Sound in AI Video — how to prompt dialogue, effects and music

Source: https://aipromptgeneer.com/craft/sound-in-ai-video/ (fetched 2026-12-05)

## WHAT THIS IS

A how-to guide from AI Prompt Geneer, a site that publishes plain-English AI prompting guides with dated sources. This page explains how to write sound into the prompt on video models that generate their own audio, and what to do when the model cannot. The page says it was checked 12 October 2026 and updated 4 November 2026 [PUBLISHED].

## THE USEFUL CONTENT

**Write sound as four separate layers, or the model guesses the ones you leave out** [PUBLISHED]: dialogue, sound effects, ambience (the background bed), and music. Music is the layer models most often add when nobody asked for it, and generated music is mixed into the clip and hard to remove later.

**Dialogue syntax — speaker, colon, exact words, no quotation marks** [PUBLISHED]. Google's newest Veo guide (updated 9 October 2026) gives the example: `A woman says: My name is Clara.` The reason given: quotation marks can make the model render the spoken words as text inside the picture. Google's older pages (the Gemini API page and the October 2025 prompting guide) still use quotation marks, so the vendors' own docs disagree; the site follows the newest guide. Working pattern from the page's examples:

- Give the delivery in words before the colon: "She looks up at someone off camera and says quietly: You came back."
- With two speakers, pair every line with its speaker, and describe each speaker with the exact same words every time — a new description can read as a new person. Kling's 3.0 guide puts the delivery in brackets: `Mom (softly, in a surprised tone): Wow, I didn't expect this plot at all.`
- One short line per person per clip is the safe default. Read the line aloud against the clip length; a line that does not fit gets rushed, cut off, or the mouth speeds up.
- Spell names, brands and acronyms the way they sound, or the model mispronounces them.
- State the language if it matters. Kling 3.0 speaks Chinese, English, Japanese, Korean and Spanish; a line written in any other language gets translated into English [PUBLISHED].

**Effects and ambience use labels** [PUBLISHED]: Google's Veo guide writes them straight into the prompt as `SFX:` and `Ambient noise:`. Example: `SFX: the mug is set down softly on the wooden table. Ambient noise: a clock ticking, faint birdsong outside the window.`

**Tie every sound to an action or a timecode** [PUBLISHED]. Seedance's prompt guide states it as a rule: "Attach each sound cue to an action or timecode and define whether music rises, holds, or resolves." "The door slams as she leaves" lands in the right place; a floating list of sounds does not.

**Timestamp blocks for multi-beat clips** [PUBLISHED]. Google's Veo 3.1 guide splits one clip into timed sections, each with its own picture and sound:

```
[00:00-00:03] Wide shot, an empty train platform at night, fog under the lights. Ambient noise: a low electrical hum, distant traffic. No music.
[00:03-00:06] Medium shot, a train pulls in from the left and stops. SFX: brakes squeal, then a hiss as the doors open.
[00:06-00:08] Close-up, an old woman steps off the train and looks around. SFX: her cane taps once on the concrete. A single soft piano note begins and holds.
```

**Say what you do not want** [PUBLISHED]. Seedance's guide wording: "For audio: no background music, no dialogue, or ambience only—state the intended audio behavior instead of simply asking for 'good sound'." If you plan to add your own music in the edit, write "no music" in every prompt.

**Which models generate sound** [PUBLISHED, vendor docs as read by the site in October 2026]: Veo 3.1 (dialogue, effects, ambience; audio always on in the Gemini API — no off switch there), Kling 3.0/4.0 (dialogue, ambience, effects, lip-sync; 4.0 adds stereo), Seedance 2.5 (dialogue, ambience, effects, music), Grok Imagine (audio track by default, lip-synced speech on 1.5). If a tool's docs never mention audio, assume the clip is silent.

**Off switches and the no-audio route** [PUBLISHED]: xAI's API takes `generate_audio=False`; Runway's API has an audio switch for the Veo 3.1 it hosts. When the model has no audio, generate the picture silent and build the sound separately: a text-to-speech voice or a real recording, effects from a sound-effects generator (ElevenLabs' API makes effects up to 30 seconds per generation, with a seamless-loop option), music from a music tool, and a lip-sync tool if a face must move to a separate voice track. Google also says Veo 3.1 sometimes refuses a clip because of its audio — if a dialogue prompt keeps failing, retry without the spoken line and add the voice afterwards.

## WHAT IT MEANS FOR MAKING

This is the prompt-side half of getting characters to actually speak and sing on camera: the exact line goes in the prompt with the speaker named and a colon, the delivery is stated as a separate direction, and nothing else in the shot competes with the mouth. The "no music" rule matters most for music-video work: if the real song is added in the edit, any music the model invents is baked into the clip under the vocal and cannot be pulled out, so every take prompt needs the negative stated. The timestamp-block method directs a multi-shot clip whose sounds must change on cue — a door slam on the cut, a note held under the last shot. The four-layer split is also a checklist when a take comes back wrong: which layer failed — the line, the effect, the room tone, or music that was never asked for.

## FLAGS

- All model capabilities, dates and syntax claims are [PUBLISHED] from vendor docs as read by the site in October–November 2026; none were re-tested against the live models for this distill.
- Google's own pages disagree on quotation marks versus the colon. The colon choice is the site's own reading of which Google page is newest [INFERRED by the site, stated openly on the page].
- Model availability moves fast: the page itself reports that Google shut down the Veo 3.1 preview models in the Gemini API on 22 October 2026 and points to `gemini-omni-1.1-flash` as the replacement [PUBLISHED]. Check the current model name before building a workflow around any of these.
- The page links to separate per-model cheat sheets (Veo, Kling, Seedance, Grok Imagine) that were not fetched here; model-specific syntax beyond the quotes above lives there. Its section on real people's voices is a pointer to consent and disclosure rules, not prompting advice.
