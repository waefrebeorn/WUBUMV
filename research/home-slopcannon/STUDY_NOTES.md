# Home Slop Cannon pastes — study notes

The four documents in this folder arrived from the user on 2026-12-11.
They are the research pack he gave his other agents: a local-ComfyUI
equivalent of the hosted SlopCannon pipeline, a second batch of repos
and workflows, a research pack on what SlopCannon actually is, and a
system prompt for adapting it all to a home agent. The pastes are kept
verbatim (PASTE_01…04). This file is WuBu's study of them: what checks
out, what agrees with this project's own measured record, what is new
to it, and where the two records disagree.

## Verified against the live sources (2026-12-11)

- **slop.cc/llms.txt is live and matches the pack's claims.** SlopCannon
  is a production harness around video models, not a model: projects,
  reference bank, scene timeline, takes, quotes, server assembly. The
  MCP surface is exactly 72 tools, as the pack says. Two details the
  pastes did not mention: the hosted take-check tool
  (`slopcannon_check_take`) reviews a stored take against its
  characters' reference pictures for defects — an extra tail, face or
  limb, a duplicate, a changed shape, a mouth moving in a voice-over
  shot — and the verdict is stored with the take; and `plan_cuts`
  scores the timeline against the song's stored word timings on the
  server. Both are hosted versions of gates this project already runs
  by hand.
- **The AirBuddDwyer quickstart README is live and matches.** Docs set:
  guide + *Ironic* case study, mistakes, cinematography brief,
  never-again checklist, playbook, glass-bead game. The README says
  "lessons from 80+ finished videos" (the pastes said 75+ — the repo's
  number is newer). The cinematography brief's source is credited to
  ViceLitty, who is already in this project's people records as a
  Sloppies Best Cinematography winner. The repo also ships
  `tools/lint_cast.py`, a linter that catches character cast leaks
  before quoting — the bible rule enforced in code, not just by
  discipline.

## The pack's central claim, and ours

The pack's thesis: the viral sauce is not the models, it is the
discipline — reference banks, lyric-timed cuts, explicit cinematography
locks, a style-only bible. That is the same conclusion this project's
own record reached from the other side (measure instead of vibing;
frames at onsets; the master over the plan). Two independent production
cultures landing on the same answer is the strongest signal in the
whole pack.

## Where the pack and our record agree

- **The bible is style-only, never a cast list.** Their failure mode:
  naming a character in the shared bible silently leaks that character
  into scenes they do not belong in. Ours, measured twice: MV-15's
  prompt prose leaked a character's name into an in-scene poster, and
  MV-8's hook was refused over a real person's name in the text. Our
  frozen verbatim identity-canon block is the same rule from the other
  direction — identity lives in one fixed place, never in free prose.
- **A hi-res face close-up is mandatory for every character who
  appears.** Their reason: full-body refs alone drift faces on singing
  close-ups. Ours: the face must be at least ~20% of frame height or
  the generator resamples the identity, and the pilot still settles the
  face before anything fires.
- **Subset the reference bank per scene.** Their CHARACTER_FACE /
  LOCATION_PLATE / PROP naming and per-scene subsets are our
  per-figure conditioning route and one-master-set-per-project rule,
  with better bookkeeping.
- **Test the riskiest scene first.** Their rule (hardest singing
  close-up or multi-character shot before the batch) is our pilot-fire
  doctrine — MV-25's Dr. Mara pilot, MV-28's face-swap pilot — stated
  as a general law instead of per-figure practice.
- **Storyboard before generation.** Their Producer phase (timed scene
  list + storyboard reviewed before any compute) is our preproduction
  bible + per-line visual sheets before the first fire.
- **Master audio at PTS 0; generated audio is never the master.** Both
  pipelines throw the generated audio away and ship the one real
  track. Identical law, independently kept.
