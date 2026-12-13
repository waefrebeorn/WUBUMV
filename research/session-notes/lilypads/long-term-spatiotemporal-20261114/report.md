# Lilypad study — Exemplar-based Video Colorization with Long-term Spatiotemporal Dependency (Chen et al., 2023) — 2026-11-14

Node: first unchecked in `LILYPAD_ROTATION.md`. Hop 3 from Deep
Exemplar (Zhang et al., CVPR 2019) — the direct follow-up, and
the last node of this chain: **chain cap reached; the hop banked
below is a FORCE-JUMP to a new branch.**

Method: arXiv abstract page (https://arxiv.org/abs/2303.15081,
crawled 2026-11-14 14:43 UTC) + the full paper PDF text
(https://arxiv.org/pdf/2303.15081, crawled copy 2026-11-09) read
end to end (method, losses, implementation, experiments,
ablations, failure cases, conclusion) + web search corroboration
for the hop candidate (Neural Frames, verified on its own site
and a worked tutorial). Research only; no follow, like, reply,
or login anywhere.

## What it is

- **Exemplar-based Video Colorization with Long-term
  Spatiotemporal Dependency** — Siqi Chen, Xueming Li, Xianlin
  Zhang, Mingdao Wang, Yu Zhang, Jiatong Han, Yue Zhang. School
  of Artificial Intelligence / School of Digital Media and
  Design Arts, Beijing University of Posts and
  Telecommunications. arXiv:2303.15081 (submitted 27 Mar 2023);
  manuscript header: preprint submitted to Elsevier.
- The problem it names, in its own abstract: recent exemplar
  methods "perform well in still scenes or scenes with regular
  movement" but "lack robustness in moving scenes due to their
  weak ability in modeling long-term dependency both spatially
  and temporally, leading to color fading, color discontinuity
  or other artifacts." Figure 1 makes it concrete: on a dancer's
  irregular movement DeepRemaster fades quickly and
  DeepExemplar generates discontinuous colour; on a boy riding
  past a graffiti wall (changing texture) both fade.

## How it works (the paper's own structure)

Three components: a Correspondence subnet and a Colorization
subnet (the inherited DeepExemplar shape) plus the new linkage
subnet. Work is in CIELAB (frame supplies L, network predicts
ab), input blocks of N frames processed sequentially because
compute limits sequence length.

- **Long-term SPATIAL dependency — parallelized CNN-Transformer
  block.** ResNet-101 features (first maxpool removed; relu1_2 /
  relu2_3 = low-level, relu3_3 / relu3_19 = high-level). The
  high-level feature is split in parallel: a CNN branch extracts
  coarse texture/structure, a Transformer branch computes
  correspondence (1) between every pair of pixels in the image
  — global, not kernel-local — and (2) between semantically
  similar pixels across the frames of a block (short-term
  temporal dependency / motion). Each branch feeds the other
  (CNN output supplements the Transformer's local
  representation, and vice versa); the augmented high-level
  feature is combined with the low-level feature through
  residual blocks. The Transformer branch is initialized from a
  pretrained video-instance-segmentation network (VisTR) —
  segmentation and colorization are close relations.
- **Double-head non-local operation (correspondence).** The
  augmented feature is contracted to two 256-channel features:
  a *vanilla head* (the feature as-is) and an *augmented head*
  (the feature parametrically added with the reshaped augmented
  high-level feature). Each head computes its own mean-centred
  normalized correlation matrix against the reference, warps the
  reference chrominance with a softmax (τ ≪ 1), and emits its
  own warped colour + similarity map — two pairs
  (ab₁, S₁, ab₂, S₂) into the Colorization subnet, which
  combines whichever head did better per region.
- **Long-term TEMPORAL dependency — linkage subnet.** Because
  the video is cut into frame blocks, continuity must cross the
  block boundary. The linkage subnet splits into *query* and
  *storage*: query pulls a hidden state hⁱₜ from the previous
  block by attention over representation similarity and adds it
  (residual) to the present block's high-level feature; storage
  folds the present block's information into hᵒₜ and hands it to
  the next recurrence. Previous methods propagated frame-by-
  frame; this propagates block-to-block, which is what holds
  continuity over a longer temporal range.
- **Colorization subnet.** Encoder–decoder with CNN-Transformer
  blocks and skip connections, tanh output. Inputs: both heads'
  warped colours + similarity maps, the block's luminance, the
  reference luminance, and the linkage hidden state. Its stated
  job: correct warped results with low similarity, generate
  colour in faded regions, smooth weird colour.
- **Losses:** L1 (λ 0.5 — more distinct colour than L2),
  perceptual (VGG19 relu5_2), temporal (RAFT flow warp error,
  occlusion-masked, λ 3.0), plus the adversarial + smoothness
  losses inherited from DeepExemplar (λ 0.2 / 4.0). Total loss is
  the weighted sum (Eq. 11).
- **Training:** DAVIS + FVI (YouTube-VOS sample) + Videvo =
  2,090 training videos; random clips ≤ 20 frames, first frame
  as reference, all resized 384×216; 10 epochs, AdamW, single
  NVIDIA 3090. Transformer details: LayerNorm, 3D sine position
  embedding, MHA heads 6 (correspondence) / 4 (elsewhere), 3
  CNN-Transformer blocks, 3 residual blocks.

## Measured results (paper's numbers, Table 1)

DAVIS / Videvo test sets, vs DeepExemplar [19]:

| metric | DeepExemplar DAVIS | ours DAVIS | DeepExemplar Videvo | ours Videvo |
|---|---|---|---|---|
| FID ↓ | 57.50 | **54.52** | 65.28 | **59.77** |
| LPIPS ↓ | 0.0687 | **0.0621** | 0.0808 | **0.0770** |
| PSNR ↑ | 31.05 | **31.77** | 29.96 | **30.50** |
| COLOR ↑ | 14.20 | 14.37 | 12.51 | 11.66 |
| WE ↓ | 1.931 | 2.486 | 1.294 | 1.599 |

- Best FID / LPIPS / PSNR on both sets — the most perceptually
  realistic and pixel-accurate results in the comparison.
- **The WE (warp error) caveat, stated by the authors
  themselves:** FullyAutomatic and DeepRemaster score *lower*
  WE, but "we claim that it is due to their faded color" — as
  colour fades, adjacent frames differ less, so the temporal
  metric improves for the wrong reason. A temporal-consistency
  number is only meaningful alongside a colourfulness number.
- Qualitative: alley walk (goods/backpack rotate and approach)
  — Gray2ColorNet fades at t3, DeepExemplar bleeds +
  discontinues, theirs stays distinct and continuous; bicycle
  couple — state of the art fades "especially on the blue
  trousers", theirs stays colourful; horse jump (partial
  occlusion t1/t2) and rotating helicopter — plausible where
  DeepExemplar puts a red artifact on the helicopter at t3.
