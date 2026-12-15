# Canon audit — before firing any singing take

Run after pulling/updating the WUBUMV repo and before building any
volley. A queued job file built before the audit is not trusted until
it passes; rebuild it canonically instead of firing it as-is.

## Repo pull procedure

1. `git fetch origin` in the WUBUMV checkout. Record ahead/behind counts
   before merging; never assume local is current.
2. Snapshot pre-merge HEAD on a backup branch so the merge is reversible.
3. Preview conflicts with `git merge-tree --write-tree --name-only HEAD origin/main`.
4. Resolve add/add conflicts on workstation-owned docs and selfimprove
   tools with `--ours` (live project layout, API pusher, Reflexion tools);
   take incoming playbook, singing guide, home-cannon docs, skills, and
   project archive wholesale.
5. Verify after commit: file count, playbook/singing-guide presence, and
   that local-only tools survived. Do not overwrite installed Hermes
   skill files with repo copies on sight — installed skills may carry
   workstation-only references the repo does not; diff first, keep both
   layers, repo is the text record.
6. `git push` hangs on this box; push merged work with the API pusher and
   verify raw 200 + sha.

## Resolved conflicts (later record governs)

- Subtitles: burned-in karaoke is the house standard; a soft subtitle
  track alone never ships.
- Masters: exactly one 16:9 master per MV; no vertical reframe ships.
- Warp renderer: capped-QP frame-map renderer only, warp factor capped
  to [0.50, 2.00] with a blocking pre-encode warp-slope histogram.
  Endpoint-exact PCHIP rendering is retired even where older stage text
  still describes it — the one-renderer ruling governs.
- Covers over sung lines: generation refusal or a structural warp-cap
  miss is the only licence for a wordless cover/cutaway over a sung
  line, disclosed in the delivery note. Otherwise a sung line gets a
  sung picture.

## Per-job canon check (every built prompt)

- **FA span authority:** split clauses by forced-alignment line spans,
  never by carrying a neighbouring line's tail into a take. A job whose
  lyric text extends past its FA line is rebuilt, not fired.
- Quote the exact line at least twice (timed performance window plus
  dialogue tag), state the timed window, include articulation clause.
- Banned in singing prompts: whisper, mumble, hushed, softly, under
  breath, freeze-family and horror trigger words.
- Closed mouths only in closed-set forms: "mouth remains closed",
  "mouths stay closed", "closed-mouth", "remains silent",
  "stays vocally silent". "With mouth closed" does not bind.
- State aspect (16:9) and exact duration in text on every job; unstated
  aspect silently follows the conditioning image.
- Word budget ~2.5 words/sec; clause-split to <=12 words per 5s slot.
  One line, one speaker per take.
- Business/entrances/camera moves before first word or after last —
  never stacked on the vocal window. Read performance sentences alone
  before firing (whale test); if the read is not a person singing, do
  not fire.
- Bank-first: search the take bank for the phrase before firing fresh;
  a banked exact fragment beats a new fire.

## Shot variety / blandness audit (plan stage, before assembly, AND on the master)

A cut can pass every mouth/ASR gate and still be unwatchable if one
framing holds the whole song. Measure it, do not eyeball the plan:

- **Plan-stage gate (before any generation spend):** count the planned
  cut first — face-on-singer share, locations, subjects/events per
  section. A plan that keeps the singer as the carrier in every section
  and only rotates CU/MCU/wide scale is still one shot: scale variety
  without subject/world/event variety does not cure blandness, and
  post-production crops/reframes of a one-framing bank do not create
  locations. Default to visual-first: worlds, objects, and events carry
  most lines (flagged not-mouth-sung where no mouth is claimed); the
  singer appears in short payoff bursts (target face well under ~40%
  of runtime, ideally <25%). Only claim a slot mouth-sung where a
  gated take truly sings it. If the plan fails the count, replan the
  subjects before firing — do not generate a volley and discover
  monotony in assembly.

- Tile-sample the assembled cut (e.g. one frame per 4s) and cold-read:
  count distinct locations, camera angles, framing scales, lighting
  states, and characters. Compose budget: no single framing >~40% of
  sampled frames; >=4 locations; >=3 framing scales (CU/MCU/wide);
  day and night both present when the song spans sections.
- Two failure shapes: (a) one locked MCU repeated for minutes with
  WIP cards in the gaps; (b) empty static wides repeated (highway/
  house/chair loops with no performance). Neither counts as variety.
- Root-cause check in the prompt builder: if the day/night blocks
  differ only in lighting words and both read "waist-up + slow push-in
  over the full 5 seconds", every volley inherits one shot. Require
  real block rotation — CU locked-off, wide push-in (push-in only on
  the wide), street lateral track, alternate locations (clam, lawn,
  street) — and alternate framings across consecutive groups.
- Long groups: a single take warped over >~8s, or group ratio >1.8,
  gets split at phrase boundaries with 0.6-1.2s banked visual inserts
  so no single framing holds >~6s. Sung words stay on mouth-verified
  takes; inserts carry structural/wordless spans only, disclosed.
