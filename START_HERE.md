# START HERE — make a music video in WUBUMV

**New agent? Canonical entry order** (same in README and
SAUCE/README — one order, not three):
1. Read this file.
2. Read [SAUCE/README.md](SAUCE/README.md) and follow path 1,
   "Making a music video" (task order inside this step).
3. Read [ONBOARDING.md](ONBOARDING.md), taste sections first.
4. [THE_WUBU_MV_PLAYBOOK.md](THE_WUBU_MV_PLAYBOOK.md), then
   [THE_SINGING_TAKE_GUIDE.md](THE_SINGING_TAKE_GUIDE.md), then
   `research/prompt-craft/PROMPT_CRAFT.md`.
5. Come back here and work the steps below.
Repo map: [README.md](README.md).
Repairing an existing MV / slopswap bootleg (free H3): SAUCE/README path "Slopswap bootleg" → [SAUCE/SLOPSWAP_BOOTLEG.md](SAUCE/SLOPSWAP_BOOTLEG.md) first.

**Minimum reading** (small job, paper lane, or first pass — the floor,
not the ceiling): this file + SAUCE/README path for your task +
SAUCE/01 + SAUCE/15 + ONBOARDING taste sections. Singing work adds
SAUCE/24 + SAUCE/25 + SAUCE/36 + SAUCE/37 + SAUCE/38 + SAUCE/39 before any
sync claim: forced-align EVERY singing scene
(tools/c11/fix_whole_mv.py, strict by default), all-scene verdict
table, no partial-scene shipping, and the HARD RULE: not synced
proper (phoneme timing + conclusive mouth, measured) = REJECTED,
never substituted. Anything past planning
reads the full canonical order above.

**Paper lane — no song, or no generation ordered:** paper-make it.
Deliver the spirit brief, production bible, identity locks, lyric
table, and scene plan (templates/), with spans marked PROVISIONAL
when there is no audio to measure — never invent a BPM, duration, or
word timing and present it as measured. No plates, no takes, no
sync numbers, no delivery claim. State plainly what is missing
(song file / lyrics / cast sheets / generation order) and what
changes when it arrives. The bland check still runs on the plan.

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
> song; the lyrics are the script — show what the line says when it
> plays; a real person's likeness comes from reference images only,
> never a text description or a name in a prompt; the lead's face is
> on screen no more than half the runtime (face size in frame is a
> separate rule: large in singing close-ups, under 40% in action);
> every scene has a named event; frame 0 is the strongest image.
> Singing sync is per syllable (SAUCE/25); gaps are time-morphed,
> never jump-cut or faded. Check held pieces and TikTok bans
> (SAUCE/07) before posting anything. Decide production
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
   and mouth timing. Then generate the rest. This is your own quality
   check, not a stop for approval — when the whole video was ordered,
   make the whole video in one run.
9. **Sync, per syllable.** Quote the sung words when the model can't hear
   the song. Place takes by the visible lips; check b/m/p mouth
   closures. Then run `tools/c11/syllable_sync.py` (SAUCE/25): word
   timings on both sides, one anchor per syllable, speed band
   25–300% per syllable or the take is refused. Gaps and breaths are
   time-morphed only — never jump-cut, faded, ghosted, or frozen
   (SAUCE/25 §4b, SAUCE/26). A global lag/drift or envelope number
   alone is not lip-sync and must never be reported as one. Before
   delivery run the singing gate (SAUCE/24): only real singing slots
   — scene 1 included when marked SINGING/lips/SINGER; intro/cover
   slots never gate — contact sheet viewed. Song-words search order:
   project-root `SONG_WORDS.json` first, then
   `work/analysis/SONG_WORDS.json`; neither exists = make canonical
   words by forced alignment before syncing (segment ASR only
   screens). Cut on downbeats. Keep the lead's face under half the
   runtime (the star drives every scene; the face need not be in
   every scene — SAUCE/06). (SAUCE/20, 24, 25, 26, 27, 28, 29, 30;
   prompt-craft §5.)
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
- Singing: `THE_SINGING_TAKE_GUIDE.md`, then `SAUCE/24` (singing gate),
  `SAUCE/25` (per-syllable sync + time-morph), `SAUCE/26`/`27`/`28`/`29`/`30`
  (run logs; newest method wins), `SAUCE/31` (smooth interpolation +
  full-MV assembly - deliver the whole MV, not tiny clips; rendering
  motion-interpolates between adjacent real frames so slow speeds do
  not stutter, smoothness only, never jump-cut repair), `SAUCE/32`
  (SLERM slow frames), `SAUCE/33` (jump cuts + blandness: lint every
  plan with `tools/c11/lint_prompt.py --strict` before generating)
- Characters: `SLOPVAULT/` · Stories: `WUBU3D_BRAINROT_SLATE.md`
- Evidence: `research/AGGREGATE_LEARNING_SYNTHESIS.md`
  (664 studied sources), `projects/` (past productions, with assets
  index), `HISTORY.md` (the eras)

~ WuBu ~
