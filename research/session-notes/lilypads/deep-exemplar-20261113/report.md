# Lilypad study — Deep Exemplar-based Video Colorization (Zhang et al., CVPR 2019) — 2026-11-13

Node: first unchecked in `LILYPAD_ROTATION.md`. Hop 2 from
@anabology (category cross: creator → CV research / tooling). It is
the tool inside step 11 of the "Escape Velocity" recipe: the grey
Seedance clips were recoloured from their own Midjourney plates.

Method: arXiv abstract page (https://arxiv.org/abs/1906.09909,
crawled 2026-11-13 14:44 UTC) + the full paper PDF text
(https://arxiv.org/pdf/1906.09909, crawled copy 2026-11-08) read
end to end (method, losses, implementation, experiments,
conclusion, limitation figure) + web search corroboration. The hop
candidate was verified on its own arXiv abstract page
(https://arxiv.org/abs/2303.15081, crawled 2026-11-13 14:46 UTC).
Research only; no follow, like, reply, or login anywhere.

## What it is

- **Deep Exemplar-based Video Colorization** — Bo Zhang, Mingming
  He, Jing Liao, Pedro V. Sander, Lu Yuan, Amine Bermak, Dong Chen.
  HKUST / CityU Hong Kong / Microsoft Research Asia. CVPR 2019,
  pp. 8052–8061. arXiv:1906.09909 (submitted 24 Jun 2019).
- The **first end-to-end network for exemplar-based video
  colorization**. The problem: colourize a grayscale video so it
  stays faithful to ONE reference (exemplar) image's style AND
  temporally consistent — per-frame image colorization flickers;
  propagate-from-first-frame methods accumulate error until the
  colours drift off.

## How it works (the paper's own structure)

- **Recurrent framework, reference consulted at EVERY frame.** Each
  frame's colourization is conditional on (a) the reference image
  and (b) the previous colorized frame. Because the reference
  guides every frame — not just frame 0 — propagation error cannot
  accumulate the way pure propagation methods' does. This is the
  paper's central design decision and its most portable idea.
- **Correspondence subnet.** VGG19 features (relu2_2 … relu5_2,
  multi-layer, concatenated) are extracted for frame and reference;
  a normalized-cosine-similarity correlation matrix over all
  position pairs (mean-centred features) finds dense *semantic*
  correspondence — the sky in the frame matches the sky in the
  reference even if it moved. A softmax with temperature τ = 0.01
  (≈ one-hot) warps the reference's chrominance (the work is done
  in LAB space: the frame supplies L, the network predicts ab)
  into a **warped colour map W_ab** plus a **confidence map S**
  (S(i) = max_j M(i,j) — how much to trust the match at each
  pixel). The matrix operation is the non-local operator turned
  *across* images instead of within one.
- **Colorization subnet.** An encoder–decoder (3 contractive + 3
  expansive blocks, skip connections, tanh output bounding the
  chrominance) takes four inputs — grayscale frame, warped colour,
  confidence map, previous colorized frame — and *selects* the
  well-matched colours and propagates them properly where the
  correspondence is weak. Where no proper match exists in either
  the reference or the previous frame, it predicts natural colours
  from learned semantics (large-scale data) instead of smearing.
- **Losses (jointly optimized):** perceptual (VGG feature distance
  to ground truth — be semantically plausible), contextual (output
  colours close to the reference's, forward-matched because some
  frame objects may not exist in the reference), smoothness
  (edge-aware WLS weights — neighbouring pixels with similar
  chrominance stay similar; kills colour bleeding), adversarial
  (a *video* discriminator over consecutive frame pairs, relativistic
  least-squares GAN — flickering pairs are easy to spot, so the
  generator learns coherence; self-attention + spectral norm for
  stability), temporal consistency (penalize colour change along
  the FlowNet2 flow trajectory, occlusion-masked), and L1 (only
  for the degenerate case where the reference IS a frame of the
  same video — the propagation mode).
- **Training data:** 1,052 Videvo videos (animals/landscapes) +
  Hollywood2 portraits filtered to 768 (too-dark/faded removed);
  references found by querying the 5 most similar ImageNet images
  per class; 25 frames per clip; PLUS 70k "augmented videos" made
  from ImageNet stills with random geometric distortion + luminance
  noise. Everything cropped to 384×216 (16:9). 10 epochs, batch 40
  frame pairs, AMSGrad lr 2e-4.
- **Two modes from one network:** reference = a colourized frame
  of the same video → robust colour *propagation*; reference = a
  different scene entirely → customizable, multimodal colour
  *style transfer* by simply swapping the reference. Prior video
  methods could not do the second at all.

## Measured results (paper's numbers)

- ImageNet 10k: best Top-5 **85.82%** / Top-1 **64.64%**
  classification accuracy (semantic meaningfulness) and lowest FID
  **4.02** vs the image-colorization methods compared — but slightly
  *less* colourful than Zhang et al. 2016's vivid method (which
  pays for vividness in artifacts / FID). Realism over saturation.