- **Ablations (Table 2):** removing the Transformer branch +
  linkage subnet degrades every image metric and WE (the
  long-term modelling is doing the work). Removing the
  augmented head degrades all image metrics — and WE
  *improves*, the same fading artefact in miniature. Removing
  the linkage subnet alone: image metrics roughly hold, WE
  worsens — Figure 6 shows the moving horse's colour fading
  without it, preserved with it. The linkage subnet's measured
  job is temporal coherency, not per-frame quality.
- **The two heads are genuinely different tools (Figure 7):**
  the vanilla head wins most cases (texture-driven; the
  dancer's face is plausible only in its output) but fails
  where texture misleads — plane lettering dyed yellow because
  it matches a yellow sign's letters; grass tinted brown by a
  brown patch next to a white band in the reference. The
  augmented head (global/spatiotemporal features) gets those
  two right and gives incomplete, faded colour on the face.
  Neither head is sufficient; the subnet's combination is the
  mechanism.
- **Block size N (Table 3):** quality is essentially flat for
  N = 1…6; per-frame time falls then rises (self-attention is
  O(n²)) — fastest at N = 3 (DAVIS, DUR 0.0706 s) / N = 5
  (Videvo, 0.0575 s). Parallel width buys speed, not quality,
  past a small block.

## Failure cases (paper's own §5.3, Figure 8)

1. **Incorrect correspondence on near-identical repeated
   objects.** A rotating carousel: at t1/t2 the frames look
   like the reference, but the green/white horses have moved
   into the white/blue horses' positions; same-position,
   extremely similar objects are mistakenly correlated →
   inaccurate, inconsistent colour. Repetition + motion is the
   break — the correspondence cannot tell identical instances
   apart.
2. **Object absent from the reference.** A police car pulls
   into frame that the reference never shows; no colour can be
   warped to it, so it cannot be colourized well. The method's
   conclusion states the general form: "limitation due to
   strong dependency to reference image."

## Took (mechanics only)

1. **Carry state across the block boundary, explicitly.**
   DeepExemplar re-anchored every frame and still drifted over
   long horizons; this paper's fix is not a better per-frame
   match but a *handed-over hidden state* between blocks
   (query/storage linkage). WuBu's unit is a chain of ≤10 s
   takes, so the direct translation is: palette/grade state is
   an explicit object passed over the cut — last take's colour
   state is an input to the next take's grade, not something
   re-derived from its plate alone. This is the colour form of
   the CONTINUITY method (last frame → first frame), one level
   up: last *state* → first *state*.
2. **Two correspondence heads, combined, beat one good head.**
   A local/texture matcher and a global/semantic matcher fail
   in *different* places (faces vs lettering/grass), and the
   win comes from emitting both warped results + both
   confidence maps and letting the downstream stage choose per
   region. For any C11 colour-prop: run the cheap local match
   and a coarser global match, keep both confidence maps, and
   composite — do not pick a winner globally.
3. **Price the temporal metric against fading.** WE improves
   when colour fades; the authors say so about their own
   table. Any WuBu temporal-consistency check on grades/warps
   must be paired with a saturation check (end-of-span chroma
   vs start-of-span chroma), or a desaturating rescue will
   pass it. Measurable in C11 from per-frame chroma means —
   the saturation-at-end test banked in the hop notes last run
   is now paper-backed.
4. **Repeated identical objects + motion = correspondence
   failure.** The carousel failure is the colour version of a
   known MV hazard: repeated chorus visuals / identical
   crowd figures are exactly where a reference-based process
   confuses instances. A recolour rescue on a take with
   repeated identical subjects (matching outfits, cloned
   crowd) should be eye-checked first, and the cut — not the
   matcher — is the fix.
5. **New object, no colour.** Anything that enters frame
   without existing in the reference plate gets no warped
   colour. In MV terms: a take whose world introduces an
   object its plate doesn't contain is not rescuable by
   exemplar recolour for that object — it needs the plate
   re-drawn or the span covered by montage.
6. **Small blocks are enough; width buys speed, not quality.**
   N = 3–5 with flat quality across 1–6 means the linkage, not
   the block size, carries continuity. For a C11 shape: short
   spans + an explicit state hand-over beats one long
   propagation pass — the same scoping conclusion as Deep
   Exemplar, now with the mechanism that makes short spans
   compose.
7. **Spatial long-term = let a region draw evidence from far
   away.** The Transformer branch's pixel-pair correspondence
   is what stops texture-change fading (the graffiti wall):
   when the local match's texture changes, a far/global match
   still knows what the thing is. Portable form: a colour
   decision should consult the take's global palette (the
   plate, the section look) as well as its local match —
   local-only matching is the fading failure.

