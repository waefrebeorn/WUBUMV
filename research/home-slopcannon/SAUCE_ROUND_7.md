# Sauce round 7 — motion transfer, the turnaround machine, and the sheet that works

Written 2026-12-11. The ledger's ring 4, finished: the remaining
catalog items chased down, plus a full-repo catalog
(`CATALOG.md` at the root).

## 1. Wan Animate + InfiniteTalk — the performance route

The gap in the home cannon was motion: everything in the
blueprint generates movement from text or a still. The Wan
family covers the other direction — **performance transfer**:

- **Wan2.2 Animate** takes a character image and a driver video
  and puts the character into the performance: motion and
  expression transfer, or outright character replacement in an
  existing clip (SAM 3 masking, a relight LoRA to blend the swap,
  FP8 for quality, GGUF Q4 for low VRAM; UNI3C borrows the
  camera motion from a reference clip too).
- **Wan2.1 InfiniteTalk** is the audio-driven half: a person
  from an image or video, talking or singing, over long
  sequences — the authors report growing colour shift beyond
  about a minute on image input — and it pairs with Animate to
  strengthen lip sync on swapped performances.
- For the remake lane this is the missing machine: film the
  scene with anyone (or take the original's motion), then put
  the cast member in. The performance — timing, gesture, camera —
  is inherited instead of hoped for in a prompt. SCAIL-2 sits in
  the same slot (character replacement) as an alternative.

## 2. The turnaround machine (Qwen-Image-Edit-2511 + 3D Camera)

The official ComfyUI template "Generate Multiple Angles with 3D
Camera Node" is the character-sheet workflow from
CHARACTER_SHEETS_AND_PLATES.md, mechanised:

- Qwen-Image-Edit-2511 (int8_convrot, 19 GB) + fal's
  Multiple-Angles LoRA (281 MB); ~31 GB all-in, ComfyUI ≥ 0.40,
  comfortable on 24 GB.
- The Compose Camera Angle Prompt node shows a 3D viewport with
  your image on the cube's front face; you drag the camera and
  it writes the exact phrase the LoRA understands — 8 horizontal
  positions (front → front-left), 4 elevations, 3 shot sizes;
  horizontal 0–360°, vertical −30–60°. No hand-typed angle
  prose, no mirror trap (the image on the cube face makes left
  and right obvious).
- Turbo mode (default): 4 steps, CFG 1, Lightning LoRA. Off:
  40 steps, CFG 4 for the keeper pass. The 2511 base also brings
  its own gains: less edit drift, better character consistency,
  and high-fidelity multi-person fusion for group plates.

## 3. The sheet that works — LTX Ingredients IC-LoRA

A correction-grade finding for our own record. Our standing
rule (from MV-33, hosted generator) is that panel-sheet
conditioning failed 0-for-4 and the default likeness input is
separate angle images. That remains true *for models that
weren't trained on sheets*. Lightricks' **Ingredients IC-LoRA**
(LTX-2.3) is trained on exactly one composite reference sheet,
and its card is a spec:

- One image, black background, **no text**; one clean panel per
  element; characters get a face close-up plus a body turnaround
  (front, three-quarter, side, back); props get product-style
  renders; the location gets one clean panel. Bigger panels
  carry over better.
- Two-part prompt: `Reference sheet: <panels>` then
  `Generated video: <action>`.
- Trained at 768×448, 121 frames, 24 fps — other resolutions or
  much longer clips are out of distribution, and it only
  reproduces elements that are on the sheet.
- The sheet is fed as a static video; the LoRA is 1.22 GB on the
  fp8 distilled 22B.

So the rule refines to: **a panel sheet works when the model was
trained on panel sheets, built to that model's spec** — which
also explains the H3 R2V finding from round 4 (sheets work with
Picture labels and panel-pointing). Three sheet regimes now
stand in the record, each with its own conditions: hosted
generator (failed), H3 R2V (labelled panels), LTX Ingredients
(trained sheet, exact spec).

## 4. The census (Open Source Higgsfield list)

The community index of the ComfyUI #OpenSourceHiggsfield
challenge: **138 projects** (129 challenge entries + 9 older),
16 prize winners, licences counted (MIT 81, Apache-2.0 24,
GPL-3.0 15, AGPL-3.0 9, none 9), with machine-readable data
(`data/projects.json`). Two of our studied pipelines (LSDub,
OneShot MV) are entries. The census is the map of the local
ecosystem the home cannon draws from; the entries we have not
studied are catalogued there, not lost.

## 5. Not located, stated plainly

- **ComfyUI-call-sheet (Krea 2 shot builder)**: did not surface
  under that name in the hub or search; left as a named gap.
- **SteamTrain workflow**: the cited Civitai ID resolves to an
  unrelated workflow; no correct ID found (unchanged).
- **tv.slop.cc**: HTTP 451 on every route (unchanged; substance
  covered by the Batch 2 notes).

## 6. What this round changed

- Playbook §5: the panel-sheet rule gains its qualification
  (three sheet regimes); §5.16 gains the performance-transfer
  route (Wan Animate + InfiniteTalk) and the turnaround machine
  (Qwen 2511 + 3D Camera template).
- `CHARACTER_SHEETS_AND_PLATES.md` gains the template as the
  mechanised turnaround workflow.
- Root `CATALOG.md`: the whole repo, counted.
- Ledger ring 4 is now closed except the three stated gaps.
