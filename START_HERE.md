# START HERE — make a music video in WUBUMV

**New agent? Do this in order:**
1. Read this file.
2. Read [SAUCE/README.md](SAUCE/README.md) and follow path 1,
   "Making a music video".
3. Read [ONBOARDING.md](ONBOARDING.md), taste sections first.
4. Come back here and work the steps below.
Repo map: [README.md](README.md).

WUBUMV is a home version of Slop Cannon: everything an agent needs to turn
a finished song into a finished music video, on free/local tools. No
credits, no queue, no account. Clone the repo, point your agent at it,
give it a song.

## The paste

Give your agent this, with the song attached:

> You are making a music video in WUBUMV. Read `START_HERE.md`, then
> `SAUCE/README.md` path 1, then `ONBOARDING.md` — taste sections first.
> The song is attached; its lyrics are [paste / attached / transcribe and
> check against the audio]. Cast: [who sings, or "invent from SLOPVAULT"].
> Concept: [one sentence, or "propose three, pick the strongest, tell me
> why"]. Rules that never bend: bland is the failure (run the bland check
> on the scene plan before generating anything); never cut or re-time the
> song; a face is on screen no more than half the runtime; every scene
> has a named event; frame 0 is the strongest image. Decide production
> choices yourself and report them. Ask me only about identity,
> irreversible moves, and rights/money. Deliver one 16:9 master and a
> written record of how it was made.

## The job, step by step

1. **Intake.** Measure the song: duration, BPM, structure. Get the true
   lyrics and word timings by forced alignment. Speech recognition can
   screen, never set the clock. (Playbook §3.)
2. **Spirit brief.** Fill in `templates/spirit-brief.md`: what the video
   should feel like, what to avoid, what the opening must do. Write this
   before anything else, or the result defaults to bland.
   (Prompt-craft §8.)
3. **Production bible.** Fill in `templates/production-bible.md`: look,
   cast, who sings what, what must stay consistent, what must never
   appear, beginning, climax, final image.
4. **Identity lock.** For each character, fill in
   `templates/identity-canon.md`. Casting from the Slopcannon world?
   `SLOPVAULT/` says who is popular and what the credit and likeness
   rules are. A real person's likeness comes from reference images only.
   Never describe them in text.
5. **Scene plan.** Fill in `templates/scene-plan.md` against the beat
   grid: numbered scenes between phrases (8 s or less by default, longer
   only where SAUCE/18 allows, never cut through a word), each with a
   story job, a named event, opening/middle/ending,
   SINGING or CUTAWAY with a chosen visual form, the right three
   references (not the whole bank), and exact timing cues for sung lines.
6. **Bland check.** Answer the eight questions in `ONBOARDING.md`. A plan
   that fails does not generate. Fix the plan first.
7. **Plates before takes.** Make location plates and storyboard
   keyframes. Check every plate (accent, prop, anatomy, no text) before
   it feeds a video. Fix the source image, not the frame.
   (Prompt-craft §1–§3.)
8. **Hook scene first.** Generate scene 1 alone. Check identity, motion,
   and mouth timing. Then generate the rest.
9. **Sync.** Quote the sung words when the model can't hear the song.
   Place takes by the visible lips. Check b/m/p mouth closures. Warp
   drift onto the song window (DTW). Cut on downbeats. Keep faces under
   half the runtime. (Prompt-craft §5, playbook §9.)
10. **Type in code.** Lyrics, counters, and titles are rendered in code
    from the alignment. Never generate text in an image.
11. **Master and record.** One 16:9 master. List its flaws honestly in
    the delivery note. Project folder holds the notes, plan, prompts,
    take history, and cutlist. Commit the text record; media goes to
    your archive, never GitHub.

## Where the detail lives

- Taste and prompting: `research/prompt-craft/PROMPT_CRAFT.md` (§8 first)
- What the real Slop Cannon teaches, section by section:
  `research/prompt-craft/DIRECTORS_WIKI_MAP.md`
- The full method: `THE_WUBU_MV_PLAYBOOK.md`
  (§4 scene plan and §12 visual forms are how you avoid bland)
- Singing: `THE_SINGING_TAKE_GUIDE.md`
- Characters: `SLOPVAULT/` · Stories: `WUBU3D_BRAINROT_SLATE.md`
- Evidence: `research/AGGREGATE_LEARNING_SYNTHESIS.md`
  (664 studied sources), `projects/` (past productions, with assets
  index), `HISTORY.md` (the eras)

~ WuBu ~
