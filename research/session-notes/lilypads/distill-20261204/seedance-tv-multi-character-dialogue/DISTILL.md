# DISTILL — Seedance 2.5 Multi Character Dialogue: How to Generate Consistent Two-Person Scenes (seedance.tv)

## WHAT THIS IS

A how-to guide on the Seedance site for generating two-person dialogue scenes in Seedance 2.5: how to set up per-character references, how to structure a conversation as timed beats, and how to fix the standard failures (identity leak, role leak, side-swapping, frozen listeners, overlapping audio). It is a vendor-side guide for the model it describes [PUBLISHED], written as production method rather than a feature list. The transferable part is the beat-and-anchor discipline, which is model-agnostic in shape [INFERRED].

The core idea: a dialogue shot fails when the model has to guess who owns a line, where the listener looks, and which details belong to which person. The fix is "not more adjectives" but a production map — one reference per person, a role name for each reference, and a beat sheet that assigns every moment a clear owner.

## THE USEFUL CONTENT

### References: one clean single-person image per character

- Prepare **one reference image for each character**, not one image containing both. Ideal: a sharp single-person view with a readable face, hairstyle, silhouette, and outfit.
- Make the differences between the pair deliberate and factual. If both people have dark hair, dark coats, and similar height, the model has less to separate.
- Avoid couple photos, crowded group images, and references with inconsistent lighting or heavy background detail.
- Label the references and use the same labels in the prompt. The label is a production handle: do not swap it for "the woman", "she", or a shorter synonym in the next beat.

Verbatim anchor examples from the page:

```
Character A: woman with a blunt dark bob, rust-red raincoat, cream sweater, canvas shoulder bag.

Character B: man with short curly black hair, navy field jacket, grey T-shirt.
```

```
Character A: tall man with silver-rim glasses, charcoal suit, pale blue shirt, slim black notebook.

Character B: shorter man with a shaved head, olive overshirt, white T-shirt, amber glasses.
```

Anchor rules: a good anchor has a role, hair, clothing colour, and one hero accessory; a great pair has no overlapping visual shorthand. Keep mood, metaphor, backstory, and one-off actions OUT of the anchor — "nervous" or "charismatic" are less stable than observable identifiers.

### The four-beat structure

| Beat | Job | Prompt responsibility |
| --- | --- | --- |
| 1 | Wide establishing shot | Put both characters in the same place and lock screen direction. |
| 2 | Character A speaks | Name A's action, camera angle, and B's listening position. |
| 3 | Character B responds | Reverse the ownership: B acts, A listens in the established position. |
| 4 | Reaction or resolution | Land on a silent look, decision, shared action, or stable hold. |

Every beat must carry five things: **active speaker, dominant action, camera framing, listener position, and continuity anchor.**

The page's working pattern, verbatim:

```
[0–4s] Wide two-shot at a daylight train-station café. Character A sits screen left facing right;
Character B sits screen right facing left. Both remain seated at the same wooden table.

[4–8s] Medium shot on Character A. Character A quietly says one short line and touches the cup;
Character B remains in the right foreground, listening without speaking. Slow, stable push-in.

[8–12s] Medium shot on Character B. Character B answers with one short line;
Character A remains in the left foreground, listening. Same daylight and camera height.

[12–15s] Return to a close two-shot. Both characters pause, exchange a brief look, and hold for 1.5 seconds.
```

Copy each character's anchor phrase **exactly** into each beat; add only the action and camera change around it.

### Native audio and dialogue sync

- Visual and sound instructions should share the same beat boundaries. Write the audio instruction next to the visual ownership: "Character A speaks one short line from 4–8s; Character B listens silently." Then swap roles in the next range.
- Keep each spoken line short; leave a visible response beat instead of asking both characters to talk over one another.
- Distinct voice descriptions ("calm low male voice", "clear restrained female voice") reinforce the role assignment but should match the visual labels, not replace them.
- If lips move before the assigned speaker changes: shorten the sentence, lengthen the shot, regenerate only that beat. Do not add more simultaneous dialogue to fix a two-speaker mismatch.
- Workflow: first validate a silent pass for faces, turns, and eye-lines; then add simple lines and voice contrast.

### Common failures and fixes (verbatim substance)

- **Faces blend after the reverse shot.** Anchors too similar or shortened. Restore the full phrase for both people at every beat opening; make wardrobe or hero prop more distinct.
- **The wrong person speaks.** The prompt names dialogue but not the listener. State both: "Character A speaks; Character B listens on screen right." Keep the next beat symmetrical rather than saying "then he replies."
- **Characters swap sides.** No screen direction set. Set it in Beat 1, then repeat "A screen left, B screen right" in the medium shots.
- **The listener freezes unnaturally.** Give the passive character one quiet task: watches A, nods once, holds the cup, rests a hand on the table. Never ask for separate dramatic actions at the same moment.
- **Audio is late or overlaps.** Shorter lines, a pause between turns, speaker change aligned to a camera beat. "A clean 15-second result is more valuable than a rushed mini-scene."

### Ready-to-copy templates

The page gives three full templates (quiet reunion 15 s 16:9; product-review partners 15 s 9:16; office decision 20 s 16:9) — all follow the same shape: both anchor blocks first, then timed beats, screen direction restated in the medium shots, a held final beat (1.5 s), and a sound line ("Natural room tone, no music" / "No logos or on-screen text"). Full text is in page.txt. Advice: test the structure first with fictional characters, then add supplied references once the timing reads correctly.

### Capacity notes

- Two characters are the most controllable setup; three can work when references are clearly different. For a larger group, generate focused pair or reaction shots and edit them together [PUBLISHED as the guide's recommendation].
- When comparing tools for dialogue work, the page suggests four questions: separate reference per person? prompt can name active speaker and listener in timed beats? controlled starting frame supported? can a broken reverse shot be rerun without rebuilding the whole scene?

## WHAT IT MEANS FOR MAKING

- A two-person scene is a beat sheet, not a paragraph. Every timed beat names speaker, action, camera, listener position, and the continuity anchor — the listener is written into every beat, never left implicit.
- Identity is carried by a fixed label plus a fixed anchor phrase, pasted verbatim into every beat. Synonyms and shortened re-descriptions are a drift source, same as retyping a style block.
- Cast the pair for contrast: the two anchors should share no visual shorthand (hair, coat colour, accessory all distinct), because separation is what the model has to work with after a cut.
- Screen direction is set once in the wide shot and then restated in every medium shot; side-swapping is a prompting omission, not bad luck.
- Build dialogue in two passes: silent pass first to validate faces, turns, and eye-lines, then add short lines. Fix audio problems by shortening lines and regenerating one beat, never by adding more dialogue.
- Groups larger than two should be shot as pairs and reactions and assembled in the edit, not generated as one crowd scene.

## FLAGS

- Vendor guide: seedance.tv is the model's own site, so capability claims ("two characters are the most controllable setup", native-audio behaviour) are the vendor's framing [PUBLISHED], not independent tests. No failure rates or measurements are given anywhere on the page.
- The templates are presented as ready-to-copy but no output-quality evidence beyond one linked demo video is offered; treat them as a starting structure, not a proven recipe [INFERRED].
- Note the direct tension with the razi.pro Veo post-mortem distilled alongside this item: that production found a JOINT line-up image essential (for relative scale and shared style) and warned against separate solo sheets, while this guide prescribes one separate single-person reference per character and warns against images containing both. The difference may be tool-specific (Flow ingredients vs Seedance references) or task-specific (the Veo case hinged on sibling height difference); neither page tests the other's method [INFERRED].
