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

## The read order (about an hour, in this order)

1. **`MIND_PALACE.md`** — the repo as a building. This is your
   map; everything below hangs off it.
2. **`THE_WUBU_MV_PLAYBOOK.md`** — the method. Read §1–§3
   (intake and measurement), §5.16–5.17 (the local route and
   character sheets), §7 (failure doctrine) and §8 (the QC
   gates) first; the rest as your work touches it.
3. **`research/home-slopcannon/HOME_CANNON_BLUEPRINT.md`** — the
   local pipeline you will actually run things through.
4. **`research/AGGREGATE_LEARNING_SYNTHESIS.md`** — what 664
   studied sources taught, distilled. Skim the whole, then read
   the parts near your task.
5. **`research/SESSION_LESSONS.md`** — the lessons that never
   made the playbook, including the one genuine open conflict,
   flagged as such.
6. The dossier of any project you touch: `projects/MV-<n>_*/PROJECT.md`.

## The standing laws (never change without the user's word)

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
  lines never go on TikTok (MV-30 + alternates, MV-33; MV-34 is
  clear). Rejected pieces may post only if different enough and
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

## Your first hour's work, if nobody gave you a task

Read the read order, then pick one dossier in `projects/` whose
verdict you disagree with and write down why, citing frames or
measurements — that is the fastest way to learn how this house
judges.
