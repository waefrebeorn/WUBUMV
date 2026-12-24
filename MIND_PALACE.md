# The WUBUMV mind palace

This repo is a building. Learn the building and you never have to
search it: every kind of thing lives in one room, the rooms are
arranged in the order the work flows, and each room has one object
in it you can't forget. New agent? Take the tour (it's also the
read order). Looking for one thing? Use the directory at the end.

The main corridor is the pipeline itself. You enter with a song
and leave with a master.

## The main corridor — a song walks through

**The Foyer** — `START_HERE.md` (the agent walkway), `SAUCE/`
(the short version of everything learned, 01–26 — start at
`SAUCE/README.md`), `README.md`, `ONBOARDING.md`, this palace, and
`CATALOG.md` (the inventory; counts dated inside it).
The front door. The rules of the house are carved over it: text
and code only, never media; the song is the tempo gospel; one
16:9 master per video; everything rebuilt from scratch (SLERM),
never forked.

**Room 1 · The Intake Desk** — a song on a turntable, still in
its sleeve. Intake sheets, lyric timelines and audio analyses for
every project live in that project's folder in the Project Vault
(below). The method is playbook §1–§3. The standing lesson on the
wall: *measure the song before you plan anything* — word timings come
from the audio (standing hybrid in `tools/lyrics/`, SAUCE/15 §1;
forced alignment against the true lyrics), never from the lyric
sheet alone, and estimated timings stay flagged as estimates.

**Room 2 · The Measurement Lab** — a metronome, a stopwatch, and
two clocks that only agree at certain frames. `tools/` holds the
measuring instruments: the C11 audio core (`tools/c11_tsm`,
`c11_superflux`, `c11_mir`, `c11_casa`, `c11_flow`, `c11_sep`,
`c11_voice`, `c11_vibrato`), the lyric tools (`tools/lyrics/`),
tempo and energy (`tools/tempo-energy/`), and the sync tools
(`tools/c11/take_sync.c`, `tools/c11/syllable_sync.py` +
`syl_warp.c` for per-syllable sync with time-morph gaps,
`tools/c11/singing_gate.py`, `tools/lint_cast.py` +
`tools/c11/lint_cast.c`; SAUCE/24–26). The lab's research wing is
`research/video-api-lab/` and `research/detection-research/` —
what the generators and detectors measurably do, as opposed to
what their docs claim. Rule of the room: *if you haven't measured
it, you don't know it yet.*

**Room 3 · The Concept Atelier** — a glass bead on a velvet
cushion. Where a remake is invented: translate the original's
whole world into your cast's world, map the jobs not the scenes,
keep the apparition slot. The method is the glass bead game
(`research/home-slopcannon/`, playbook §4). The creative library
(`research/creative-library/`) keeps the raw material: character
cards, set designs, motifs.

**Room 4 · The Casting Hall** — a row of turntables with faces
turning slowly: front, 45°, profile, 135°, back. Character sheets
and turnarounds are built here; the full craft is
`research/home-slopcannon/CHARACTER_SHEETS_AND_PLATES.md` and
playbook §5.16–5.17. The shared cast's own files live in
`studio/shared-cast/`. The identity ladder hangs on the wall,
strongest at the top: character LoRA, InfiniteYou, FLUX.2
multi-reference, InstantCharacter, PuLID/InstantID. Anchor
thought: *a face is a dataset before it is a reference.*

**Room 5 · The Plate Gallery** — framed storyboard plates, each
one a single shot frozen exactly as it will be filmed. Plates are
shot-specific — framing, angle, action — never mood boards. The
per-scene reference table is printed here before anything fires:
character refs (at most 3 for motion), face closeups, location
plates, crowd sheets, hero props.

**Room 6 · The Planning Desk** — a long desk, a ruler, a red
pencil. Timed plans are drawn here: scenes of 8 seconds or less
by default (longer only where SAUCE/18 allows), each cut owning
a range of the song, owned ranges tiling the song exactly.
Storyboard method: SAUCE/15. The desk's instruments are the plan
validators (`tools/lint_cast.py`, `tools/c11/lint_cast.c`) —
cast limits checked, mouths accounted for, no vocal verb on a
non-singer. *Lint before firing* is stencilled on the desk.

**Room 7 · The Forge** — the generation floor, and the loudest
room. Hosted takes were fired from here in the production era;
the local cannon is documented on the forge wall end to end:
`research/home-slopcannon/HOME_CANNON_BLUEPRINT.md` — files,
samplers, canvases, latent sessions. The skills that run the
floor are in `skills/` (slopcannon, video-api-mastery,
visual-mv-forms). The forge's first rule is over the door:
*test the riskiest scene first.*

