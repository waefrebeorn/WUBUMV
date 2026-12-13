# Distill — Higgsfield (@mrnobodyy): "How I keep my characters consistent on Higgsfield: 8 tricks"

Source: https://higgsfield.ai/@mrnobodyy/blogs/consistent-characters-higgsfield-8-tricks

## WHAT THIS IS

A short practitioner post on Higgsfield's blog by user @mrnobodyy, dated "Oct 16" on the page (no year printed) [PUBLISHED]. Eight tricks plus a bonus, from making "Max & Willo," a 3D animated short with no dialogue, built solo with one fixed pipeline: Nano Banana Pro for every image, Seedance 2.5 for every shot [PUBLISHED]. It is a tips list, not a test report — no numbers, no failure rates.

## THE USEFUL CONTENT

The eight tricks, with the author's exact prompt wording where he gives it:

1. **Number your references.** Upload them in a fixed order and call them by number using "@": "image 1 = Max, image 2 = Willo, image 3 = the hallway". He says this is "much more precise than describing them vaguely."
2. **Lock scale with words.** With several references, characters drift toward the same size. Describe the character in full in every prompt and state the size outright: "about 2 meters tall, much taller and twice as wide as Max, standing on the floor". A duo reference placed in 4th position anchors the proportions.
3. **Fix with one reference only.** For an edit, upload only the image to fix and change one thing: "Edit image 1. Keep everything identical, change only the size of Willo." Add a second image only to insert a specific object or character — never for mood.
4. **Keep your sets consistent.** For a new close-up in a room already shown, put the validated wide shot as image 1. "The furniture stays exactly where it was."
5. **Chain your shots.** Take the last clean frame of a validated video and use it as the start frame of the next one. "Cuts disappear, the film flows like one continuous take."
6. **Kill idle moments.** End every Seedance prompt with the same closing line: "snappy, energetic animated-feature timing, the action starts in the first second, no slow motion, no idle moments". Then describe the sound you want (in his case no music, no voice) so the temp audio follows the action.
7. **Screen directions that work.** For a character facing the camera, write both the character's side and the screen side: "turns to HIS LEFT, toward the RIGHT side of the screen". "No more left/right mix-ups."
8. **Mouthless character? Bookend it.** Start AND end the prompt with the same line: "the face screen shows ONLY two eyes, never a mouth or smile line". Then check the last frames before you cut.

Bonus: he pastes the same style block at the end of every image prompt — "one coherent film."

## WHAT IT MEANS FOR MAKING

Most of this lines up with what the wider corpus keeps finding, from one maker's bench: point at references by number instead of re-describing them; one change per edit; chain shots from the last clean frame; carry one fixed block of words verbatim from prompt to prompt. Three points add something specific:

- **Scale is a known drift of its own.** Characters with separate references tend to equalise in size; the fix is a stated measurement plus a comparison to the other character, plus a two-character reference whose only job is proportions.
- **A ban the model keeps breaking goes at both ends of the prompt.** The mouthless-character line is repeated at the start and the end, not stated once — the same instinct as the fixed look lines elsewhere in the corpus, applied to a negative.
- **Left/right flips have a wording fix.** Naming the character's own left and the screen's right in the same phrase removes the ambiguity that a bare "turns left" leaves when a character faces camera.
- Trick 6's closing line is a ready-made tail for any Seedance prompt where the pacing sags: it bans slow motion and idle time and puts the action in the first second, as one paste-able sentence.

## FLAGS

- One maker's self-report from one production; every claim ("much more precise", "no more left/right mix-ups") is his experience, with no tests or comparisons published [PUBLISHED as a tips post; effectiveness unverified].
- Tool-specific: the "@" reference numbering and the stills pipeline are Higgsfield + Nano Banana Pro; trick 6's closing line is written for Seedance prompts on that platform. The underlying habits (numbered references, one-change edits, last-frame chaining) transfer; the exact syntax may not.
- The post is dated "Oct 16" with no year shown in the fetched page; the year is not stated here rather than guessed.
- "Max & Willo" itself was not viewed for this distill; nothing here verifies how well the tricks worked on screen.
