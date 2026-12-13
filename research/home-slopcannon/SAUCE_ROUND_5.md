# Sauce round 5 — the retake economy, face repair, and our own C11 tools

Written 2026-12-11. Two halves: the remaining ring-4 sources,
found and read; and the tooling rebuilt in C11 with fixture proof.

## 1. The retake economy (the local-fix law, shipped three ways)

- **H3Retake** (jlucasmcrell/ComfyUI-H3-Multishot): regenerates
  one time window of a finished H3 clip with everything outside
  the window frozen as latents. Three modes — video+audio, video
  only (keep the performance), audio only (keep the picture). The
  window snaps to H3's latent grid (~0.14 s per slot; the node
  logs the actual window — check it, don't trust the seconds
  typed). The retake must be wired with the **same sampler and
  sigmas as the original render** or it won't blend, and the
  prompt is written as the shot at that moment, not a description
  of the whole clip — frozen material is context, not a prompt.
- **Retake Stitch** (the Director pack): the frame before the
  range becomes the first-frame anchor and the frame after becomes
  the last-frame anchor — exactly what H3's anchors are for — and
  the splice resamples head + retake + tail onto the 24 fps grid,
  audio handled as stereo 44.1 kHz. Retake length snaps to the
  17k+5 grid: the in-point is exact, the out-point is the nearest
  grid step. If no retake ran, the node passes frames through
  unchanged, so it can stay wired permanently.
- **H3 Audio Retake Studio**: a browser studio over the same
  idea for dialogue — select the words on a waveform, type the
  new line, and an H3 Flex LoRA repaints the speaker's mouth.
  Modes: voice only, off-screen voice, joint retake (voice and
  mouth in one pass, up to eight dialogue turns), redo-the-SFX,
  and a tracks mode that splits voices from everything else
  (Mel-Band RoFormer) so one track can be redone. A lip repair
  covers about seven seconds per pass. It depends on the
  ComfyUI-H3-Motion-Context-MultiRef and FaceRefine packs (which
  closes the Motion-Context-MultiRef queue item: it's the
  multi-reference context pack this studio and the retake flows
  build on).
- **The de-roping audio chain** (H3 Audio Smear → V2V Init →
  Audio Recover): when a clip is slowed, regenerated and
  compressed back, the picture obeys the retime and the audio
  doesn't — held regions come back rushed. The fix retimes the
  audio with the **same hold map** the video used, through a
  phase vocoder that keeps pitch (correcting hop-quantization
  drift, crossfading on the 512-sample lattice). Two measured
  warnings: the safe default is to ship the first pass's audio
  (already on the world clock, never vocoded); pass 2's
  regenerated foley comes back thinner — two vocoder passes and
  a VAE round trip eat about a third of the presence band
  (3.4–8 kHz).

## 2. TaoMate — face repair and reference upscaling

- **TaoMate-FVSR** (TaoLive AIGC, Nov 2026): restores faces in a
  finished clip using the soundtrack to drive the mouth, a
  reference frame (first frame through GPEN, or your own edited
  frame) to hold identity, and earlier frames for stability.
  Full-scene mode crops, restores and pastes back at the source
  resolution, so it drops into an existing edit; swap the audio
  and it becomes a visual dub. On the authors' 150-clip
  talking-head benchmark: best LPIPS (0.0793), DISTS (0.0858) and
  lip-sync Sync-C (7.413) among the methods compared — with the
  honest caveat that the enhancement variant scores *lower* on
  PSNR (23.52) while looking sharper: it drifts further from the
  original pixels. Budget ~14.9 GB of files and 32 GB RAM;
  longest fully tested input 14.88 s; output fixed at 25 fps;
  the 16 GB VRAM figure was measured on a capped data-centre
  card, consumer 8/12 GB untested. A ComfyUI branch ships five
  nodes and four workflows.
- **TaoMate-RefVSR**: reference-based two-step video
  super-resolution built on H3-Ref2VA — a latent upsampler plus a
  paired generator adapter, defaults of two Euler steps at noise
  0.5 for a 2× scale, with optional reference images and a
  matching HD opening frame. A third finish option beside latent
  upscale and Hi-Res Regenerate, and the one that can take a
  reference's detail with it.

## 3. Small tools with exact jobs

- **NKD Event Curve** (NKD Basic Tools, GPL-3.0): draw a curve
  and H3 times jumps, hits, explosions and dialogue to its peaks;
  the curve can also be copied from a song or another clip —
  event timing as a drawn control instead of prose timestamps.
- **Paintaplate** (AInVFX): paint an edit on a shot's first frame
  (FLUX Klein), SAM 3.1 tracks the object, and LTX IC-LoRAs carry
  the edit through every frame — erase, add, or relight — with
  untouched pixels bit-identical and the export in the plate's
  own format. 16 GB VRAM floor, ~79 GB of models. The "fix it in
  post" shelf gains its strongest member: a first-frame paint
  instead of a regeneration.
- Also noted from the same listings: **H3 Continuity Studio**
  (a visual-memory node pack for multi-shot H3 sequences — a
  room keeps its details across a cutaway and back) and two
  desktop script-to-film apps on the user's own ComfyUI
  (IV Studio, Mago Studio) — the pipeline shape keeps
  reappearing, which is the corroboration.

## 4. Our own tools, rebuilt in C11

Per the house rule (make your own version from scratch; the
troublesome dependency gets re-created in C11), the cannon's two
measurement tools now exist as zero-dependency C11 programs in
`tools/c11/`:

- **lint_cast.c** — the plan linter: cast-limit presence and
  membership, cast leaks, recognised mouth forms, vocal verbs on
  non-singers. Output matches the Python version finding for
  finding on the test plans; a clean plan exits 0.
- **take_sync.c** — the windowed cross-correlation sync measurer
  (the kit's method and thresholds) with the wiki's verdict
  layer: it classifies the error as IN SYNC, FIXED OFFSET or
  GROWING DRIFT instead of just reporting a number.
- Both were verified the way the kit's own conformance script
  demands — against synthetic fixtures with known answers: an
  aligned take reads 0.0 ms; a 320 ms delay reads −320.0 ms
  fixed; a delay growing 50 ms per second reads as growing
  drift. A take that can't be measured reports UNMEASURED
  rather than inventing a number.

## 5. What this round changed

- Playbook §7 (post shelf) gains H3Retake / Retake Stitch /
  Audio Retake Studio, the de-roping hold-map rule, TaoMate-FVSR
  and Paintaplate; §5.16 gains RefVSR as a third finish and the
  Event Curve as a timing control.
- Blueprint §5–6 updated to name the retake flows and the C11
  tools.
- Ledger ring 4 is now empty except the SteamTrain workflow ID
  (the cited ID resolves to an unrelated workflow; no correct ID
  found — left as a stated gap, not a guess) and tv.slop.cc
  (HTTP 451 on every route tried; its substance is covered by
  the Batch 2 notes).