**Room 8 · The Retake Workshop** — a workbench, not a furnace.
Nothing here is re-rolled whole; broken stretches are repaired:
window retakes with frozen latents, dialogue-line repair, face
restoration, first-frame paints carried through the shot. The
shelf is catalogued in playbook §7 and
`research/home-slopcannon/SAUCE_ROUND_5.md`. *Fix in post what's
fixable in post.*

**Room 9 · The QC Chamber** — five doors in a row, and you pass
them in order: singer and timing; identity and anatomy; the
story beat; continuity; polish. The gates themselves are
playbook §8, with numbers. On the chamber wall, the hoodie
wordmark — **~ WuBu ~**, in yellow, tildes included — because a
wrong wordmark fails a take no matter how beautiful it is.
*Never approve a beautiful take with the wrong vocalist.*

**Room 10 · The Assembly Floor** — a long table where the song
lies flat and every clip must fit it exactly, in whole frames,
to under a frame end to end. The full mix returns here and only
here (generation heard a lead-only stem). Master recipe on the
wall: no output `-r`; the setpts grid carries the timing.

**Room 11 · The Delivery Dock** — masters leave as playable
attachments, never bare links; corrected files never travel
under a superseded filename. Distribution records live in the
project dossiers (the Vault, below) and in
`research/SESSION_LESSONS.md`.

## The side wings

**The Project Vault** — `projects/`. Thirty-six folders:
MV-1 to MV-34 plus MV-37 and MV-38, plus a note on the two
workstation productions (MV-35/36, no folders). Each room holds the full paper trail —
intake, analysis, lyric timeline, plan, take history, cutlist,
QC record — and a `PROJECT.md` dossier telling how that video
was actually made, gaps stated plainly. Index:
`projects/README.md`. Two rooms are kept locked by the user's
standing orders: MV-8 v1 (never posts) — the locks are named in
the dossiers, not hidden.

**The Research Library** — `research/`. The study corpus: 664
registered sources and everything learned from them. Its own
index (`research/README.md`) divides it into wings: the living
synthesis (`AGGREGATE_LEARNING_SYNTHESIS.md` — the one document
everything else feeds), the session lessons, the home-cannon
studies, the lilypad maker studies, the Kevin Bacon recursion
(`research/kevin-bacon/`), the visual-forms library
(`research/visual-forms/`), and the dated one-off digs, kept as
dug. When the corridor rooms cite a rule, the evidence is on a
shelf in this library.

**The Studio** — `studio/`. Working stock, not studies: the pose
library (`studio/pose-library/`), the event library
(`studio/event-library/`), the shared cast (`studio/shared-cast/`).

**The Ops Attic** — `docs/`. How the house itself runs:
architecture, getting started, operations runbooks, the
failures-and-fixes ledger, and live state notes. Start at
`docs/README.md`. The migration record (`MIGRATION.md`) is
history — kept, labelled, not a door anyone should enter
through.

## Directory — where does it live?

| Looking for | Room |
| --- | --- |
| The complete method | `THE_WUBU_MV_PLAYBOOK.md` |
| Prompting workflows + taste | `research/prompt-craft/PROMPT_CRAFT.md` |
| Who to cast (Slopcannon world) | `SLOPVAULT/` |
| Singing-take craft | `THE_SINGING_TAKE_GUIDE.md` |
| The lore + story canon + 3D line | `WUBU3D_ANIMATION_CANNON.md` |
| The local (home) cannon | `research/home-slopcannon/HOME_CANNON_BLUEPRINT.md` |
| Character sheets & plates | `research/home-slopcannon/CHARACTER_SHEETS_AND_PLATES.md` |
| What every study taught, distilled | `research/AGGREGATE_LEARNING_SYNTHESIS.md` |
| Lessons that never made the playbook | `research/SESSION_LESSONS.md` |
| A specific video's history | `projects/MV-<n>_*/PROJECT.md` |
| The plan linter / sync measurer | `tools/lint_cast.py`, `tools/c11/` |
| Poses, events, shared cast | `studio/` |
| Pipeline skills | `skills/` |
| How the repo itself runs | `docs/` |
| Start a production | `START_HERE.md` + `SAUCE/README.md` path 1 + `templates/` |
| Sync a singing take | `SAUCE/25` + `tools/c11/syllable_sync.py` (gate: `SAUCE/24`) |
| Which rule wins | `SAUCE/19_CONTRADICTION_SWEEP.md` |
| Onboarding | `ONBOARDING.md` |
| The eras / what old work is | `HISTORY.md` |
| Project assets + HF pointers | `projects/ASSETS.md` |
