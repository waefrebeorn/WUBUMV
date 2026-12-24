# START HERE — point your agent at the bootleg

**First read [SAUCE/README.md](SAUCE/README.md) and pick the music-video path, then come back here for the paste and job steps. Root map: [README.md](README.md).**

WUBUMV is a home Slop Cannon: everything an agent needs to
turn a finished song into a finished music video with taste,
running on free/local tools. No credits, no queue, no
account. Clone the repo, point your agent at it, give it a
song.

## The paste

Give your agent this, with your song attached:

> You are making a music video in the WUBUMV bootleg. Read
> `START_HERE.md`, then `ONBOARDING.md` and follow its read
> order — taste sections first. The song is attached; its
> lyrics are [paste / attached / transcribe and verify
> against the audio]. Cast: [who sings, or "invent from
> SLOPVAULT"]. Concept: [one sentence, or "propose three,
> pick the strongest, tell me why"]. Rules that never bend:
> bland is the failure mode (run the bland check on the
> scene plan before generating anything); the song is never
> cut or re-timed; face on screen no more than half the
> runtime; every scene a named event; frame 0 is the peak
> image. Decide production choices yourself and report them;
> ask me only about identity, irreversible moves, and
> rights/money. Deliver one 16:9 master and a paper trail.

## The job, step by step

1. **Intake.** Probe the song (duration, BPM, structure).
   True lyric sheet; forced alignment for word timings —
   ASR screens, never clocks. (Playbook §3.)
2. **Spirit brief.** Fill `templates/spirit-brief.md`:
   spirit paragraph, anti-list, hook demand, zeitgeist note.
   This is the taste given to the harness in advance.
   (Prompt-craft §8.)
3. **Production bible.** Fill `templates/production-bible.md`:
   visual language, identity locks, who sings what,
   continuity anchors, forbidden drift, beginning, climax,
   final image.
4. **Identity lock.** Per character, fill
   `templates/identity-canon.md`: canon paragraph in two
   lengths, constants vs variables, casting/distance set,
   plate checklist. Casting from the Slopcannon world?
   `SLOPVAULT/` says who is popular and what the credit and
   likeness rules are.
5. **Scene plan.** Fill `templates/scene-plan.md` against
   the beat grid: numbered scenes between phrases (5–15 s,
   never cut through a word), each with a story job, a named
   event, Opening/Middle/Ending, SINGING or CUTAWAY with a
   chosen visual form, references assigned (right three, not
   the whole bank), exact onset cueing for sung lines.
6. **Bland check.** The eight questions in `ONBOARDING.md`.
   A plan that fails does not generate. Fix the plan.
7. **Plates before takes.** Location plates + storyboard
   keyframes; check every plate (accent, prop, anatomy, no
   text) before it feeds a video. Fix the source, not the
   frame. (Prompt-craft §1–§3.)
8. **Hook scene first.** Generate scene 1 alone; review
   identity, motion, mouth timing. Then volley the rest.
9. **Sync and warp.** Quote sung words when the model can't
   hear; place takes by visible lips; check b/m/p closures;
   DTW-warp drift onto the song window; cuts on downbeats;
   face budget enforced in the edit. (Prompt-craft §5,
   playbook §9.)
10. **Type in code.** Lyrics, counters, titles rendered
    deterministically from the alignment — never generated.
11. **Master + paper trail.** One 16:9 master, flaws
    disclosed in the delivery note, project folder with
    dossier, plan, prompts, take history, cutlist. Commit
    the text record; media to your archive.

## Where the depth lives

- Taste and prompting workflows:
  `research/prompt-craft/PROMPT_CRAFT.md` (§8 taste first)
- What the real Cannon teaches, shelf by shelf:
  `research/prompt-craft/DIRECTORS_WIKI_MAP.md`
- The complete method: `THE_WUBU_MV_PLAYBOOK.md`
  (§4 scene plan + §12 visual forms are the anti-bland engine)
- Singing craft: `THE_SINGING_TAKE_GUIDE.md`
- Characters: `SLOPVAULT/` · Stories: `WUBU3D_BRAINROT_SLATE.md`
- Evidence: `research/AGGREGATE_LEARNING_SYNTHESIS.md`
  (664 studied sources), `projects/` (34 past productions
  with assets index), `HISTORY.md` (the eras)

~ WuBu ~
