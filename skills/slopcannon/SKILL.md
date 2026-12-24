---
name: slopcannon
description: "Use when a Suno track arrives or the cannon fires."
---

# Slopcannon Engine v2 — song in, music video out

## When to Use

- Before firing after a repo pull: `references/canon-audit.md`.
- The user sends a song, or says "make the video", "fire the cannon", "make the next MV", or
  - names a track. Rules: `references/on-model-and-transport.md`, `references/moss-catalog.md`.
- A music-video cut exists and the user rejects it for cohesion, staging, lip-sync,
  identity or the wrong audio — reopen this skill and `references/hard-rules.md` first.
- Also use when only the picture is being rebuilt against an existing master (re-cut,
  re-caption, restage one scene).

**Method source:** `~/wubu/repos/WUBUMV/THE_WUBU_MV_PLAYBOOK.md` is the full method, and
`~/wubu/repos/WUBUMV/skills/` holds the manuals this engine belongs to (slopcannon,
`video-api-mastery`, `visual-mv-forms`). Work from those two places; a route that is not in
them is invented, and invented routes get built, shown and thrown away — which costs the
user's trust, not just time.

## Working discipline (every stage)

- **Every failure gets an online check before the second attempt.** A crashed tool, a held
  par, a silent skip, a surprising measurement — search for the mechanism first, then act on
  what the sources say. Re-running with a guessed tweak is how invented routes get built and
  thrown away. Write the cause and the fix into the project's `work/research_sequester.md` in
  the same turn so the next session inherits the answer instead of re-deriving it.
- **A silent failure is not a measurement.** A 0-byte json, a step that "succeeded" with no
  output, a gate reporting zero events — confirm the artifact exists and is non-empty before
  quoting any number derived from it. Coverage that reads impossibly low is usually a crashed
  indexer, not a sparse bank; check the tool before believing the number.
- **Before writing a script, run the churn audit** (`reflexion_tools.py timesink`, see
  `references/timesink-toolkit.md`). If the job already exists in the toolkit, add a flag
  there instead of a new file. A family with more than one variant is a defect to report,
  not a workspace to choose from.
- **Build the timeline from the word grid, and measure the pacing before the plan.** A
  baked timeline file whose windows tile edge-to-edge is not a cut unit; slots, frame
  boundaries, tempo and cut lock all come from measured word onsets
  (`references/timing-a-cut-to-the-song.md`). Quote the numbers you measured — frames,
  residuals, frozen seconds — never the ones a previous doc promised.

Delivery (`references/assemble-and-gate.md`); refusals = transport (`references/loremotion-transport.md`); timing (`references/timing-a-cut-to-the-song.md`).

**Sync = picture time-warp onto the song** (`references/time-warping-to-song.md`). Never ship a masked/repainted mouth (`references/audio-driven-lipsync.md`) — that is rejected, and every unsyncable span must fall back to an action cover rather than a moving mouth over silence.


## The one rule above all stages

The song is the timing authority. The story, the cuts, and the captions
follow the song, never the other way around. The user's track is muxed
untouched as the sole master audio; generated audio is dropped, never a
soundtrack and never a timing source. "Untouched" means content and
timing — the CODEC is a delivery law: an MP4 master's audio stream is
AAC (48 kHz stereo, ~192k) with faststart, exactly like every shipped
MV master. NEVER stream-copy an MP3 track into an MP4: ffmpeg decodes
it fine (so a PCM-identity gate passes), but phone players render the
file silent — this exact bug shipped on MV-2 (2026-11-02) and again on
MV-6 (2026-11-06). The master gate must ffprobe the audio codec, not
just decode the audio.

The VIDEO encode is also a house format: libx264 preset medium,
**CRF 18**, yuv420p, 1280×720, 24 fps (x264 core 164 SEI options must
read crf=18.0). Every shipped master — MV-2 v6, MV-3 corrected, MV-4,
MV-5 v4 — is CRF 18. MV-6 first shipped at CRF 15 (5.06 Mbps, 150 MB)
and the user's phone would not load or play it (2026-11-06); the
CRF-18 re-encode (111 MB) is the shipped master. The delivery gate
reads the x264 SEI from the delivered file, not the encode command.