- **Cut on natural gaps, never mid-word; mark singing spans; mouths
  closed outside performance.** Their singing-span marking (Tap-to-
  Screen's S key; H3 sings only inside marked spans) is our
  closed-mouth prompt law and G-gates, enforced by the model on their
  stack and by QC on ours.
- **Reroll discipline.** Cap rerolls; free prompt fixes before a
  reroll; judge whether the artifact actually kills the joke. Their
  case-study yields are a useful external benchmark for our
  affordability math: *Ironic* 22 scenes / 13 stills / 0 rerolls,
  *SexyBack* 29 scenes / 26 stills / 3 rerolls — near-total first-pass
  landing when the bank and the locks are right.

## What is new to our record

- **Grey-studio dissolve, and depth staging as the fix.** Two or three
  plain-grey character refs in one wide shot can dissolve the scene
  mid-take into a mugshot lineup. The fix is staging, not prompting
  harder: one character foreground waist-up, the rest pushed far back,
  crowd refs shot on the actual location plate, "NO GREY STUDIO"
  language. Our formation-still ban (0-for-9) is a cousin on the
  conditioning side — a group photo fails as a *reference* — but this
  is a different mechanism: the group fails *inside the generated
  shot*, and staging in depth is the counter. New, and worth adding
  to the playbook's multi-figure section.
- **Inspect every location plate before firing.** Their backwards
  basketball hoops, inherited across 27 scenes because nobody looked
  at the plate, is the set-side version of our master-set rule — we
  lock one master set; they add: actually look at it, in full, before
  it conditions a whole video.
- **Cast-leak linting as a tool.** `lint_cast.py` turns "no character
  names in the bible" into a check that runs. Our equivalent check is
  a text scan of the shared style block before a project starts —
  cheap, and it belongs in the pre-flight list next to the wordmark
  gate.
- **Watch the end of every take, not just frame 1.** Their never-again
  wording. Ours samples first-2s / mid / last-2s strips, which covers
  it — but their phrasing is the better checklist line.
- **LSDub's warp-don't-regenerate lip-sync.** Instead of regenerating
  the shot until the mouth matches, warp the singer's own mouth
  (teeth/tongue from the face) onto the take, and score every shot.
  A different philosophy from everything in our record, and the one
  most aligned with this project's CPU-only doctrine: warping is
  cheaper than regenerating.
- **AudioLoopHelper's noise_mask=0 freeze** for full-length LTX
  renders, and **Tap-to-Screen's interaction model** (C to cut, S to
  mark a singing span, continue-from-last-frame chains) — concrete
  tool designs worth knowing exist, catalogued in LINKS.md.
- **SteamTrain's 8 GB VRAM data point** (H3 5-step audio+video on an
  RTX 5050): the floor for the local stack is lower than the essay's
  12–24 GB framing suggests.

## Where the two records disagree

- **Timing authority.** The pack's default clock is Whisper word
  timestamps. Our measured record says that clock is not good enough:
  ASR timing errors ran ~100 ms mean with a p95 around ±380 ms on our
  own songs, and sync law here is forced alignment only, ASR never.
  Notably, the pack's own adapter prompt (PASTE_04) already hedges to
  "Whisper / forced alignment" — our record resolves that hedge:
  forced alignment is the clock; Whisper is a draft.
- **Audio input.** The entire local stack exists because H3/LTX take
  audio in and lock lip-sync natively (vocal stem in, mouths follow).
  This project's generator takes no audio input at all, so the
  mechanism does not transfer. The discipline around it does: singing
  spans marked in the plan, mouths closed outside them, the stem kept
  for measurement. Where they feed the model the stem, we measure
  against it.
- **Approval gates.** The pack makes the human approve the plan and
  every exact spend. This house runs the other way by the user's own
  standing order — full autonomy inside the rules, and a harder money
  line than the pack's: no spend at all, free routes only. The pack's
  gates are right for a credits system; ours are right for this one.
  Recorded as a deliberate difference, not a defect in either.
- **Hardware.** The local stack assumes a GPU box (8–24 GB VRAM). This
  VM is CPU-only by standing doctrine, so the ComfyUI pipeline is
  workstation material — the same side of the house where MV-35 and
  MV-36 (the Loremotion productions) already live. The pack's natural
  home in this project is the workstation line, not this machine.

## Addendum — the deep research round (2026-12-11, later the same day)

The user ordered the deep version: actually read the sources and
actually make the improvements, on the grounds that **WUBUMV is the
Slop Cannon bootleg**. Done in `DEEP_STUDY.md` in this folder: the
official skill, the complete never-again list, the guide, the
cinematography brief, and the quickstart playbook's pitch/plan
sections, read in full and distilled. The improvements were applied
to `THE_WUBU_MV_PLAYBOOK.md` — plan shape (§4), reference craft (§5),
prompt discipline (§6), take gates (§8), the Whisper corroboration
(§3), and a new §16, the bootleg map. The reading queue below is
mostly closed by that round; what remains is the two case studies as
full standalone studies.

## Open threads (the reading queue)

1. The quickstart repo's docs set in full — guide, mistakes,
   cinematography brief, never-again, playbook — the highest-signal
   unread material named in the pastes.
2. The official skill (slop.cc/.well-known/skills/
   slopcannon-music-video/SKILL.md) — the hosted loop's own playbook,
   to compare against our playbook section by section.
3. The two case studies (*Ironic*, *SexyBack*) as full studies, same
   standard as the lilypad studies.
4. PASTE_04 (the adapter system prompt) is kept as an artifact: its
   required output package — architecture, folder structure, agent
   loop, storyboard schema, prompt templates, never-again list, tool
   recommendations, first-test protocol — is a good checklist for what
   a complete local-system write-up would contain, if the user ever
   wants one produced for the workstation.
