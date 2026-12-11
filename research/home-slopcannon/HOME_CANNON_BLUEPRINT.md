# The home cannon — a complete local Slop Cannon, on our own machines

The blueprint for running the whole music-video pipeline locally:
no hosted Cannon, no per-second credits, no provider moderation
layer. Assembled from the official Slop Cannon kit and skill, its
two published case studies, the Director's Wiki, the open-source
projects that already implement the pipeline locally (SingSync,
Lily Cut, OneShot MV, AudioLoopHelper), and the measured local-model
guides (wordbrew's H3 Toolkit, Darksidewalker's H3 guide, the
official ComfyUI H3 docs). Detail lives in the playbook
(THE_WUBU_MV_PLAYBOOK.md) and the study files beside this one; this
document is the map.

The shape is the Cannon's shape — intake, cast, plates, plan,
volley, review, assembly — with a named local tool or a measured
rule at every step.

## 0. The machine

- ComfyUI on the workstation GPU. Working floor for H3 finals:
  16 GB VRAM + 64 GB system RAM; 24–32 GB VRAM is the sweet spot.
  LTX-2.3 IA2V defaults want 24 GB VRAM (16 GB works at 960×544).
- Disk: ~50 GB for the H3 family (checkpoint + encoder + VAEs),
  100 GB free for outputs and swaps.
- CPU work (ASR, retime measurement, assembly, QC tooling) runs
  anywhere, including this VM.

## 1. Intake — the song becomes numbers

- Whisper large-v3-turbo word timestamps are the clock of record;
  Rumble-2-Flash (Reson8, 0.5B, Apache 2.0) is the independent
  second check. Never plan cuts from a lyric sheet alone.
- Lock score decides whether the plan may be timed at all: onset
  agreement between two independent detectors, 2–4 = lock,
  1.0 = chance, under 1.6 = arbitrary. Settle the downbeat phase
  by ear; detectors disagree by exactly one beat.
- Stems: separate the vocal before planning. On ad-lib-heavy
  tracks, prepare a **lead-only vocal stem** — that is the
  generation audio; the full mix returns only at assembly.

## 2. Concept — the glass bead game

- Translate the whole world of the original into the cast's world;
  map the jobs (the tempter, the driver, the one who waits), not
  the scenes. A connection is load-bearing when five more
  connections hold behind it.
- The recast test: a new cast must bring machinery the old one
  couldn't (a time machine, an alter ego). Keep the original's
  apparition slot structurally intact and translate the figure.
- Play it dead serious; no winking. The catchphrase, if any, goes
  once, at the very end.
- Concept document first (the Character Lab pattern): one file
  holding premise, cast, rules of the world, look, sound, and the
  order scenes get built — approved before any generation.

## 3. Cast — sheets, plates, and the identity ladder

- Character sheets are built, not found: lock the canon front
  first, then one view per generation run (front, 45°, profile,
  135°, back), accumulating references; same ground line and
  height guides on every view; generate the back from the front,
  never by mirroring.
- The turnaround set doubles as the character-LoRA dataset
  (~30 images, 1,500–3,000 steps, rank 16–32) — the gold standard
  when a face must survive a whole video.
- Identity ladder for stills, strongest first: a trained
  character LoRA; InfiniteYou (24 GB at 8-bit, sim_stage1 for
  similarity); FLUX.2 multi-reference (up to 10 images);
  InstantCharacter (under 22 GB offloaded); PuLID / InstantID +
  IP-Adapter FaceID (weight 0.6–0.8, CFG 4–5).
- Storyboard plates are shot-specific: the exact framing, angle
  and action of the scene they feed, generated with the cast
  refs, approved before the volley. A plate that only sets a mood
  is a failed plate. Multi-panel sheets are for stills pipelines;
  in H3 R2V a sheet works only with its own `<Picture N>`, panels
  described, and shots pointing at a panel.
- Reference classes, named: character refs (≤3 for motion),
  face closeups, location plates, **crowd sheets** (extras that
  match wardrobe without stealing character slots), **hero prop
  refs**. Print the per-scene reference table before firing.
- Local models carry no provider moderation layer: the likeness
  and remake lanes live here. The user's own lines still apply
  (no recently-deceased likeness, the child-figure policy).

## 4. Plan — timed, linted, locked