## Companion skills (the mondo set, 2026-11-06)

This engine governs every MV build. Two companion skills carry the
measured knowledge it leans on — read them where they apply:
`skills/video-api-mastery/SKILL.md` (measured
behavior of the generator itself: image refs are strong conditioners,
never frame sources; character identity is the strongest carrier;
duration/aspect steer exactly by text; audio is always synthesized —
before any generation call using image refs, a specific duration or
aspect, or multiple images) and
`skills/visual-mv-forms/SKILL.md` (visual-first
forms beyond singing — kinetic typography, visualizers, montage,
graphic systems, stills in motion, code-rendered graphics, countdown
forms — for structural slots, rap/bridge sections, instrumentals, and
hooks; kinetic type/graphics are an ASSEMBLY layer in post, never
generated in-clip text). One-page map of the whole set:
`projects/MONDO_INDEX.md`. Where a companion skill
and this engine disagree, this engine governs.


## Cut rules (every track)

> Master-side numbers (CRF-18 proof by size differential, freezedetect zero, pacing law,
> unique takes, stream hygiene): `references/master-gates.md`.

Words on screen = the user's sheet (ASR is timing only); length = the `album/ogg` master, never an excerpt; one take per line, staged for it, and every take a different picture — vary the setting, not the angle; `scripts/validate_plan.py` before every build; encode once; one `MEDIA:` per message; quote measured numbers, never claim an unprobed file. Depth: `references/album-pipeline.md`.
- Non-negotiable before firing: stage every line, not the motif — `references/lyric-to-shot.md`;
  singing slots bind a mouth-CLOSED plate and no stillness words — §9 of
  `references/prompting-craft.md`; validate the timed plan before spending (5 s floor).

