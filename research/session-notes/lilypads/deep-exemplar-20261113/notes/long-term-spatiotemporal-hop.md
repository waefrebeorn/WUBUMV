# Hop notes — Exemplar-based Video Colorization with Long-term Spatiotemporal Dependency (hop 3 from Deep Exemplar)

Banked 2026-11-13 from the Deep Exemplar study (Kevin Bacon hop 3,
same family — the direct follow-up paper). **Chain cap reached:
anabology (hop 1, forced jump) → Deep Exemplar (hop 2) →
Long-term Spatiotemporal (hop 3). The next run after this hop is
studied must FORCE-JUMP to a new branch.**

## Why this node

It is the follow-up that fixes the studied node's stated
failures. Deep Exemplar's own limitation figure admits long-term
temporal inconsistency (the train drifting red → blue → red);
Chen et al. open by naming the family-wide version: recent
methods "perform well in still scenes or scenes with regular
movement" but fail in moving scenes — colour fading, colour
discontinuity, artifacts — from weak long-term dependency
modelling, spatial and temporal. Their Figure 1 shows
DeepExemplar generating discontinuous colour on a dancer's
irregular movement where DeepRemaster fades instead.

## What it is

- **Exemplar-based Video Colorization with Long-term
  Spatiotemporal Dependency** — Siqi Chen, Xueming Li, Xianlin
  Zhang, Mingdao Wang, Yu Zhang, Jiatong Han, Yue Zhang.
  arXiv:2303.15081 (submitted 27 Mar 2023); preprint submitted to
  Elsevier (Neurocomputing family per the manuscript header).
- Three components: the inherited correspondence subnet +
  colorization subnet shape, plus —
  - **Parallelized CNN-Transformer block + double-head non-local
    operation** in the correspondence subnet: long-term *spatial*
    dependency (a frame region can draw colour evidence from far
    across the frame, not just its local match), with local
    texture/structure features kept in parallel.
  - **Linkage subnet** (the novel piece): propagates motion
    information *across adjacent frame blocks*, maintaining
    temporal continuity over horizons longer than one block —
    the direct answer to Deep Exemplar's accumulation drift.
- Claimed result: outperforms recent state-of-the-art methods
  quantitatively and qualitatively; "more colorful, realistic
  and stabilized results, especially for scenes where objects
  change greatly and irregularly." Known cost, stated in the
  manuscript: model computational complexity limits it.

## Use for WuBu

- **Block-linkage is the cross-beat shape.** WuBu's unit problem
  is not one long video but a chain of ≤10 s takes: colour
  continuity must survive the CUT between blocks. A linkage
  mechanism that hands motion/colour state across a block
  boundary is the formal version of last-frame → first-frame
  chaining applied to palette: carry the colour state over the
  seam instead of re-deriving it per take.
- **Fast/irregular motion is priced in.** Both papers agree the
  failure lives there; the follow-up exists because montage-
  dense, irregular movement is exactly where the simple method
  breaks — and montage density is WuBu's standing rule. Any
  recolour tooling evaluation should test on the fastest take
  available, not the easiest.
- **Colour fading is the other named failure** (DeepRemaster in
  their comparison): a rescue that desaturates as it propagates
  is a fail for MV use even if it is temporally smooth — the
  check is saturation-at-end vs saturation-at-start, measurable
  in C11 from frame chroma means.

## Chain state

pixhell → … (cap) → anabology (forced jump, hop 1) → Deep
Exemplar (hop 2) → Long-term Spatiotemporal Dependency (hop 3).
**Cap reached. Next-next run must FORCE-JUMP.**

## Rejected hop candidates (this run)

- He et al. 2018, Deep exemplar-based colorization (image
  predecessor) — backwards; its slow iterative alignment is what
  the studied node replaced.
- DeepRemaster (Iizuka et al. 2019) — sibling cited by the
  follow-up; one step further from the node than the follow-up
  itself, and its named failure (fading) is captured in this
  hop's notes.
- Video Propagation Networks (Jampani et al. 2017) — already a
  compared baseline inside the studied paper; classical
  propagation is covered by existing SOURCES entries.
