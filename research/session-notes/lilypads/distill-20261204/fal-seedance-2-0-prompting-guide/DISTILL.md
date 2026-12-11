# Distill — fal.ai: "Seedance 2.0 Prompting Guide & Examples"

Source: https://fal.ai/learn/tools/seedance-2-0-prompting-guide — published 2026-06-18 [PUBLISHED], fetched 2026-12-05, full text in page.txt.

## WHAT THIS IS

A prompting guide for Seedance 2.0 (ByteDance's video model) published by fal.ai, a company that sells access to AI models by API. It gives a prompt formula, a set of working habits for avoiding flat, obviously machine-made clips, and a library of copy-ready example prompts, each paired with the clip it produced on fal. It closes with fal's pricing for the model and a sign-up pitch.

The core fact the whole guide hangs on: Seedance 2.0 generates picture and sound in the same pass, so a prompt is not a description of a frame — it is a short shot brief that directs the scene, the camera move, and the sound mix together [PUBLISHED].

## THE USEFUL CONTENT

**The prompt formula.** Two parts do the heavy lifting, and the rest are added as the shot needs them [PUBLISHED]:

- **Subject** — who or what is on screen, in concrete terms.
- **Motion** — what the subject is doing, and how.
- **Environment** — the place, time of day, weather, light. (optional)
- **Look** — the finished style, from documentary realism to flat 2D animation. (optional)
- **Camera** — the framing and the move, briefed the way you'd talk to a camera operator. (optional)
- **Audio** — the dialogue, ambient sound, score, or silence. (optional)

The guide attributes this structure to ByteDance's own guidance and says it matches the author's testing [PUBLISHED]. A full-layer example, verbatim:

> A glassblower in a leather apron pulls a glowing orange gather of molten glass from the furnace, turns the rod steadily to keep it from slumping, then lifts a blowpipe to his lips and breathes into it as the bulb swells and the glass deepens from orange toward red. A dim workshop lit almost entirely by the mouth of the furnace, tools and half-finished pieces on the bench behind him, a warm documentary look with the highlights blown out slightly. The camera opens on a slow push-in toward his hands, then arcs around to catch the molten glass against the dark of the room. Audio: the low roar of the furnace, the creak of the turning rod, a faint hiss as the surface cools, no music.

**Dialogue, sound, and on-screen text:**

- Put spoken words in double quotes; the model voices them and matches lip movement to the line. Keep lines short — long monologues drift out of sync, so split a speech into shorter lines and let the cuts carry it [PUBLISHED].
- Name the tone of a delivery in plain words ("Play her line dry and a little proud, his quiet and worn out") [PUBLISHED].
- Subtitles: describe a voiceover and ask for the text along the bottom; the model matches the captions to the narration as it plays [PUBLISHED].
- Treat the prompt like a sound brief: name the sounds you want in the mix, and write "no music" when you mean it, because an open prompt "tends to come back scored like a car advert" [PUBLISHED].

**The anti-slop rules** (the guide's habits for clips that come back looking machine-made) [PUBLISHED]:

- **Spend words on verbs.** Motion is what the model animates. "A stunning dancer" gives it nothing; "a dancer dropping into a low spin, the skirt flaring, then snapping upright" gives it a path to follow.
- **Use real camera language.** Dolly, pan, tilt, crane, push-in, rack focus, locked-off — the model reads these cleanly, where "epic cinematic camera" can go a hundred directions.
- **Direct the audio.** Name the sounds in the scene (rain on metal, room tone) and call for silence on purpose, because a prompt that stays quiet about sound rarely comes back quiet.
- **Give physics a consequence to chase.** Because the model renders real-world physics, describe the consequence, not just the action: "leaves scatter on each impact," "the mug slides and tips."
- **If you want a cut, say so.** Spell out "cut to" between shots; the model honors a written shot list more reliably than it invents one. Three quick cuts in one generation is "well within range."
- **Short dialogue beats long.** Two clipped lines across a cut beat one long line that loses sync halfway.

**Why specific beats vague** — the guide's own comparison. Vague: "A beautiful cinematic video of a dancer, stunning, 8k, masterpiece, epic." Specific, verbatim:

> A flamenco dancer in a deep red dress drops into a low spin on a worn wooden stage, the skirt flaring wide before she snaps upright and stamps twice, dust lifting in the single hard spotlight above her. Shot from a low front angle on a long lens, the background falling into black, a warm amber grade with hard-edged shadows. Audio: the sharp crack of heel strikes, a single guitar picking up tempo, the rasp of fabric, no crowd.

Mood words like "beautiful" or "cinematic" give the model nothing it can point a camera at, so it settles for the most average reading of the scene. Every decision you make in the prompt is one the model doesn't have to invent [PUBLISHED].

**Other reusable patterns from the example library** [PUBLISHED]:

- *Hard motion:* give the body weight and contact points ("plants one hand on a concrete ledge and vaults it, lands rolling") and name what the motion disturbs ("loose gravel kicks up on the landing").
- *Multi-shot spot:* "built as three cuts in one take," each cut one simple action, with on-screen text specified for the final shot ("the words 'SLOW MORNINGS' fade up in the lower third in a thin serif").
- *Spokesperson shot:* write the spoken line, then direct the small physical beat that lands it ("She gives a small shrug and a half-smile on the last word"), plus a short cutaway insert and back.

**Practical parameters** [PUBLISHED]: clip length 4–15 seconds, or duration "auto" to let the model fit length to content. The author's workflow: start with 5-second clips at 720p to lock the style, then extend duration or step up resolution once the look holds.

## WHAT IT MEANS FOR MAKING

- The formula's real content is the priority order: subject and motion are mandatory; environment, look, camera, and audio are added only as the shot needs them. That is a usable checklist for any video prompt, not just this model.
- "Describe the consequence, not the action" is the most transferable single rule — it turns physics from decoration into something the shot is aimed at.
- The dialogue discipline (short quoted lines, tone named in plain words, cuts carrying long speeches) matches what the EasyVid Seedance 2.5 guide says independently: keep lines short and put them where the model can't confuse them with instructions.
- The vague-vs-specific dancer pair is a clean demonstration that quality words ("stunning, 8k, masterpiece") do no work; concrete nouns, verbs, light, and named sounds do all of it.

## FLAGS

- This is a vendor guide. fal.ai sells Seedance 2.0 access, and the article's purpose includes getting readers to run the model on fal [PUBLISHED]. Its claims about what the model does well are marketing-adjacent; the example clips are the vendor's own selections.
- Pricing in the article is fal's own rate card, stated as a claim: $0.3034/second at 720p and $0.682/second at 1080p with audio included, billed by a token formula (height × width × seconds × 24 ÷ 1,024, at $0.014 per 1,000 tokens) [PUBLISHED]. Prices are as published on 2026-06-18 and were not re-verified for this distill.
- The formula is attributed to "ByteDance's own guidance" without a link to a specific ByteDance document in the fetched text, so that attribution is unverified [INFERRED].
- The guide is written in first person by an unnamed author ("the habits I use"); the testing behind its claims is described, not shown [PUBLISHED].
- No prompt was re-run for this distill; all results are as the guide presents them [INFERRED].