- Scenes 5–15 s (H3's trained envelope is 124–362 frames); cuts
  on the frame grid; boundaries quantized once onto the global
  grid, never re-derived per scene.
- The plan is a timed table: window, lyric span, singer, cast,
  plate, references, action, camera, lighting. Beat text stays
  under ~2,800 characters per scene.
- **Lint before firing** (`tools/lint_cast.py`): cast limit on
  every scene; no cast name in a scene's prose unless it's in
  that scene's limit; every non-singer carries a recognised
  closed-mouth form; no vocal verb on a non-singer.
- Dialogue staging budget: one line per shot by default; ~40
  words and 6 lines a minute; at least 35% of runtime silent;
  the speaker's moving mouth shows for about half the spoken
  seconds, the rest is reactions and hands.
- Write down the state changes the story permits (wet coat after
  the storm) before generation, so review judges against them.

## 5. Generation — the local settings canon

**H3 (the singing lane)**
- Files: `pruned_int8_convrot` checkpoint (21 GB), Qwen3-VL
  encoder as int8_convrot, standard int8 video VAE (not SOL —
  grid seams on smooth skin). No GGUF for this architecture.
- Sampler `euler` + `simple`; base 30 steps CFG 3; turbo 8 steps
  CFG 1 — and never use turbo for reference shots (reference
  adherence needs steps; ~25 steps, turbo off) or expect speech
  under 12 steps on a base file. Shifts 12/3 unless the file
  ships its own.
- Draft at 0.4 MP, final at 0.98 MP (1344×768). Never below
  ~0.2 MP / 240 px short edge. Lock the canvas before tuning the
  prompt — canvas changes the dialogue the same seed produces.
- Prompt structure: subject definitions first (each attachment
  named, with what to keep and what to drop), then
  `[Shot N]` blocks with single cut times, dialogue in `<d>`
  tags, soundscape and music fields filled or N/A. No negatives,
  no quality words, 100–200 words doing the work. Keyframe runs
  state the alignment out loud.
- Scene audio: the lead-only stem slice for the scene's window,
  cut on word boundaries (SingSync's overlap rule: feed 2–3 words
  past the owned range; owned ranges tile the song exactly).
- Continuity across clips is a **latent session**: pin latent
  checkpoints, continue with a 22-frame overlap tail by default,
  one contract (family, build, LoRAs, shifts, canvas) per
  session, anti-burn LoRA ~0.5 from the second clip.
- Finishes: latent upscale ×2 for a gentle finish; Hi-Res
  Regenerate at start noise 0.6 when real detail is wanted.
  Never stack finishes; finishes never touch the audio.

**LTX-2.3 (the long-form and dubbing lane)**
- IA2V: 1280×720, distilled LoRA 0.5, two-stage (8 steps + 3-step
  upscale pass), image strength 0.7/1.0, frames at 8k+1, prompt
  enhance off when exact text matters. LTX takes a negative
  prompt (NAG at CFG 1); H3 does not.
- Full songs: AudioLoopHelper — audio frozen (`noise_mask=0`),
  integer latent counts, per-section keyframe re-anchoring,
  retake windows for local fixes, audio-only IC-LoRAs (~0.5).
- ID-LoRA gives a person’s appearance and voice from a reference
  image plus a short audio clip; Dub-It IC-LoRA re-dubs an
  existing video (new mouths and audio, identity preserved).

**Band and full-song pipelines (already shipped, open source)**
- Lily Cut: bar-aligned clips (2–5 bars), 55 shot templates,
  per-member references, vocal-stem-driven singer assignment,
  Native Audio Lock into the H3 audio latent, a render queue
  that resumes after power loss, frame-accurate stitching.
- OneShot MV: energy-tiered cutting, portrait vision checks,
  SyncNet-scored take checks, drum-driven cutaways and post FX,
  EDL/FCP XML export.
- SingSync: the one-sentence-to-MV reference pipeline, and the
  retime method below.

## 6. Review — measure, don't vibe

- Review order: singer and timing; identity and anatomy; the
  story beat; continuity; polish. Never approve a beautiful take
  with the wrong vocalist.
- Sync has two independent checks (mouth sync, soundtrack sync)
  and three error shapes (fixed offset, growing drift, wrong
  performance) — classify before fixing; check the exported file
  at start, middle and end checkpoints.
- **Per-take retime**: ASR the take, match its words to the slice
  it was fed, offset = median difference; piecewise anchors when
  it drifts inside the take (SingSync). Or correlate the take's
  own audio against the song window by window (the kit's
  take-sound-sync thresholds: ignore under 80 ms, cap repairs at
  1,500 ms, require 40% coverage). Validate the measurer against
  a synthetic fixture with known offsets before trusting it.
- Check the take's END: grey-studio dissolves, mud and black
  live there; the first frame is guaranteed and proves nothing.
- Fix in post what's fixable in post (LSDub for mouths — it warps
  the singer's own harvested mouth shapes; X-Dub / Dub-It for
  re-dubs; ffmpeg for timing). Regenerate only what post can't
  fix. A take that fails the same way twice gets its inputs
  changed, not a third identical roll.
- The retake shelf, before any re-roll: H3Retake regenerates one
  window of a finished take with the rest frozen (same sampler
  and sigmas as the original render); the Audio Retake Studio
  replaces a dialogue line and repaints the mouth; TaoMate-FVSR
  repairs a soft or wrong-mouthed face against the soundtrack;
  Paintaplate carries a first-frame paint through the whole
  shot. Our own plan lint and sync measurer are C11 programs in
  `tools/c11/` — zero dependencies, fixture-verified.

## 7. Assembly — the song is the master

- Owned ranges tile the song exactly; segment lengths counted in
  whole frames off one shared grid; the finished video matches
  the song to under a frame.
- The full mix replaces the generation stem here, and only here.
- Captions, end card and graphics are post layers, timed from the
  same word clock — never baked into generation prompts.
- Provenance: MP4 metadata credit on every master; an invisible
  watermark (VideoSeal) is the shipped option when provenance
  must survive re-uploads.

## 8. What the home cannon does better than the hosted one

- No credits: the volley costs electricity, so the take budget is
  set by taste, not by a balance. The discipline that replaces
  the budget: test the riskiest scene first, and keep the review
  order — cheap generations make sloppy review the bottleneck.
- No moderation layer: remakes with recognisable casts, the
  project's whole point, run here.
- Everything is inspectable: the plan validator, the sync
  measurer and the retime are code in this repo's tradition, not
  a hosted black box.
- It survives: queues resume, latent checkpoints pin, and every
  rule in this document traces to a study file in this repo.