- Open/FA-empty slots are filled first from banked VISUAL takes
  (wagon POV/OTS, highway walk, Clam exterior, lawn chair, street
  profile), gated before assembly use (mouth must be closed/invisible
  or the take is not a visual cover) and flagged "not a mouth-sung
  slot". Full-screen type is never the sole cover for a line that
  lacks a take.
- Litany/rap-fast sections (~1-1.5s/line): montage cuts per line pair
  alternating banked singing fragments with visual cutaways.
- WIP cards are a defect class, not a stage — zero in a delivery
  candidate; every card line gets a banked fragment, a gated visual,
  or a disclosed wordless cover before render.

## Plate construction (stills first)

- Solve likeness as stills before any video fires. Lock ONE hero face
  plate per wardrobe for the whole film; rotating faces mid-shoot is
  the top identity-drift cause. Carry a face close-up + full-body pair
  per wardrobe.
- Singing plates: closed-mouth neutral, front or three-quarter, even
  light, sharp, face >=20% of frame height (aim far larger). Open-smile
  source photos freeze open or loop/pucker in i2v — keep them as
  identity anchors only and generate closed-lip, in-location scene
  plates (first frames) from them; never fire video from a studio-void
  portrait (it bakes studio light into every scene).
- Vision-QC every plate crop before use: single subject, mouth state
  read (open vs closed), no text/watermarks, face scale measured.
  Pucker/closed frames in a source still cannot be wished neutral.
- **Plate-generation routes, measured:** slop.cc Characters (`/characters/new`)
  is login-gated (Google/X/email link) and generation there runs on paid
  Cannon Credits — public sheets/catalogs are readable without sign-in,
  but minting a new character needs the account holder signed in; do not
  promise that route until a token/session exists. The working free
  uncensored image lane is nokeep.ai: no account/email, 10 free/day,
  one submit returns a ×4 batch. Probe the live page controls before
  firing (prompt box placeholder, submit label showing free allowance
  remaining), generate closed-lip in-location plates from the identity
  anchors there, harvest the returned `data:image` results to disk, and
  vision-QC every take (mouth state decides NEUTRAL vs identity-only).
  Aspect text in the prompt is ignored by that lane (square/vertical
  returns) — always center-crop to 16:9 in post and re-measure face
  height after the crop.

## Research and firing hygiene (every step)

- Research online at EVERY step and EVERY issue before assuming —
  canon docs first, then live web — and sequester findings to a
  project research log as they land, so the next session inherits
  measured answers instead of re-deriving them. Verify a route by
  probing the live service (capabilities endpoints, page controls,
  login gates, free-allowance labels) instead of trusting search-result
  claims: a route described as free/one-click may be login-gated or
  credit-priced, and the probe takes seconds.
- Sweep zombie processes (`mvfire`/`ffmpeg`) at the start of every
  work pass and before any refire — and never treat session length as
  a reason to stop or summarize early; keep working through the pass.
- When the user orders quarantine/canning of a bad cut and then
  deletion, execute it in that pass: move every delivered/draft/
  preview artifact out of the project root first, verify none remain
  at the root, then delete the quarantine dirs and confirm with a
  re-listing. Report counts and bytes, not intentions.
- Sweep zombie `mvfire`/`ffmpeg` processes at the start of every work
  pass and before any refire; an orphaned renderer can still be
  rendering a timed-out job. The sweep is part of the pass, not the
  end of it — never treat session length as a reason to stop.
- Build a per-project firing wrapper (own creds file, ledger, takes
  dir) rather than reusing another project's hardcoded paths; verify
  every path in it exists, pilot-fire, and confirm landed files on
  disk + ledger rows — a wrapper that exits 0 having fired nothing is
  a silent failure, not a result.

## Firing discipline

- `captcha_failed` at submit = expired bearer until proven otherwise:
  decode the JWT `exp` in the project creds file, compare to now,
  refresh via the poster `creds` command against the Edge CDP tab,
  then refire through the per-job refresh wrapper. Do not reword the
  prompt for a transport failure.
- Content-policy refusal: one named-axis reword max, then stop.
  Run a control scene (same plate/block/vehicle, refused lyric
  element removed) to prove payload vs transport; if the control
  lands, the lyric itself is the wall — cover it wordlessly per the
  resolved-conflict rule, disclose, and do not spiral rewords.
  A refusal is never retried blind in the same volley.
- Before refiring a timed-out volley, sweep `tasklist` for orphaned
  `mvfire`/`ffmpeg`: the server job may still be rendering and a
  second fire of the same name wastes a slot and risks duplicates.
  The wrapper SKIP-landed guard only sees local files.

## Gate readings

- Distinctive-word rider: overlap >=0.5 is not enough when the slot's
  distinctive word is garbled/mispronounced — reject, not the
  single-garbled-word exception. That exception only covers a
  non-distinctive proper noun/final word with every other word exact
  and mouth articulating.
- Pucker on a non-oo vowel, or any CLOSED frame mid-line, caps the take
  at fragment (FFME spans) — never continuous. Pucker on oo/oh is legal.
- Freeze events: static held cel with only mouth cycling is usable only
  inside moving spans; size slots to moving coverage, not file duration.
- Sample 2s/5s/8s (5s takes: every sheet frame); when reads disagree,
  widen the sample instead of picking a winner.
