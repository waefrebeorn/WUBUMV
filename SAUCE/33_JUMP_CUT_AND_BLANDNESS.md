# 33 — Jump cuts and bland scenes: teach it, then lint it

Two failures the operator named, in order: a jump cut in a retimed
gap ("it had a jump cut noooo"), then the fade used to hide it
("FADE EWWW / TIME MORPHING ONLY"), and bland scenes generally.
This file is the teaching. `tools/c11/lint_prompt.py` is the check.
Run the lint on every scene plan / prompt file before generating:

    python3 tools/c11/lint_prompt.py PLAN.md        # warnings
    python3 tools/c11/lint_prompt.py --strict PLAN.md

## 1. Jump cuts — what they are, why they happen here

A jump cut is a cut where subject, framing, and background stay
nearly the same but time leaps: the head teleports a few inches,
the pose snaps. The eye reads it as a mistake, not an edit.

In this house they come from three places:

1. **Gap trims.** Cutting dead time out of a take (the original
   MV-24 S11 bug). Fix is law already: time-morph through the dead
   footage (25), never cut, never fade, never freeze.
2. **Same-setup scene joins.** Two generated takes of the same
   singer, same framing, cut back to back. Generated takes never
   match pose, so the join always jumps. This is the prompting
   failure: the plan asked for two identical setups in a row.
3. **Cover cuts.** A varied cut of a landed take used to cover a
   refused slot, placed next to its own source. Same framing,
   mirrored or graded — still reads as a jump if adjacent.

## 2. Anti-jump-cut rules (prompt and plan level)

- **Never plan two same-framing takes adjacent.** Between two
  singing close-ups put coverage: a reaction, an insert (hands,
  prop, sign), a wide, a guest. Sing → act → sing was already the
  repair pattern; it is also the anti-jump pattern.
- **Change the shot size or angle by a real amount.** Cut from
  medium close-up to wide, or move camera side. A 10% reframing is
  the worst case: same enough to compare, different enough to snap.
  Rule of thumb from editing: at least ~30° angle change or a full
  shot-size step.
- **Cut on action.** Plan the outgoing take to end mid-motion
  (head turning, hand rising, stepping) and the incoming take to
  start mid-motion in the same direction. Motion carries the eye
  across the cut; a still pose exposes it. In the prompt: end
  state is a movement, not a freeze — except the singing take's
  mouth-closed closure, which is why the next shot must differ.
- **Match eyeline and screen direction.** If he looks frame-left
  at the guest, the guest's reaction looks frame-right back. If he
  walks left-to-right, he keeps walking left-to-right after the
  cut. State gaze direction and travel direction in both prompts;
  generated video will not infer them.
- **Match the light.** Same scene, same light source side and
  color across the cut (02 §6 rule 1, stated identically in both
  prompts). A shadow flipping sides reads as a jump even when the
  pose matches.
- **Insert and reaction coverage is planned, not improvised.**
  Every storyboard lists, per singing slot, the coverage shot that
  can sit before/after it. That list is also the refusal cover
  list (02 §8) — one list, two jobs.
- **Time problems are time-morph problems.** Any urge to cut out
  dead time, hold a frame, or dissolve is routed to 25/31/32.
  The cut is for story, never for timing repair.

## 3. Blandness — the actual disease

A bland scene is one where nothing specific happens: a character
stands in a place, camera drifts, song plays. It survives every
technical check and dies on screen. Causes, in order of frequency:

1. No event. "He sings in the mine" is a location, not a scene.
2. Event not tied to the lyric playing that second (02 §5).
3. Camera move with no reason — slow push-in on everything.
4. Generic adjectives instead of facts ("cinematic", "beautiful",
   "epic") — the model fills the vacuum with stock footage.
5. Same scene repeated with new words: chorus 2 staged identically
   to chorus 1. Repetition in the song needs escalation on screen.

## 4. Anti-blandness rules

- **One specific, visible event per scene, named in one sentence.**
  If the sentence could describe any music video, rewrite it.
  "The wig blows off; he calmly glues it back" is an event.
  "He performs energetically" is not.
- **The event is the lyric.** Lyric-literal (02 §5): the line
  playing is the action shown, harmless version of the joke.
- **Dense first 3 seconds**: hook + gag + likeness. **An event
  every ~3s**, 1.5–2.5 events per 8s scene. Count them in the
  plan; the lint counts event verbs as a smoke check.
- **Camera move with a reason, or locked off.** Push in because
  the confession lands; whip pan because the guest reacts; locked
  off because the gag needs a still frame to read. "Slow cinematic
  push-in" with no because = bland. State the because in the plan
  (not necessarily in the prompt).
- **Escalate repeats.** Each chorus return changes one thing:
  bigger prop, guest joins, set dressing breaks, camera closer.
  Same staging + same framing = jump-cut risk and blandness both.
- **Specific nouns, real light, focal length** (02 §6). Blandness
  is usually missing facts, not missing talent.
- **Devil's-advocate bland check before generating** (per scene):
  1. What happens that could only happen in this song?
  2. What changes between the first and last frame?
  3. If muted, could a viewer retell the gag?
  4. Would this scene survive being the thumbnail?
  Any "nothing / no" = rewrite the scene, not the wording.

## 5. Before / after

Bland + jumpy plan:

> Scene 4: He sings the chorus in the mine. Cinematic slow push-in.
> Scene 5: He sings the next line in the mine, closer. Epic lighting.

Fixed:

> Scene 4 (chorus hit, downbeat): medium close-up 50mm, window
> light camera-left. On "blow" the wig lifts off and lands on the
> coal cart; he keeps singing, mouth open on the held note, eyes
> tracking the wig frame-right. Camera locked off so the gag reads.
> Scene 5 (coverage): insert, hands gluing the wig back, guest
> reacting frame-left looking back at him. Cut on the hand raising
> the glue brush; next singing take starts mid head-turn, wider.

## 6. The lint

`lint_prompt.py` flags, per scene block: no event verb, generic
adjective stack, camera move with no reason word, adjacent scenes
with near-identical framing words, missing eyeline/direction where
a cut is planned, fade/dissolve/jump-cut language, mouth-stilling
words in singing scenes. It is a smoke check, not a judge: a clean
lint does not make a scene good, a dirty lint means read it again.
