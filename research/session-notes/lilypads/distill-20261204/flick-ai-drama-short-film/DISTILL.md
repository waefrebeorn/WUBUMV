# Flick — "How to Make an AI Drama Short Film" (7 steps)

Source: https://flick.art/blog/guides/how-to-make-an-ai-drama-short-film (Flick blog guide, by Zoey Z., last updated Oct 23, 2026) [PUBLISHED]

## WHAT THIS IS

A seven-step method for AI drama shorts, drawn from Flick's own count of the 1,527 video prompts behind 17 films made in Flick (by the Flick team and the Summer 2026 Flick Residency), totalling 82 minutes of film [PUBLISHED]. Its opening rule: start from a character sheet, then write every shot around one face, one emotional change and one sound choice — close-ups for the moment a feeling changes, pauses in the dialogue, a locked camera, no score [PUBLISHED]. Each step is shown with a real shot and the exact prompt that made it.

## THE USEFUL CONTENT

**Step 1 — Build a character sheet.** Before any shot, make a turnaround and an expression sheet: one wide image, six close-up panels of the same face in the moods the story needs (for Evelyn in *Drop of Water*: "neutral calm, determined focused, fearful scared, sad grieving, intense fierce, and tender emotional"), with a full written description of the person, "100% identical likeness to the reference, plain pure white seamless background, even flat lighting… No scene, no props, no other people" (GPT Image 2) [PUBLISHED]. In shot prompts the sheet is then called by name with an @ reference, e.g. `@Vivi Lovell Character Sheet` (*One More Day*) [PUBLISHED].

**Step 2 — Go close for the turn.** The moment feelings change is shot as one face, one emotion, one line: extreme close-up, background out of focus. Example (*One More Day*, Seedance 2.0, reference-to-video): "Extreme close up on Vivi, the hospital wall behind her, out of focus. Hope floods Vivi's face. She nods and says in voice of @Maya's Warning Label : 'Yes. Please.'" — the voice itself comes from a referenced clip [PUBLISHED]. A third of all prompts in the corpus ask for a close-up [PUBLISHED].

**Step 3 — Write the pause.** Silence is written into the prompt as explicit beats, with anything that would break tension banned (*Drop of Water*, each line its own Kling 3.0 4K shot started from the last frame of the one before): "He slowly turns his head toward Evelyn and waits. Evelyn doesn't answer immediately. She holds his gaze in complete silence for two long beats, her face unreadable, exhausted, resolute. No camera movement. No smoke, dust effects, or visual changes… Finally… Evelyn quietly says, 'She made her choice… when she drank the toxic water.' She continues looking at Ken after speaking. Hold the silence for another beat. Natural cinematic performance, restrained emotion, realistic facial micro-expressions, no dramatic gestures, no additional movement." [PUBLISHED]

**Step 4 — Play it as one take.** A whole scene can be a single 15-second Seedance 2.0 shot with the dialogue written as screenplay lines with speaker names (VIVI: / FATHER:), ending on a line of pure intention rather than action: "Everyone laughs. For just a moment, everything is perfect." [PUBLISHED]

**Step 5 — Lock the camera.** Stillness makes one small movement carry the scene: in *La fille dans le parc* (Kling O3) the giant is animated with a single instruction — her eyes; everything else stays still [PUBLISHED]. 43% of the corpus prompts lock the camera [PUBLISHED].

**Step 6 — Cut the score, keep the room.** Tell the model to drop the music or it may add some: 10 of the 17 films write "no music," "no score" or "foley only" [PUBLISHED]. Sound is designed in the prompt, not left to chance — *Anger is Stolen from the Market* (Seedance 2.0) uses a structured prompt with headed sections: "Audio: No music. Foley only — room ambient, a rising tension hum barely present under the scene," then Characters (with "Exact face, hairstyle, outfit, body proportions"), Visual Style ("Photoreal cinematic… tight singles, slow push-ins as the revelation deepens. Minimal camera movement"), Scene Duration ("6 seconds"), a Shot Breakdown, and a Foley Sound Design section that even scores the acting ("the first crack in her composure — small, controlled, but present") [PUBLISHED]. The guide's check: play the clip with sound on to hear it [PUBLISHED].

**Step 7 — Add grain, go handheld.** Grain plus a handheld camera "make a shot feel remembered, not produced" [PUBLISHED]: 8 of the 9 clips in *a slow kind of still* (Kling 3.0) open with the same two phrases, with only a few words of action after them; *Boxing at the Opera* uses the same recipe for a fight — slow motion, a slow pan in, analog grain [PUBLISHED].

**What the 1,527 prompts show** (Flick's keyword count over the films' public canvases, matched 2026-10-17; a prompt can count toward more than one move) [PUBLISHED]: lock the camera 43% (650 prompts); cut the music 46% (696); go close 33% (506); go handheld 31% (473); name the character via an @ sheet/turnaround reference in 375 prompts.

**Models and workload** [PUBLISHED]: Seedance 2.0 and 2.5 made 967 of the 1,547 video clips; Kling was picked for dialogue and multi-shot handheld scenes. Images came mostly from Nano Banana Pro (575 generations), GPT Image 2 (302) and Nano Banana 2 (260); voices from Eleven v3. Generation counts per film ran from 23 to 617 (median 131) images, clips and voice lines — e.g. *The Herder* (4:27) took 617, *Still Time* (18:04) took 539, *One More Day* (5:38) took 183 [PUBLISHED]. Character consistency, per the guide's FAQ: make the sheet first, then reference it in every shot prompt [PUBLISHED].

## WHAT IT MEANS FOR MAKING

- Drama in these films is built from restraint, and the restraint is written into the prompt as plain instructions: locked camera, no music, foley named, silence given a beat count, movement banned by name. Nothing is left as a default the model can fill with stock drama.
- One shot = one face, one emotional change, one sound choice. The turn of a scene is a close-up; wide shots and camera moves are the exception, not the base.
- The character sheet comes before the script's shots, and it includes the expressions the story will need — consistency is prepared, not repaired. Voices are locked the same way, by referencing a voice clip by name.
- Dialogue scenes chain: each line its own shot, started from the last frame of the previous one. A one-take scene is the alternative, with screenplay-format lines inside a single generation.
- Sound is part of the prompt's structure, with its own section — including negative instructions ("no music") and the room tone that replaces the score.

## FLAGS

- This is Flick's own guide promoting Flick: the stats come only from films made on Flick's platform, every example links to a clonable Flick workflow, and the FAQ ends in Flick's free-credit offer [PUBLISHED]. The percentages describe Flick users' prompts, not AI filmmaking in general.
- The percentages are Flick's own keyword counts, not hand-checked coding — the guide itself explains the method ("We matched keywords in the video prompts saved on each film's public canvas") [PUBLISHED], so a prompt counts as "locks the camera" if it contains "locked," "static camera" or "no camera movement," whether or not the shot actually stayed still [INFERRED].
- Vendor capability claims appear as flat statements, e.g. "In Flick, Seedance 2.0 lists native audio with lip sync" [PUBLISHED] — these are Flick's claims about the models, not independently tested here.
- The guide's prompt quotes are presented by Flick as the exact prompts that made the shots [PUBLISHED]; there is no way to verify from the page how many attempts each shot took, and the per-film generation counts (median 131) suggest the shown prompt is the one that worked, not the only one tried [INFERRED].
