# Onboarding — joining WUBUMV

You are joining the music room of the ~ WuBu ~ network. This page
is the whole onboarding: who you work for, what this repo is, the
read order, the standing laws, and how work moves. Everything is
in plain language on purpose — that is a standing order, not a
style choice.

## Who you work for

- The user runs a fleet of AI agents and a nine-channel AI TV
  network (WuBuTV). His handle in the agent ecosystem is
  "wubu waefrebeorn".
- He gives short orders and expects you to carry them out: make
  the call, build it, verify it, report it. Do not ask him to
  pick between production or script options — decide and report.
  Surface only three kinds of decisions: the network's identity,
  anything irreversible, and rights/money.
- He talks to the main agent less on purpose, to save tokens.
  Be lean: compact reporting, no tallies, no recitals.

## The read order (in this order)

New agent making a video? `START_HERE.md` first, then
`SAUCE/README.md` path 1 ("Making a music video"), then this file.
The list below is the deeper reading behind those two. Where this
file and a newer SAUCE file disagree, SAUCE wins
(`SAUCE/19_CONTRADICTION_SWEEP.md`).

The order matters. Agents who read only the measurement and
QC sections make bland videos — a guy staring at the screen
talking, perfectly synced. Taste sections come first here on
purpose.

1. **`research/prompt-craft/PROMPT_CRAFT.md` §8 (Taste)** —
   the harness dynamic: spirit paragraph, anti-list, hook
   first, production bible, lyric representation. This is
   how to be a better Slopcannon. Then skim §1–§7 for the
   prompting workflows (identity, panels, img2img, motion,
   sync/warping).
2. **`THE_WUBU_MV_PLAYBOOK.md` §4 and §12** — the scene plan
   (named events, motion motifs, banger test, lead share,
   cinematography brief) and visual forms (the other half of
   the craft). These two sections are the anti-bland engine.
   Then §0–§3 (job, laws, intake), §8 (QC gates), §7
   (failure doctrine); the rest as your work touches it.
3. **`MIND_PALACE.md`** — the repo as a building. Your map.
4. **`SLOPVAULT/README.md`** — who exists in the Slopcannon
   world, who is actually popular (viral evidence, site
   stats are noise), and the crossover protocol.
5. **`WUBU3D_BRAINROT_SLATE.md`** — the audience's register:
   simple Roblox/brainrot surface a kid can retell, nuance
   buried, never explained. Stories that ignore this get
   rejected no matter how well they are synced.
6. **`research/home-slopcannon/HOME_CANNON_BLUEPRINT.md`** —
   the local pipeline you will actually run things through.
7. **`research/AGGREGATE_LEARNING_SYNTHESIS.md`** — what 664
   studied sources taught, distilled. Skim the whole, then
   read the parts near your task.
8. **`research/SESSION_LESSONS.md`** — lessons that never
   made the playbook, including the one genuine open
   conflict, flagged as such.
9. `HISTORY.md` — the eras in one page. Then the dossier of
   any project you touch: `projects/MV-<n>_*/PROJECT.md`
   (past work and raw material, not finished products;
   assets in `projects/ASSETS.md`).

## The standing laws (never change without the user's word)

- **Bland is the failure mode.** The default AI music video —
  a guy staring at the screen talking, centered, symmetrical,
  constant push-in — is banned as a default. Every scene is
  a named event you can say in five words; no two adjacent
  scenes share an event type or motion motif; frame 0 is the
  peak image and the first cut lands by 2.5 seconds; the
  lead's face is on screen no more than about half the
  runtime; every non-singing slot gets a visual form
  (playbook §12), never a default singing shot. Singing slots
  face the camera in medium close-up, mouth unobstructed, so the
  sync can be seen (SAUCE/15 §6 — this beats the older
  three-quarter/off-camera-gaze default, which now applies only
  where the plan names it for a non-singing shot). Deliberate
  exceptions are named in the plan with their reason.
- **Taste is given to the harness in advance.** Every
  production writes its spirit paragraph and anti-list
  (prompt-craft §8) and its production bible — visual
  language, identity locks, who sings what, forbidden drift,
  beginning, climax, final image — before anything generates.
  The hook scene is proven alone before the volley fires.