## Adjudicated OUT / not adopted

- **The network itself (ResNet-101 + Transformer + GAN
  training, 3090-bound) — not adopted.** Same honesty standard
  as Deep Exemplar: the portable parts are the design
  decisions above (block linkage, two-head correspondence,
  confidence-gated combination), buildable as classical C11
  shapes if colour-prop is ever built.
- **Whole-video colorization as a goal — still out.** This
  paper extends the horizon; it does not remove the reference-
  dependency limitation, and its own failure cases are MV-
  shaped (repeats, entrances). Per-take rescue with state
  carried over the cut remains the scoped use.
- **No prompting craft, start/end-frame method, kinetic type,
  or looping method exists in this node** — it is a CV paper,
  not a creator. Nothing invented to fill those columns. (The
  forced-jump hop below is where the workflow columns live
  again.)

## Honest scope

- Read: the full paper text via the arXiv PDF (two-column OCR
  extraction — equations and some table layout garbled in
  extraction; all prose, the Table 1/2/3 numbers above, and
  the failure-case descriptions were legible and cross-checked
  against the abstract page). No code was run; no
  implementation was inspected; speed/accuracy figures are the
  paper's, on its hardware and datasets.
- The manuscript is a preprint submitted to Elsevier; no
  published-version differences were checked.

## Kevin Bacon chain (guardrails applied)

