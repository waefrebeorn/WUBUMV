# Doctrine from the official SLOPCANNON skill (slop.cc, downloaded 2026-12-04)

Source: `https://slop.cc/.well-known/skills/slopcannon-music-video/` — SKILL.md (31 KB),
references/{direction,timed-plan,assembly,agent-cli,hosted-api,app-workflow,spend-and-safety,
company-integration}.md, 20 scripts. Local copy: `~/wubu/research/slopcc/slopcannon-music-video/`.
These are the rules that change how a take is written and cut. Hosted-only mechanics
(quotes, credits, MCP, server assembly) do not apply on the free LoreMotion route.

## Staging — the rule I was missing

State facing and travel for **every named subject in every shot**, in round brackets
straight after the name:

`CLEVELAND (profile, facing frame-right; walks left to right, easy pace)`

- Orientation: toward camera / away / 3/4 left-right / profile frame-left, frame-right.
- Motion: direction of travel in frame + pace.
- Movement goes **forward in the direction faced**. Never pair a facing with opposite travel.
- Tracking forward behind someone: write **"seen from behind, backs to camera"** — else a
  front-facing reference gets animated *walking backward*.
- Subject walking toward a frontal lens: write **"backward-tracking camera"** (camera
  retreats). "Frontal tracking" alone makes the camera dolly forward and moonwalk them.
- Square brackets are read as reference names — use round brackets only.
- Subjects look at each other/their path, not the lens, except in a vocal window.

## Vocal windows

- A line's window is first word → last word. Singer on screen, facing camera, **MCU or
  closer**, mouth unobstructed for the whole window. Wide full-body group shots cannot
  produce readable sync.
- Put entrances, reveals, set pieces and camera pull-backs **before the first word or
  after the last**. Stacking an event on the line makes the model play the event over
  the line.
- The model lip-syncs to the **whole scene chunk**, so loud described action or SFX under
  the vocal steals the mouth. Keep hits outside the window.
- Never ask for whisper/mumble/hushed delivery — that reads as a broken mouth.
- Compute `localMs = absoluteOnset − sceneStart` and write it:
  `At 00:02.180, CLEVELAND (S1) sings, <d>[English]exact lyric.</d>`
  A generic "sings to camera" is not a timing instruction.
- Non-singers: mouths closed, stated explicitly.

## Scene boundaries

- Phrase-safe boundaries inside the provider's 5–15 s window. Never cut through an
  intelligible word when a legal boundary exists.
- Keep 1–3 s ideas as **internal shots inside** a valid scene — never as their own
  generation duration.
- If a phrase exceeds the provider max: report the conflict, or use an **off-mouth visual
  cut** / a perceptually quiet internal split with continuity instructions. Do not pretend
  continuous sync across an unsupported duration.
- Quantize boundaries **once** onto the global frame grid (within half a frame); never
  round each scene independently and accumulate error. (Our 2712-frame bug.)

## Scene design

- One readable action per block, at most two or three camera setups.
- Continuity anchors: match cuts, repeated props, direction of travel, light, pose.
- **Escalate one visual idea across the whole video** instead of restarting spectacle.
- State forbidden text/brands by default.
- Review order: (1) singer and line timing, (2) identity/anatomy, (3) story beat,
  (4) continuity, (5) camera polish.

## Two separate sync gates

- **Mouth sync**: the performer follows the scene's local vocal timestamps.
- **Soundtrack sync**: the final file holds the unshifted, untrimmed master from PTS 0
  while the picture covers the same span.
Passing one proves nothing about the other.

**Prove the soundtrack gate by correlation, not by listening.** Decode the master and the
source to the same mono 16 kHz PCM and cross-correlate ~2 s windows at several points
(start, middle, near the end). Offset 0.000 s with r ≈ 0.99 at every point is the proof;
a drift shows up as a lag that grows across the file.

## Run their validator before spending anything

The skill ships the schema checker. Node ≥ 22:

```text
node scripts/validate-timed-plan.mjs work/timed-plan.json \
  --duration-ms <decoded duration in ms> --cast "CLEVELAND" --require-h3-vocals
```

`{"ok": true, "scenes": N}` is the pass. Hard constraints it enforces that are easy to
violate: `schemaVersion` is `1`; every scene is an integer `startMs`/`endMs` pair, the
first starts at 0, each scene is 5,000–15,000 ms, later scenes chain exactly, and the last
`endMs` equals `durationMs` (within 250 ms of the decoded audio). `--require-h3-vocals`
refuses any visible sing/rap/lip-sync verb without a timestamped `<d>` span, a stable
speaker id mapped to a named cast member, and the recognized silent-mouth phrasing
(`mouth remains closed`, `mouths stay closed`, `closed-mouth`, `remains silent`) —
"with mouth closed" is not recognized.

A 113 s track therefore cannot be 26 short scenes: 5 s floor → ~22 scenes of ~5.13 s, with
short lyric beats folded into a neighbour as internal shots.
