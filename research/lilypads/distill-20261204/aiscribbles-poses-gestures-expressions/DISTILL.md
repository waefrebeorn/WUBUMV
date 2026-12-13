# AI Scribbles — "Poses, Gestures, and Expressions" prompt guide

Source: https://www.aiscribbles.com/guide/poses-gestures-and-expressions/

## WHAT THIS IS

A reference guide [PUBLISHED] for describing people in AI image prompts. Its whole argument is in the first line: "Describe people through observable body mechanics rather than vague emotional labels." Instead of a word list for moods, it gives a fixed order for building a person description, a vocabulary of named poses with the exact prompt wording for each, a parts-based vocabulary for faces, and ready-made "recipes" that combine face parts into readable expressions. No tests or measurements — it is a wording reference, and the wording is the value.

## THE USEFUL CONTENT

**The build order.** Every person description follows the same slot order [PUBLISHED]:

```
[count and identity] + [body orientation] + [weight and limb position] + [hand action] +
[head and gaze] + [facial expression] + [interaction/contact]
```

Worked example, verbatim: `one older adult standing in left profile, weight on the rear leg, both hands gently cupping a mug at chest height, chin slightly lowered, looking at the rising steam with relaxed eyelids and a faint closed-mouth smile`.

**Orientation is set per body part, not per person.** When a pose turns, name head, shoulders, torso, and hips separately: `hips face away, shoulders twist back, head turns toward camera`. The orientation table gives a term, what it looks like, and the cue phrase — e.g. contrapposto = `relaxed contrapposto stance`; three-quarter = `body turned three-quarters camera-left`; foreshortening = `foreshortened hand reaching toward camera`.

**Poses are named by mechanics, not by mood.** Standing: neutral, contrapposto, wide/narrow/staggered stance, lunge (state direction and depth), tiptoe/relevé, leaning (name which part bears contact, "include contact shadow"), hands on hips/akimbo, slouched, braced against wind. Seated/kneeling/reclining get the same treatment (perched, side-saddle, half-kneeling, crouch, supine, prone, fetal curl), each defined by where the weight sits.

**Action needs a phase and a counterbalance.** Walking and running are broken into gait phases — mid-stride, heel strike, toe-off — and jumps/throws into takeoff, apex, landing / wind-up, release, follow-through. For believable motion, state support and counterbalance: `left foot planted, right leg swinging forward, left arm back and right arm forward`. Carry and lift prompts must name the object, hand, contact point, and the posture the weight produces.

**Hands: one clear job each.** The guide's rule: "Hands are easier to generate when each has one clear job." It names grip types (pinch, precision, power, cradle, cup), arm positions with cue wording (e.g. self-embrace = `arms wrapped around torso, hands gripping opposite upper arms`), and gives a full sentence to use when hands must be right: `both hands fully visible, five naturally separated fingers on each, left hand holding the cup handle, right palm supporting the base`.

**Faces are assembled from parts.** "Emotion words can be ambiguous. Combine brow, eyelid, cheeks, lips, jaw, and gaze." Each part gets observable states — brows raised / inner brows raised / drawn together (vertical glabellar crease) / one brow raised; tear-filled eyes vs. a tear track; pressed vs. pursed vs. downturned lips; clenched jaw as "masseter tension." The expression recipes then combine parts, verbatim examples:

- Quiet sadness: "Inner brows raised, lowered gaze, slightly downturned closed lips."
- Fear: "Raised drawn-together brows, widened eyes, tense lower lids, mouth stretched or open."
- Skepticism: "One brow raised, slight squint, one mouth corner tightened."
- Genuine joy: "Broad smile, raised cheeks, outer-eye creases, open posture."
- Fatigue: "Heavy eyelids, relaxed facial muscles, slumped posture, mouth slightly open."

**Two people and groups need contact geometry.** A hug prompt names frontal/side/rear and "which arms pass over/under"; holding hands means "identify each person's side and grip; arms bridge the gap without merging"; passing an object means both sets of hands meet "at a believable transfer point." Group shapes are named arrangements (formal row, staggered rows, semicircle, triangular group, conversational circle, team huddle) each with its spacing logic.

**Description stays factual.** Physical traits are "visual facts without turning them into mood shorthand"; for realistic skin: `natural pores, varied undertones, subtle subsurface warmth, unretouched texture`. Mobility aids get "contact, grip, and geometry as carefully as any other prop." Closing rule: "Prioritize clear anatomy and one readable action per limb. Add emotion through facial and postural evidence rather than contradictory adjective lists."

## WHAT IT MEANS FOR MAKING

- This is a slot order we can lift whole for any still or first-frame prompt: identity → orientation → weight/limbs → hands → head/gaze → face → contact. It lines up with the corpus's recurring lesson that a prompt should describe visible mechanics, not labels — the same reason muscle-level phrases beat emotion words in expression work.
- The expression recipes are the direct fix for the "standing around with a default face" failure: instead of writing an emotion word, paste the part-combination (brows + lids + mouth + posture) for the beat.
- The per-part orientation line (`hips face away, shoulders twist back, head turns toward camera`) and the counterbalance line are cheap additions that target exactly the poses that come back wrong: turned bodies and mid-motion figures.
- The hands sentence and "one clear job per hand" are worth keeping verbatim as a standing block for any frame where hands are visible and doing something.
- For two-character frames, the contact-geometry rules (over/under arms, named grip sides, transfer point) address the merged-limbs failure directly, in stills and in first frames for video.

## FLAGS

- Written for still-image prompting [PUBLISHED scope]; using it for video prompts or first frames is transfer, not something the guide itself claims [INFERRED].
- No tests, counts, or failure rates anywhere — every cue is the site's stated guidance, not measured behaviour [PUBLISHED].
- No author or date appears in the fetched page text; the site (AI Scribbles) publishes prompt guides, so treat it as practitioner reference material, not documentation from a model maker.
- The direct fetch was bot-walled (403) and no Internet Archive snapshot of this URL exists; the text here was retrieved in full through the browser fetch route on 2026-12-05, so the distill rests on a complete read, not a partial one.