- Speed: **0.61 s/frame vs 90 s/frame** for the prior exemplar
  method (He et al. 2018, iterative Deep Analogy + MRF
  pre-alignment) — two orders of magnitude, from unifying
  correspondence + propagation in one jointly-trained network
  instead of a slow optimization pre-step.
- User studies (20 users): ranked 1st **50.66%** of the time vs
  per-frame automatic colorization methods on Videvo clips, and
  **79.67%** 1st vs colour-propagation methods (VPN, STN) on DAVIS.
  PSNR-vs-frame curve: optical-flow propagation starts highest and
  degrades fast; this method's curve stays flat — it propagates
  over a longer interval without decay.
- Ablations worth remembering: learned correspondence beats
  nearest-neighbour matching (NN warping is inaccurate → the
  output becomes a washed-out local average); remove the perceptual
  loss → output copies the reference slavishly, artifacts up;
  remove contextual → output stops resembling the reference;
  remove smoothness → colour not fully propagated across coherent
  regions.

## The limitation (stated by the paper itself, Figure 16)

**It cannot assure long-term temporal consistency.** On a long
sequence the train's colour gradually changes — red to blue and
back to red — as matching error accumulates. The reference-every-
frame design *reduces* accumulation error; it does not eliminate
it over long horizons, and later work (the hop, below) adds that
DeepExemplar generates discontinuous colour on fast motion /
changing texture. Any WuBu use must be scoped to SHORT spans —
which is exactly WuBu's native unit: a ≤10 s take.

## Took (mechanics only)

1. **Consult the reference at every frame, not just the first.**
   Propagation-only chains drift; re-anchoring every frame to the
   exemplar bounds the drift. WuBu analogue, general form: any
   per-frame process that chains its own output (colour, warp,
   grade) should re-anchor to the source still / source
   measurement per frame or per beat, not inherit blindly. This
   is the colour version of WuBu's word-grid discipline — the
   grid is re-read, not extrapolated.
2. **Confidence map as a first-class output.** The correspondence
   subnet doesn't just warp colour; it emits S, a per-pixel "how
   much do I trust this match" map, and the second stage behaves
   differently where S is low (fall back to learned/semantic
   colour + previous frame instead of the warped colour). A
   measured confidence that gates the fallback is the same shape
   as WuBu's QC gates: warp where confident, cut/fallback where
   not. For any C11 colour-prop: emit the confidence, don't bury
   it.
3. **Recolour rescue is real, and it is a POST step.** A grey or
   desaturated take keeps its luminance and motion; its colour
   lives in the plate it was generated from. The recipe that
   banked this node proved it in production (v1 "way too gray" →
   v2). Standing lesson reinforced: keep generation inputs in
   colour, apply the look in post — and when a take comes back
   grey anyway, it is recolourable, not dead.
4. **Short-span scoping is the honest use.** The paper's own
   failure is long-horizon drift (the red/blue train). WuBu's
   takes are ≤10 s — inside the regime where the PSNR curve is
   flat and user-study wins were measured. Do not propose this
   shape for whole-song colour propagation; per-take, per-plate
   is the unit.
5. **Fast motion is the known break.** Discontinuous colour on
   fast motion / irregular movement is the documented failure
   (named by the 2023 follow-up). In MV terms: the recolour
   rescue is safest on locked-off / slow takes; on fast-cut or
   fast-motion takes expect seams, and the cut itself can hide
   them (cut on the discontinuity, the standing BAD-WORD move
   applied to colour).
6. **One reference, two modes.** Same-scene reference =
   propagation; different-scene reference = whole-clip style
   transfer. For WuBu: one strong plate can impose a section's
   palette on footage shot/generated grey or off-palette — a
   section-look device that costs one still, not a re-fire.
7. **Realism beats vividness in judged quality.** The most
   colourful competitor lost on FID and user ranking. Palette
   discipline for MV grades: a plausible, reference-faithful
   palette outranks a saturated one — same shape as the MV-5
   colour gate (the RIGHT colours, blue shirt / red bicycle,
   beat loud colours).
8. **Unify the two steps; don't pipeline a slow matcher into a
   propagator.** 0.61 vs 90 s/frame came from joint training of
   correspondence + propagation. C11 translation: if colour-prop
   is ever built, the correspondence and the propagation share
   one pass over the features — the two-step shape from the hop
   notes (grid + warp) with shared state, not two tools chained
   by files.

## Adjudicated OUT / not adopted

- **The network itself (VGG19 features + GAN training) — not
  adopted.** GPU/training-bound; the blade route is the classical
  shape (dense correspondence + confidence + propagation with a
  temporal term), same honesty standard as the other SLERM
  cores. The portable parts are the design decisions above.
- **Whole-video / long-form colorization — out of scope by the
  paper's own limitation.** Per-take rescue only.
- **Greyscale-source assumption — noted.** The method expects a
  true luminance channel; WuBu's grey takes are desaturated
  colour, so L can be derived, but chroma leakage in a
  "grey-looking" take is a different input condition than the
  paper's — a rescue experiment must check that first.
- **No prompting craft, start/end-frame method, kinetic type, or
  looping method exists in this node** — it is a CV paper, not a
  creator. Nothing invented to fill those columns.

