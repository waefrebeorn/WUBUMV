# Hop notes — Deep Exemplar-based video colorization (hop 2 from @anabology)

Banked 2026-11-12 from the @anabology study (Kevin Bacon hop 2,
category cross: creator → CV research / tooling).

## Why this node

It is the tool inside step 11 of the "Escape Velocity" recipe: the
grey Seedance clips were recoloured with exemplar-based video
colorization (Deep Exemplar, CVPR 2019), using each shot's own
Midjourney image as the colour exemplar. The recipe *depended* on it
for the v1 → v2 rescue ("way too.. gray … loses the Midjourney
magic"). Not in SOURCES.md, LILYPAD_ROTATION.md, or BAN_LIST.md
(grep-verified 2026-11-12).

## What it is

- **Deep Exemplar-based Video Colorization** — Bo Zhang, Mingming He,
  Jing Liao, Pedro V. Sander, Lu Yuan, Amine Bermak, Dong Chen.
  CVPR 2019, pp. 8052–8061. arXiv:1906.09909.
  Project page: https://vgl.ict.usc.edu/Publications/2019/Deep%20Exemplar-based%20Video%20Colorization.pdf
- First end-to-end network for exemplar-based video colorization.
  Two subnets in a recurrent framework:
  - **Correspondence subnet:** finds dense semantic correspondences
    between the frame and the reference image in deep-feature space,
    produces a warped colour + confidence map.
  - **Colorization subnet:** predicts the frame's colour from the
    warped colour + confidence map + the last colorized frame.
  - Losses: perceptual + contextual + smoothness + adversarial +
    temporal consistency, jointly optimized.
- Key property: the reference image guides the colour of *every*
  frame (not just the first), which reduces accumulation error vs
  propagate-from-first-frame methods. When no proper match exists,
  it predicts natural colours from learned semantics.
- Results quoted: highest Top-5 (85.82%) / Top-1 (64.64%)
  classification accuracy and lowest FID (4.02) on ImageNet 10k vs
  the image-colorization methods compared; later work notes it can
  generate discontinuous colour on fast motion / changing texture
  (Chen et al., long-term spatiotemporal follow-up).

## Use for WuBu

- **Recolour rescue:** a grey/desaturated take is recolourable from
  its own reference still (the plate it was generated from). A take
  is not dead for being grey — the colour lives in the still.
- **The classical shape:** correspondence + propagation is the same
  two-step shape as the snapper's grid + warp, and as optical-flow
  colour propagation generally. Any C11 colour-prop work starts
  from this shape (dense correspondence in feature space, then
  propagate with a temporal-consistency term).
- **Post, not generation:** corroborates the recipe's lesson — keep
  generation inputs in colour, apply the look in post.

## Chain state

pixhell → … (cap) → anabology (forced jump, hop 1) → Deep Exemplar
(hop 2). Next run is hop 3 from Deep Exemplar, then forced jump.

## Rejected hop candidates (this run)

- @zealcaiden / @eudaemonea (aimv.gg "Up next") — same category,
  creator → creator; hop 2 must cross category.
- obie/slopcore — already SOURCES.md #66 (recycling).
- @donaldjewkes / @other__reality — same category (the spark).
- Grounding DINO — in the stack, but a general detector; less
  distinctive than the colourization rescue the recipe depended on.