Learning library and aggregated research:
`wubutv-network/musicvideo/slopcannon-learning/` — read file 08 before claiming
any Slopcannon behavior for WuBu's tool.
Hard rules that decide whether the video is accepted at all (master audio, cohesion,
stage direction, vocal windows, delivery, repo layout): `references/hard-rules.md`.
Official slop.cc doctrine (staging brackets, vocal windows, phrase-safe boundaries):
`references/slopcannon-official.md`.
Holding one face across shots on a first-frame-only host: `references/identity-across-shots.md`.
Word-synced captions with the repo's own builder: `references/word-sync-text-layer.md`.
End-to-end recipe from delivered album files to a verified master, with the measured
numbers and the frame-grid/ffmpeg traps: `references/album-pipeline.md`.
Toolset (Slopbot's functions rebuilt on Muse tools, 2026-11-01):
`references/toolset.md` — read it before claiming a tool exists,
quoting a credit balance, or promising a recovery action Muse has
no equivalent for.

LOCAL HARNESS (this machine). The firing backend is **LoreMotion**
(loremotion.com), free tier only — the user's standing rule is
free-to-play, so never select a credit model, never quote credits, and
never offer a paid plan as the fix for a queue or a quality problem.
Read `references/loremotion.md` before firing (free H3 = 720p/5s or
480p/15s, auto-drop to 480p past ~20 queued, first+last-frame support,
React-textarea quirk, public mp4 URLs). Fire through the job API in
`references/loremotion-api.md` — `POST /api/jobs`, poll `GET /api/jobs/{id}`,
pull `video_url` — not by clicking the page: the UI's ad creatives imitate
download buttons and its queue panel's READY label is decorative. A working
client lives at `~/wubu/loremotion/lomo_api.py` (`fire`, `job`, `me`,
`config`, `upload`); rebuild from the reference if it is gone. And
`references/harness-adaptation.md` for the stage-by-stage tool map and
the measurement toolchain (G7 ASR via faster-whisper; `tools/c11_*`
needs gcc/make, so they do not build here). Open-source agent skills that plug
in — video teardown (`rea-video`), code-drawn films (`cinematic-skill`) — are
catalogued in `references/open-source-skills.md`, with the invocation recipe:
absorb a proven skill, never reimplement it.

NO MASKED-MOUTH REPAIR. An i2v take's mouth follows the model's own audio, so
prompt-and-cut alone cannot make it phoneme-true — but the crop-and-paste repaint
pass never worked and is refused in the hard stops above; do not rebuild it, rename
it, or list it as a fallback. Sync is picture time-warp onto the song's onsets
(`references/time-warping-to-song.md`); where no take can carry a line, cover it with
an action shot. `references/audio-driven-lipsync.md` now holds only the rejection and
the two genuine sync sources.
Singing-take anatomy, the pack-outranks-the-prompt rule, and the framing drift
that kills both identity and singing: `references/singing-takes.md`.

THE CHARACTER IS HIS CANON, AND THE CANON IS A PICTURE. Identity is gate one: a
take that does not read as the character fails before mouth, light or motion are
read. But the way to hold identity is **not** to keep re-describing him — every
prose recital is a fresh chance to drift, and this is what produced an afro on a
man with a crop, a bald head on the same man, and a white shirt that came back
yellow. Bind a neutral frame from an approved take as the cast reference (upload
via `POST /api/upload/image`, fire `mode:"i2v"` with `ref_image_url`), then write
vehicles that name him and direct ACTION only. Keep the canon line as the QC
checklist: **Cleveland Brown — Black man, plus-sized, short curly black crop,
thick black mustache, warm medium-brown skin, white button shirt with rolled
sleeves, green trousers.** `AB_DA.md`'s "bald, mustache, white tee" is wrong on
the hair; `character_specs.py` is the WuBu-hoodie adaptation of a different show.
A docstring never outranks the character's own frames or the user's ruling ("if it
is not Cleveland Brown it's wrong"). Recipe and drift rules:
`references/cast-locks.md`.

REGISTER: NEVER OVERRIDE THE CHARACTER'S OWN. A brief that asks for "photoreal
live-action grade" on a cartoon character pulls the model off the design; the
same brief written plainly — name, canon traits, wardrobe, street — came back in
his own 2D cel register and was the first take that read as him at a glance. Ask
for the character's register, not a grade that fights it, and take the register
from the series' own finished footage when that footage actually shows the
character.

THE LOOK IS MEASURED FROM SHIPPED FRAMES, NOT FROM A SPEC. Before writing one
vehicle for a series that already exists (an album, a channel, a prior master),
pull frames from its OWN finished footage and copy what is there: register,
wardrobe, palette, camera grammar, and who shares the frame. A spec string or a
design doc records intent — it is not what shipped, and prompting from it
produces a different show. BUT CHECK THE FOOTAGE IS THE SAME SHOW: a series can
carry clips of a sibling production under the same lyrics (the album's
`tiktok_clips` are a robed-wizard show, not Cleveland). When the shipped pixels
belong to a different show, they are evidence for tempo, cut rhythm and packaging
only — the look comes from an approved take of the character in hand, and the
mismatch is named in the project record so the next session does not re-derive
it. Identity and look locks live in
`references/cast-locks.md`; where the shipped pixels and the spec disagree, the
pixels win and the disagreement is named in the take log. The album's own concept
bank (`ab_prompts.md`, usage rules in `AB_DA.md`) is transcribed in
`references/album-event-bank.md`.

ONE EVENT PER SLOT FROM THE PROJECT'S OWN BANK. A series with a concept bank
(per-track, per-episode) already carries the distinct happenings; a plan that
repeats "subject at place, singing to camera" across slots is the blandness the
user rejects. Give every slot a different event and a different motion motif from
that bank, keep the series coating constant, and reserve the maximal concepts for
choruses and hooks (verses stay in the plain register). The Quahog Golden Album's
nine events are transcribed in `references/album-event-bank.md`, with the usage
rules that come with them.

ONE ACTION PER MUSIC VIDEO — THE COHESION LAW (user rejection: "not a music
video, its 3 segments jumbled with random montage moments"). Distinct events and
distinct motion motifs are NOT a licence to teleport. A video is one continuous
action in one world; the variety comes from the CAMERA, not from restaging the
subject every few seconds. Write the action first ("he walks down Spooner Street
and the road turns to gold behind him"), then the shot list as a camera
progression over that single action — wide behind, waist-up tracking, low on the
ground, the pass, the turn, the close-up on the hook, the wide exit. Rules:
(1) every cut exists because the camera CHANGES (lens, height, distance,
direction) at the same moment of the same action — never to decorate a bar;
(2) wardrobe, light, time of day, direction of travel and geography are constant
across shots, and are restated verbatim in every vehicle so the model keeps them;
(3) a shot never repeats a framing another shot already used — two hooks sung in
two identical medium close-ups are a repeat, restage the second as profile or from
behind; (4) the event/motif distinctness gates apply WITHIN that action (each
stage of the walk is a different happening), not as a buffet of locations. If a
finished cut reads as clips in a random order, the fault is the camera plan: fewer
shots, longer holds, never more cuts. STAGE THE LYRIC, NOT THE MOTIF: every scene shows
what its own line says ("given the boot" is a boot kicking scripts off a table), and a
motif like gold enters only when the lyric names it. Line-by-line procedure, refire
policy and the frame-grid law: `references/lyric-first-shot-plan.md`. Nine-shot worked
example: the project's `PLAN_V2_*.md`.

VEHICLE CRAFT — WHAT SEPARATES A PERFORMANCE FROM A POSTER. Four measured rules;
the full research (168 slop.cc pages, their own delivered prompts) sits in
`references/slopcc-corpus.md`.

1. WRITE A TIMING CLAUSE IN SECONDS. Every delivered Slopcannon prompt carries
one: "Timing: 0-1 second hold the pose; 1-3 seconds crouch and compress in
anticipation; ... land with a squash at 5; hold a proud pose." A vehicle that
says only "he sings the hook twice" lets the model invent pacing and comes back
a static poster with an open mouth on one frame. Template for a 5 s singing slot:
`Timing: 0.0-0.8 s he holds still, weight on his left leg; 0.8-1.2 s a breath and
one brow lifts; 1.2-3.8 s he sings, jaw wide on "WORD" and small on the small
words; 3.8-4.2 s the last word lands and the mouth closes; 4.2-5.0 s the EVENT
happens and he holds.` The event always sits in that last beat, after the words.
A copy-ready skeleton with the identity lock, timing clause, look block and
footer is `templates/vehicle-timed.txt` — copy it and replace the brackets.

2. SPECTACLE NEVER SINGS. A concept-bank prompt (ascension, colossus, war rig,
summoning circle) describes a happening, not a performance: fired alone it
returns a beautiful silent shot. Every track therefore needs TWO takes — a
performance close-up that carries the vocal, and the spectacle shot for the
chorus — and a slot is only called a singing slot if its vehicle opened with the
performance window.

### 3. Plan (the contract)
Read references/direct.md. Write MV_PREPRO from the timeline: one row
per scene in song order with number, song in/out, lyric lines covered,
SINGING or CUTAWAY tag, setting, characters + bank references, one
beat, one camera move, motif callback, transition.
HERO LINES (2026-11-22, lipsync fix wave): mark the hero sung
lines in the cue sheet at plan time — chorus keys, the lines
the video is remembered by. Hero lines get the reroll budget,
the warp effort, and the bilabial QC row (Stage 5); non-hero
sung lines are planned as coverage from the start instead of
arriving there after failed pulls. Sync effort is budgeted,
not spread evenly: a few sung close-ups, chosen well (Kult
Studios' rule).
The plan must pass the banger test as a gate
(2026-11-13, taste research — this replaces the old "hook in the
first 0.5–3 s" wording). FRAME 0 IS THE PEAK IMAGE: carry element +
a motion event + an open mouth if the intro is sung — no leader, no
establishing still, no cloned pre-word frames. START ALREADY
TRANSFORMED (2026-11-15, esoteric-AI-video attention study): where
the intro slot carries a transformation or wrongness event, frame 0
shows the TRANSFORMED state — the hook is a state, not an event the
viewer waits for, and there is no "before" shot. The grab is a
prediction error: one scene-inconsistent, disgust-textured thing
inside an instantly legible space registers in ~100–200 ms, before
caption or narrative can — so the space reads normal and the one
thing in it does not. The FIRST CUT lands
at ≤2.5 s, on the first downbeat or first word onset, whichever is
first. The intro passes a MUTED 3-SECOND TEST at QC: motion visible,
carry element visible, mouth open if sung. A plan whose S01 vehicle
describes a settle, a zoom-in, or "the scene opens" fails this gate.
The plan carries a PER-SECTION ENERGY ARC in cuts/minute, measured
at plan time: verse 12–20, pre-chorus ramp 20→40, chorus 40–66,
bridge 15–25 (a texture break — location, colour, speed, or one
unbroken take; never just more of the same faster), outro 10–15.
The FINAL CHORUS is the densest section (≥1.5× verse density) and
holds the visual peak. Never cut on every beat for a whole section —
vary on-beat/off-beat; hold a shot across bars to build tension,
then snap back. The plan NAMES, per section, the tension (what
tightens) and the release (what lets go); a section with no named
tension/release is an unplanned section. One repeatable motif
returning at least 3 times, bridge contrast, final frame rhyming
with the first. Short lines (~2–3 s) are pickups inside longer
sections, never stretched to a full scene; long holds get an explicit
coverage decision. CHORUS-HOOK TEST (cheap proof before full spend):
the first volley leads with the hook scene; if its QC fails the plan's
look, fix the plan before firing the rest — never fire a whole song on
an unproven look. GATE: the plan is written to the project record
and self-approved under standing authorization (user, 2026-09-29) —
no per-plan user approval is sought or awaited before render spend;
volleys proceed autonomously per Stage 4. Only identity,
irreversible, and rights-and-money decisions surface to the user.
The user sees the plan in the delivery, not before spend. Proposals
are diffs to plan rows, not prose.
PLAN SHAPE — THE FULL RESTAGE (2026-11-22, Bone study): a
named plan shape alongside the default montage plan. The
song's lyric stock is restaged onto a known story's plot
beats IN PLOT ORDER (Bone's TITANIC restage of the Smoove
song family: 23 segments, ~7.2 s average). GATE: at least
two lyric lines must land on story beats that illustrate
their meaning — doom/hook lines on consequence beats (in the
mine world: the elevator that never comes, the shift that
never ends) — else it is a costume montage, not a restage.
Supporting laws from the same study: DESIGNATED HOOK SINGER
+ a recurring stage device carry the title phrase; DIEGETIC
HOOK NAMING — one in-world proper name per video (a ship, a
place, a crew name), never caption text; CAMEO ECONOMY — a
likeness cameo is one scene, one signature garment, the
pivotal line; PACING RULER — opening identity anchors hold
3.3–5.2 s each, spectacle set pieces may hold 11–13.5 s.
(The FULL RESTAGE deliberately fails the episode shuffle
test — plot order is the shape. It is an MV plan shape, not
an episode-script shape.)
EVERY SLOT CARRIES A NAMED EVENT (2026-11-13, user order — "bland
events and same events makes a bland video"): a scene row that is a
subject at a place ("at the pier, she sings") is an atmosphere, not
a scene. Before the banger test, every row of the scene table
carries an EVENT column naming one happening from the studio Event
Library (`studio/event-library/EVENT_LIBRARY.md` —
64 events, 12 families) — start → peak → payoff, the peak on a
named beat or word. (1) DISTINCT WITHIN THE VIDEO: no library event
repeats across the plan's rows; a returning motif is staged as a
different event or an explicit escalation, never a re-run.
(2) CHECKED AGAINST THE LEDGER: the plan is checked against
USED_EVENTS.md in the same directory — an event used in either of
the two most recent MVs needs a materially different staging
(named in the plan) or a different event; signature-tier events
(library 1.1, 1.6, 3.1, 6.1, 10.5) never appear in consecutive MVs.
(3) Montage rows draw EVENTS, not atmospheres — a montage row
naming a mood instead of a happening fails this gate. (4) The intro
slot takes a HIGH-energy event, already in motion at frame 0.
(5) THE VEHICLE LEADS WITH THE EVENT: in every vehicle, the event
sentence (what happens, peak on its beat/word) is written before
the LOOK block and all other prompt detail. Full procedure:
studio/event-library/WORKFLOW.md. (6) MOTION-MOTIF AXIS
(2026-11-15, MV-21 verdict — the user docked motif overlap at
85%): distinct events are not enough. The plan also carries a
MOTIF column naming each slot's motion motif — the locomotion /
motion pattern the slot is built on (surfing, falling, passing
through snow, rising, spinning, pouring, chasing…). No motion
motif repeats across slots within one video, checked with the
same rigour as event distinctness: slots that share a motif are
a repeat even when every named event differs (MV-21's events
were ledger-distinct; its surfing and snow-passage motifs were
not). A returning motif is legal only as an explicit escalation
named in the plan, never as a re-run under a new event name.
A plan with no EVENT column, a duplicated event, a duplicated
motion motif, or an unchecked ledger repeat FAILS Stage 3.
EVENT OPTIONS FROM THE 2026-11-15 STUDIES (named classes the EVENT
column may draw on; the distinctness and ledger rules above apply
unchanged): (a) GAG-TRANSFORMATION TIMING — a transformation event
staged like a manzai joke: mundane setup held just long enough to
read as normal, the turn, then the morph as the punchline, its peak
on the named beat/word. A transformation that starts wrong and
stays wrong is a state (see START ALREADY TRANSFORMED), not this
event. (b) COGNITIVE-GLITCH / SCALE-VIOLATION class — one
impossible thing inside a legible space: a scale violation or
impossible geometry with no creature at all (the place itself is
wrong), a morph left unresolved at the cut, texture wrongness, or
impossible physics played deadpan by everyone on screen. One
invasion per slot — the background must read instantly so the
violation does too. (c) THE SOFT THREAT (surreailist study) — a
caring, sacred, or beautiful gesture held one beat past comfort or
turned slightly wrong: the slow register of the transformation
family, no jump and no morph climax. (d) ONE COHERENT ELSEWHERE —
the plan names the single elsewhere its portals and transformations
open onto, and every take in the video is a grab from that same
place; a shared world-logic is what lets montage cuts jump worlds
without reading as random. (e) THE KEYHOLE (surreailist study) —
the slot framed as a keyhole glimpse of a larger unseen film: the
plan names the unseen film the slot belongs to and shows only the
glimpse; the pull is the implied rest of the room. A framing
discipline for dread-register slots, not a footage technique (full
form in visual-mv-forms). (f) THE FOG SEAM (surreailist study) —
loop or bridge closure by one cyclical ambient mover (fog, rain,
breathing, candle flicker) inside a held tableau: the scene never
finishes happening, so the loop closes by construction — the
closure claim is still subject to the LOOP IDENTITY GATE
(Stage 6). Bumper and
instrumental/bridge slots only — sung slots stay under the motion
law (full form in visual-mv-forms). (g) THE LIQUID WALL (Muroi
study) — a peak-frame event: a visually complete photoreal scene
in which exactly ONE load-bearing boundary behaves liquid
(rippling wall, meniscus floor, sagging door), the failure placed
on a contact line the eye checks, the subject kept solid as the
verification anchor, and the liquid state present at frame 0 — no
glitch vocabulary, no textural brokenness, one wrongness only.
Its timing companion THE VERIFICATION FREEZE (a 6–12f suspension
inside motion at the peak frame) is defined in visual-mv-forms.
Dose note (attention study): keep the
threat obviously artificial — morbid curiosity is reward-linked,
but recreational fear has an inverted-U dose curve; threatening
enough to hold, artificial enough not to repel.

4. ONE PROPOSITION, THREE VIEWS. A video needs one picturable proposition plus
2-3 recurring elements whose meaning changes (a hand, a reflection, the gold
creep) — a list of handsome locations is not an idea. Coverage is three views
with different jobs: wide explains the space, medium reads posture and hands,
close-up carries one emotional change. Five near-identical waist-ups buy less
edit freedom than three with different jobs.

The sourced version of these four rules — page citations, staging syntax, the
pre-fire checklist and the measured failure modes — is `references/prompting-craft.md`.
Read it before writing a batch of vehicles; the skill body is the summary, that
file is the evidence.

WHEN A ROUTE IS REJECTED: stop it in that turn — kill the running job, delete
the downloads and weights, remove the abandoned reference file — and write the
rejection into the skill before the next fire. Do not keep a rejected tool
"in case", do not re-offer it with a new name, and do not spend the user's
turn arguing for it. The user's ruling governs; the job is the output, not the
tooling.

PURGE IT EVERYWHERE IN THE SAME PASS, then prove the purge. A rejected route
survives in the skill body, a reference file, a project handoff, a script and
several research notes at once; cleaning only the file in front of you leaves a
fallback the next session reads as live guidance and re-proposes. Sweep the
skill dir, the repo and the project for the route's name, delete the recipes and
model/checkpoint paths, tombstone the research notes (name-free), and leave
zero hits outside the single rejection line that says the route never worked.

ACCOUNT-GATED SITES: the harness's automation browser is its own
profile and does not share the user's daily browser cookies, so "sign
in on my Edge" never reaches it. When a site needs the user's account,
launch a normal **visible** Edge on a dedicated profile with
`--remote-debugging-port=9222 --user-data-dir=<dir>`, let the user sign
in themselves in that window, and drive that same window over CDP
(`scripts/cdp-edge.mjs` — Node global WebSocket, no deps). The session
persists in that profile dir across runs. Never create the account,
type a password, or take credentials in chat.

Built from scratch with WuBuTV tools. Never copy another workstation's
UI, credit system, branding, or prompt format. The public workflow shape
is song in and timed video out. Everything else here is WuBuTV native.


## What this engine refuses (hard stops)

- A plan from a uniform grid or an unmeasured timeline.
- A SINGING vehicle without performance-window staging.
- A take in the cut without a QC row, or a master with a failed gate open.
- A third reroll of the same vehicle (retire + restage instead).
- Generated audio as soundtrack or timing source; any time-stretch of the song.
- A master in an MP4 container whose audio stream is not AAC (MP3-in-MP4 plays silent on phones — MV-2 2026-11-02, MV-6 2026-11-06). The delivery gate ffprobes codec_name and refuses anything but aac.
- Captions burned into generated footage; text or logos generated inside a clip.
- Licensed characters, plots, dialogue, logos, or real-person likeness for commercial use.
- The peak-tween assembly method, in any form, forever. It produced fake alignment on MV-2 v1 and was rejected by the user.
- Any slow-down warp past 2x slow (playback speed below 0.5x) on any
  interval, any frozen frame while words are playing, and any reused
  take covering vocal words at a different song position. (Per-word
  time warping itself is the sanctioned method since 2026-11-06 —
  see WORD-SYNC; speedups are fine, slowdowns are capped.)
- Stop-start flow: a take that opens on a held still and bursts late, or
  joints that do not line up frame-to-frame (see CONTINUITY METHOD).
  A master that reads still → burst → still fails even if every word lands.
- A hard jump cut inside a lyrical passage, or a closed-mouth cover under a sung line. Both produced the MV-5 v2 playback rejection (2026-11-06).
- Slopcannon's name, cannon branding, contest/merch mechanics, wiki text, prompts, or UI — the workflow is rebuilt, the brand is not.
- Probe clips. Every fire must be a real take for a real slot. "Fire a quick
  test to see if it works" is banned on the free backend: queue slots are the
  scarce resource, so a throwaway costs a usable take's wait. Test the written
  vehicle on the slot it belongs to and judge that take.
- Hermes-side image/video APIs for WuBu media. `image_generate` and any
  generation connector bill the user's API for something the free LoreMotion
  backend does at no cost; the standing rule is never use them for this work.
- Masked-mouth repaint in any form (crop-and-paste mouth replacement, any model), 3D previs
  renders, and code-drawn character rigs — the repaint pass never worked and was
  ruled a hallucinated route by the user. Do not rebuild it, do not
  re-propose it under a new name, and never list it as a fallback. Sanctioned sync
  is picture time-warp onto the song (`references/time-warping-to-song.md`).
- Filling a slot by cloning the take's last frame (`tpad=stop_mode=clone`) because the
take is shorter than the slot. Compute the deficit first — sum(slot − usable source)
per segment — because that number IS the frozen seconds the master will carry, and
freezedetect on the delivered file will reproduce it almost to the frame. A take
shorter than its slot is a bank gap to fire against, or a warp inside the cap, never
a hold.

## Alternatives for better results

- If a track is short, a single volley may cover the whole song. Say so in the plan instead of padding scenes.
- If a scene keeps missing on the same axis, restage it from scratch instead of rerolling the same vehicle a third time.
- If the user names a character, a setting, or a story beat with the track, that direction outranks the defaults for that track only.
- The whole sync story on this backend is prompt-steering plus a coverage budget:
the timing clause, stress weighting, and montage/kinetic coverage where no mouth
can carry the words. Do not offer a repaint pass as the next step — it was built
and rejected (see the hard stops). Audio-conditioned generation (LTX
`/v2/audio-to-video`, paid per second of audio) is the only real escalation, and
it is the user's money call, never a proposal of mine.


## Reference index — where the depth lives

The body above is the law: it decides what a cut is, what fails, and what is refused.
Everything below is the measured depth behind it. Read the file, not the summary, before
spending a fire on the topic.

| File | Carries |
|---|---|
| `references/word-sync-and-continuity.md` | WORD-SYNC conversion math, stress weighting, CONTINUITY METHOD (no stop-start, frame-to-frame joints) |
| `references/eight-stages.md` | the eight gated stages in order: receipt → timeline → bank → plan → fire → QC → assembly → delivery |
| `references/project-record.md` | what every MV project folder must contain, and why the record is the engine's memory |
| `references/mv2-timed-pipeline-proof.md` | MV-2 v5/v6 proof: time-ratio rule, the v5 rejection, what the numbers actually said |
| `references/text-only-prompting.md` | text-only prompting discipline (the adapted timed-plan method) |
| `references/text-only-55-rules.md` | the 55-rule fold, the triple devil's-advocate adjudication, warp-rescue, structural-slot rule, assembly coverage taxonomy, caption law, repaint-test post-mortem |

### Ruled, not open (2026-12-14)

The mouth-repaint contradiction is closed: the user ruled that the masked-mouth pass
never worked and was a hallucinated route. The repaint recipe is deleted from the
skill, from the ComfyUI references and from the MV-37 handoff. "Audio-conditioned
generation" (a generator fed the song itself) is a different thing and remains the
only real escalation, as a money call, never a proposal.

### Further references

`album-audio.md` · `album-event-bank.md` · `album-pipeline.md`
`assemble-and-gate.md` · `assemble.md` · `asset-search.md`
`audio-driven-lipsync.md` · `c11-toolchain.md` · `canon-audit.md`
`cast-locks.md` · `cookbook-sources.md` · `direct.md`
`fire.md` · `h3-dialogue-syntax.md` · `hard-rules.md`
`harness-adaptation.md` · `identity-across-shots.md` · `identity-and-transport.md`
`intake.md` · `loremotion-api.md` · `loremotion-backend-transport.md`
`loremotion-transport.md` · `loremotion.md` · `lyric-first-shot-plan.md`
`lyric-to-shot.md` · `master-assembly-gates.md` · `master-gates.md`
`moss-catalog.md` · `on-model-and-transport.md` · `open-source-skills.md`
`performance-window.md` · `pose-reference.md` · `prompting-craft.md`
`qc.md` · `review-gates.md` · `sheet-timing-and-karaoke.md`
`singing-takes.md` · `slopcannon-official.md` · `slopcc-corpus.md`
`storyboard-from-user-plates.md` · `storyboard-likeness-lanes.md` · `structure-and-cohesion.md`
`time-warping-to-song.md` · `timeline.md` · `timesink-toolkit.md`
`timing-a-cut-to-the-song.md` · `timing-likeness-transport.md` · `toolset.md`
`windows-asr-env.md` · `word-cut-stitch.md` · `word-sync-text-layer.md`