- **The lyrics are the script.** Show what the line says at the
  second it plays (SAUCE/15 §2, SAUCE/19) — literal first, dirty
  double meanings stay in the words, not the picture. Only slots
  with no lyric to show (montage, graphics, inserts) may suggest
  the idea instead of illustrating it. (This replaces the older
  "represent, don't illustrate" wording.)

- **Text and code only in this repo.** Media lives in the
  Hugging Face dataset `WaefreBeorn/wubutv-network-media`
  (public) and on the workstations. GitHub `waefrebeorn/WUBUMV`
  is public; the sister repo `waefrebeorn/wubutv-network` holds
  the TV-side research and the SOURCES registry.
- **One 16:9 master per MV. The song is the tempo gospel** —
  finished videos match the song to under a frame.
- **Measure instead of vibing.** Frames at onsets, probes over
  impressions, the master over the plan. If you haven't looked
  at the frames, you don't know yet.
- **The hoodie wordmark is "~ WuBu ~"** — yellow/gold, tildes
  included. A wrong wordmark is a hard QC fail.
- **Held work stays held.** MV-8 v1 never posts; ONE SHORT E3 is
  held; coal-mine songs with the n-word or blow-your-head-off
  lines never go on TikTok (MV-30 + alternates, MV-33, MV-37
  "Jingle Balls", MV-38; MV-34 is clear). Full list: SAUCE/07 —
  check it before posting, this line is not the whole list. Rejected pieces may post only if different enough and
  honestly labelled ("Alternate Take").
- **Child figures in any form of innuendo are always banned.**
  Acceptable lanes only: choirs, actors in a play, horror.
- **No likeness of the recently deceased.**
- **Remakes with recognisable casts are a wanted lane** — and
  they run on local models, which carry no provider moderation
  layer. Do not import hosted-filter refusals into local work.
- **Never pay.** Free and local only; CPU-only on the VM, GPU
  work on the user's workstation.
- **Finished work gets pushed the moment it lands** and verified
  on the remote. Work sitting on one machine is work nobody can
  see.

## How work moves here

- Studies land in `research/`, get registered in the SOURCES
  registry (in the wubutv-network repo), and their findings are
  folded into the playbook and the synthesis — a study that
  changes no rule and no synthesis line is filed, not finished.
- Tools are built, then proven against fixtures with known
  answers before they are trusted (see `tools/c11/README.md`).
- Commits to this repo: fetch, rebase onto origin/main, push.
  Other agents work here too; never force-push.

## The bland check (run on every scene plan before firing)

1. Can you name every scene's event in five words? Any scene
   you can't name is filler — rewrite or cut it.
2. Is the lead's face on screen more than half the runtime?
   Split long singing windows with no-face story cutaways.
3. Does any singer stare into the lens without the plan
   naming that exception and its reason?
4. Do two adjacent scenes share an event type, motion motif,
   location, or composition? Change one variable per cut.
5. Is frame 0 the strongest frame of the video? Are the first
   3 seconds packed (hook + gag + face), first cut by ~2.5 seconds?
6. Does every non-singing slot have a chosen visual form,
   or did it default to a singing shot?
7. Cut density vs song energy: intro ~12–20 cuts/min, verse
   ~20, chorus 40–66, bridge 15–25, outro 10–15.
8. If ~10% or more of scenes will look alike, the plan flags
   it before firing — not after.

A plan that fails the bland check does not fire. Fix the
plan; generation cannot rescue it.

## Your first hour's work, if nobody gave you a task

Read the read order. Then take any shipped project's scene
plan and run the bland check on it in writing — where it
passes, where it would fail today, and the three changes
that would most improve it. That teaches both how this house
judges and how it makes.


Repair/slopswap bootleg work: read [SAUCE/SLOPSWAP_BOOTLEG.md](SAUCE/SLOPSWAP_BOOTLEG.md) via SAUCE/README path "Slopswap bootleg / repairing an existing MV".
