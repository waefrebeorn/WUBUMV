> Read first: SAUCE/02, 11, 15, 17, 18, 24, 25, 26, 27. Real person? Likeness comes from
> reference images only — never describe them, never name them in a prompt.
> Invented character? Canon text is allowed and must be marked as such.
> Action follows the lyrics. Something happens every ~3 seconds. Singing
> takes and action takes are made separately and cut together.

# Identity canon — <character>

One character per file. Fill in every section for your track. Delete
nothing; write "not used — Track A/B" where a section does not apply.

**First, pick the track. This choice governs every prompt.**

- [ ] **Track A — real person (likeness-in-image).** Identity lives in the
  reference images only. No description paragraph, no backstory, no
  generic type ("goatee guy" gives a stranger and the take is dead), no
  real name in any prompt — the name itself triggers refusals. Prompt text
  covers action, camera, set, and light only.
- [ ] **Track B — invented character (canon text allowed).** Identity is a
  frozen paragraph pasted word for word. Mark every use:
  `INVENTED CHARACTER — canon text:` so no reader mistakes it for a
  description of a real person.

## Track A — reference binds (one job per reference)

Attach the right three: identity sheets + one composition + max 2 guests.
Use the real sheets from the site the user pointed at; never generate
substitutes. The credit travels with the character: <creator / source>.

| Bind | File | Its one job | What to ignore |
|---|---|---|---|
| [Image1] | | only for face | |
| [Image2] | | only for pose | |
| [Image3] | | only for costume and light | |
| [Image4] | | only for composition | its text |

Open every prompt with, word for word:

> Use the likeness in image exactly: same man, same face, same costume as
> the reference images, likeness 101, do not redesign, do not beautify,
> do not change age. [Image1] only for face. [Image2] only for pose.
> [Image3] only for costume and light. [Image4] only for composition,
> ignore its text. Preserve identity throughout.

(Adjust "same man" to the subject; change nothing else.) Face scale:
large in singing close-ups (face ≥20% of frame height, mouth
unobstructed); under 40% of the frame in action takes. Takes 8s or less
on the likeness lane. Action takes end facing camera — likeness drifts
mid-turn and comes back on the final camera-facing frame.

## Track B — INVENTED CHARACTER — canon text allowed

### Description, close and medium shots — paste word for word, never reword
<age as a number, skin tone pinned, face shape, hair shape, the one
accent and where it sits, signature prop — ≤60 words, fixed internal
order. Paraphrase is drift.>

### Description, wide shots — short form
<silhouette + accent + prop only; from far away the face doesn't matter.
Full text in a wide shot makes the model crop to the face.>

### How this character drifts, and the words that stop it
<what the model gets wrong when you don't pin it — age, skin tone, accent
count or side — and the exact words that fix each one. Never write
"young"; give a number.>

## What never changes / what can change
| Never changes | Can change |
|---|---|
| hair / accent / prop / face | wardrobe per world, light, grade, set, material |

A new look is a new reference, attached only to its scenes. A lasting
change (injury, damage, costume state) gets its own reference made as an
edit of the approved master — never words only.

## Casting and distance test
Make three versions as turnaround + catwalk + expression sheet. Pick the
silhouette that reads at thumbnail size. Then test close-up through wide
to learn how much description (Track B) or face scale (Track A) each shot
size needs. Stills first, always: a character not locked as a still will
not hold in motion.

## Stick plates for this character
Action staging is drawn, not described onto the face: photoreal set +
black stick figure(s) showing the pose, no face, no costume, no likeness
in the plate. The plate carries where and what; the references (Track A)
or canon text (Track B) carry who. Plate prompt shape is in
`templates/scene-plan.md`; plate types P1–P8 are in SAUCE/15 §5.

## Singing takes for this character
Singing and action are separate takes, cut together. A singing take
must pass the singing gate and per-syllable time-morph sync
(SAUCE/24/25/26/27/28/29) before anyone calls it lip-synced; a face too
small, dark, bearded, or in profile makes mouth verification
INCONCLUSIVE, so keep the face large and facing camera in singing
close-ups and say so plainly when verification cannot confirm.

## Ban list for this character
No text, no watermark, no logos, no extra limbs, no morphing, face
unchanged from reference. <Character-specific bans: motifs, accent
colors, lookalikes.> Cast limit written into every prompt: "the only
named character in this scene is <X>; no lookalikes; everyone else is
nobody."

## Before / after
BEFORE (fails — describes a real person in words, names a generic type):
"a handsome man with a goatee and soul patch in a red coat sings in a
palace, cinematic"
AFTER (Track A): "Use the likeness in image exactly: same man, same face,
same costume as the reference images, likeness 101, do not redesign, do
not beautify. [Image1] only for his face. [Image2] only for pose.
[Image3] only for costume and light. Medium close-up, 85mm, window light
from camera-left, right side of face in soft shadow."
Why: the images carry who he is; each image has one stated job; the text
carries only framing, camera, and light. Track B after-form is the same
prompt with the marked canon paragraph in place of the likeness opening.

## How this character enters a prompt (construction order)
Identity opening + framing → binds, one job each → performance window
(exact line quoted twice) or stick-plate action → silent mouths ("mouth
remains closed" for everyone not singing) → articulation clause ("clear
open mouth shapes on every syllable, visible jaw drop, no still mouth")
→ business off the vocal window → real-camera facts → end state →
duration/aspect → ban stack. Full paste-ready shapes:
`templates/scene-plan.md`. Mouth-stilling words never appear: whisper,
mumble, hushed, softly, under breath. Plain verbs only.

## Plate checklist — check before any plate feeds a video
- [ ] Track A: binds match the table, one job each, no description text
- [ ] Track B: canon paragraph verbatim, marked INVENTED CHARACTER
- [ ] Accent count and placement right
- [ ] Signature prop present
- [ ] Adult face
- [ ] Anatomy natural at 100% zoom
- [ ] No text, no logos
- [ ] Colors match the palette
- [ ] Not a near-copy of a plate already used