- Solo-first: the paper studied alone before any hop.
- **Chain cap reached** — anabology (forced jump, hop 1) →
  Deep Exemplar (hop 2) → this node (hop 3). The hop banked
  below is therefore a **FORCE-JUMP to a new branch (new chain
  hop 1), not a follow-graph or citation hop**: **Neural
  Frames** — an audio-reactive AI music-video generator
  (8-stem analysis, modulation mapping, prompt timeline).
  Category cross: CV research paper → MV tooling. Full notes:
  notes/neural-frames-hop.md.
- Novelty+usability: grep-verified 2026-11-14 — "Neural
  Frames" appears in neither SOURCES.md, LILYPAD_ROTATION.md,
  nor BAN_LIST.md (its appearances in this run's search
  excerpts are tool roundups, not banked nodes). Usable as:
  stem→visual-parameter modulation mapping (a stem drives
  strength / zoom / pan / rotation) — the productized form of
  THE RIVER's stem-tributary device and SoundBoost's
  cut-density-follows-loudness rule, with a timeline of prompt
  clips that blend into each other (a start/end-frame chain by
  another name).
- BAN_LIST checked: it bans station story nodes/settings, not
  MV tooling; neither this node nor the hop appears in it.
- Rejected hop candidates: ColorMNet (Yang et al., ECCV 2024,
  arXiv:2404.06251 — the memory-based successor that cites
  this paper; it would be hop 4 of the same chain, over the
  cap — its existence is noted here so a future branch can
  start from it deliberately); DeepRemaster (already rejected
  last run, and its fading failure is measured in this paper);
  BiSTNet (same exemplar-colorization family, same over-cap
  problem).
- Blind random input: **"ladder"** (Python `secrets.choice`
  from a generic noun pool filtered against BAN_LIST text and
  the used draws cradle / satellite / harbor / river /
  feather / sailboat / vessel / compass / ember / sun). First
  draw accepted. Load-bearing in the banked form idea below.

## Banked form idea — THE LADDER (blind draw: "ladder")

Each 10 s beat is one rung higher. A ladder (fire escape,
orchard ladder, ship's rigging, a light-truss — the world's own
ladder) stands in frame and the singer/world climbs exactly
one rung per beat; the cut hides in the foot leaving the rung
or the hand gripping the next one. The ladder is the
continuity object *and* the progress meter: the audience can
count how far through the song they are by how high the climb
has got, the way THE HARBOR's reset and THE SUN's palette
carried their beats. At the bridge the ladder runs out — the
top rung is the section change (step off onto a roof, a stage,
a different world) — and the outro descends, one rung per
beat, back to the ground of the first frame. Colour note from
today's node: the ladder is also the state hand-over made
visible — the climber carries the palette up with them, rung
(= block) to rung, instead of each world re-deriving it. Test
as a still-chain pair (same ladder, rung 1 → rung 2, world
changed, climber + palette carried) before any volley use.
Sibling of THE COMPASS (points to the next beat) — the ladder
*is* the beat count, climbed.

## Creative-idea theme this run

**Block linkage / state hand-over across cuts** (today's
visual angle; previous runs: colour as the continuity object,
through-line device, Vogue pose-as-cut, stem-split slots,
harbor / locked-off escalation, satellite orbit, cradle shot).
One liftable idea noted for the MV visual-forms repo: treat
every 10 s beat as a frame *block* with an explicit carried
state — palette, a continuity object, and one motion vector —
handed to the next block as an input (the linkage subnet's
query/storage shape), instead of each take re-deriving all
three from its own plate. THE LADDER above is the visible
form; the invisible form is a per-project "state card" written
at each cut (palette hexes + object + exit motion) and read as
the next take's brief constraint. See mechanics 1 and 6.

## Follow-ups

- The colour-rescue experiment order from last run stands,
  updated: (1) check the take's L channel is clean luminance;
  (2) scope to the single take, its own plate as exemplar;
  (3) eye-check fast-motion spans AND repeated-identical-
  subject spans first (this paper's Figure 8); (4) pair any
  temporal-consistency read with a saturation-at-end read
  (mechanic 3).
- Next run studies the forced-jump node (Neural Frames, new
  chain hop 1). The older queued branches (@slopAMPapp,
  @rearden_primus, @aidoga_lab, @MeanOrangeCat, @AibeginnerR8,
  the series lilypads, the Sloppies winners) remain available;
  ColorMNet is noted in this report as a deliberate future
  branch start, not a hop.