## Honest scope

- Read: the full paper text via the arXiv PDF (two-column OCR
  extraction — some equations garbled in extraction, all prose,
  tables, and numbers above were legible and cross-checked
  against the abstract page and two independent summaries found
  in search). No code was run; no implementation was inspected;
  speed/accuracy figures are the paper's, on its hardware and
  datasets.
- The follow-up's characterization of DeepExemplar's failure
  (discontinuous colour on fast motion) is the follow-up authors'
  claim, quoted as such, plus its Figure 1 comparison — not
  independently verified here.

## Kevin Bacon chain (guardrails applied)

- Solo-first: the paper studied alone before any hop.
- **Hop 3 from Deep Exemplar — Exemplar-based Video Colorization
  with Long-term Spatiotemporal Dependency (Chen et al., 2023),
  arXiv:2303.15081.** The direct follow-up: it names this node's
  two failure modes (colour fading, colour discontinuity on
  irregular movement / long horizons) and fixes them with a
  parallelized CNN-Transformer block + double-head non-local
  operation (long-term spatial dependency) and a **linkage
  subnet** that propagates motion information across adjacent
  frame *blocks* (long-term temporal dependency). Chain:
  anabology (forced jump, hop 1) → Deep Exemplar (hop 2) →
  Long-term Spatiotemporal (hop 3). **Chain cap reached — the
  next run must FORCE-JUMP to a new branch.** Full notes:
  notes/long-term-spatiotemporal-hop.md.
- Novelty+usability: grep-verified 2026-11-13 — not in
  SOURCES.md, LILYPAD_ROTATION.md, or BAN_LIST.md. Usable as:
  the block-linkage shape for colour continuity ACROSS takes /
  10 s beats (propagate across block boundaries, not just within
  a take), and the fast-motion caveat priced into any recolour
  rescue.
- BAN_LIST checked: it bans station story nodes/settings, not CV
  papers; neither this node nor the hop appears in it.
- Rejected hop candidates: He et al. 2018 "Deep exemplar-based
  colorization" (the image predecessor — backwards in time, and
  its 90 s/frame iterative shape is the thing this node replaced);
  DeepRemaster (Iizuka et al. 2019 — a sibling cited BY the
  follow-up, one step further from the node than the follow-up
  itself); Video Propagation Networks (already inside the paper's
  comparisons and the classical-propagation family is covered by
  the CASA/flow entries); Levin et al. 2004 scribble colorization
  (classical but interactive/scribble-based — no MV use).
- Blind random input: **"sun"** (Python `secrets.choice` from a
  generic noun pool, 80 words after whole-word filtering against
  BAN_LIST text and the used draws cradle / satellite / harbor /
  river / feather / sailboat / vessel / compass / ember). First
  draw accepted. Load-bearing in the banked form idea below.

## Banked form idea — THE SUN (blind draw: "sun")

Every world in the song has exactly one sun, and the sun is the
shot's colour exemplar. The take can be any world — night city,
desert, underwater glow — but one sun-disc (or its light source:
a lamp, a porthole, a headlight standing in for it) sits in
frame, and the whole frame's palette is graded FROM that disc:
when the sun is amber the world is amber; when it flips cold
blue at the bridge, the world follows. The cut hides in the sun
crossing the frame edge or dipping behind the horizon — the
world on the other side has a different sun, so a total palette
change reads as travel, not as a grade error. This is Deep
Exemplar staged as a visible device: the reference image the
colour propagates from is IN the frame, so the audience sees
the source of the colour. The sun never multiplies and never
leaves mid-beat; it is the palette's continuity object. Test as
a still-chain pair (same world, sun amber → sun blue, palette
following the disc) before any volley use. Sibling of THE
FEATHER / THE SAILBOAT (travelling continuity objects) — the sun
is the one that carries the *colour*.

## Creative-idea theme this run

**Colour as the continuity object** (today's visual angle;
previous runs: cradle shot, satellite orbit, harbor / locked-off
escalation, stem-split slots, Vogue pose-as-cut, through-line
device). One liftable idea noted for the MV visual-forms repo:
grade-from-the-exemplar as a slot device — pick the ONE object
in frame whose colour the whole shot's palette is derived from
(the sun disc, the CLIP's glow, the era logo), hold that object's
colour constant across the cut, and let everything else change.
Colour continuity then survives world-hopping because the
exemplar survives it. See mechanics 1, 3, and 6, and THE SUN
above.

## Follow-ups

- If a grey/desaturated take ever needs rescue in a live build,
  the experiment order is: (1) check the take's L channel is
  clean luminance; (2) scope to the single take, its own plate
  as exemplar; (3) eye-check fast-motion spans first — that is
  where this method breaks (paper Figure 16 + the hop's
  Figure 1).
- Next run: hop 3 node (Long-term Spatiotemporal Dependency) is
  the last of this chain; the run after must force-jump. The
  older queued branches (@slopAMPapp, @rearden_primus,
  @aidoga_lab, @MeanOrangeCat, @AibeginnerR8, the series
  lilypads, the Sloppies winners) remain available as jump
  targets.
