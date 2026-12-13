# Sauce round 6 — FLUX.2 klein, and the synthesis made current

Written 2026-12-11. A short round: the last named item in the
ledger's ring 4, plus the repo fix that mattered more — the
synthesis is now distilled through the final registered source.

## 1. FLUX.2 klein (docs.comfy.org tutorial + the guide ecosystem)

FLUX.2's small branch: one compact model doing text-to-image and
image editing, built for interactive speed.

- **Two sizes, two licences — the fact that decides the rung.**
  Klein 4B is Apache 2.0 (commercial use allowed); Klein 9B is
  gated under the FLUX Non-Commercial License. For a network
  that ships, the 4B is the usable one, and the 9B's extra
  quality is licensed away. (Recorded as a fact of the model
  cards, the way the house records rights facts.)
- **Files and cost (4B):** fp8 checkpoint ~8.4 GB VRAM distilled;
  Qwen3-4B text encoder; FLUX.2 VAE. Distilled runs 4 steps at
  CFG 1 in about a second on a 5090; base runs 20 steps at CFG 5
  (~17 s). Sampler euler with the Flux2Scheduler.
- **Editing mechanics:** each reference image goes through VAE
  Encode into a ReferenceLatent; the prompt describes only the
  change and what must stay ("put the mug from image 2 on the
  table in image 1, keep the lighting and camera angle of image
  1"); keep the output resolution close to the input so the
  model isn't inventing detail; run a few seeds and keep the
  most faithful. Multi-reference work is reliable at 2 images,
  workable at 3–4 with clear prompt guidance; the 9B handles
  multi-image better than the 4B.
- **Where it lands in our craft:** the named uses are character
  turnarounds, pose+identity combinations, and iterative edits —
  the sheet-building and plate-editing rungs of the identity
  ladder (§5.16–5.17 of the playbook), at a speed that makes it
  the draft/edit tool rather than the final stills tool. Its
  known limits, from the model card: prompt following depends
  heavily on prompting style, and text rendered inside images
  may be inaccurate — the wordmark rule (never trust generated
  text) already covers that here.

## 2. The synthesis is current

`research/AGGREGATE_LEARNING_SYNTHESIS.md` gained §68–73,
distilling SOURCES #655–#664: the premise gag and the looping
end card (#655), the matched pair relocated to the face and the
soft ending (#656), injury as the visible score and attribution
by cast and grammar (#657), the provenance ranking — author mark,
brand bug, tool bug (#658), the second-checkpoint rule for
measurement tools (#659–#661), and the audit's own lesson:
studied is not banked (#659–#664). The header and footer now
agree with the registry: distillation current through #664.
