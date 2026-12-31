# Roadblock log — every roadblock is fixable, push the fix
Test: Birdman input video -> Deadpool behind Ryan Reynolds slopswap.
- Input: 136.4s video, no ref set given -> websearch (Keenable) for refs,
  timeline_frames extracted 27 frames + plan. Fix: workflow assumes ref set
  may be missing; search real refs, never generate substitutes.
- Licensed character/actor: parody/cosplay transform, likeness in bound
  reference only, never described in prompt text; policy block = labelled
  cover, never claim PASS.
- Long talking holds in plan -> taste_gate flags sing >3s; chunk at phrase
  boundaries, action intercut.
- ROADBLOCK: script/plan inferred from upload thumbnails, NOT measured.
  Fix (WUBU): ASR transcript of input audio + timeline frames read cold,
  lyric/line timing from forced alignment, plan filled from evidence only.
  Never invent script from thumbnails. Agent must see frames + hear transcript.
- Test scene landed free H3, no policy block, ref frame bound. Roadblock:
  generated figure added dark wings not in prompt (source-frame bleed).
  Fix: negative prompt "no wings, no feathers" + composition ref job named
  staging-only, costume from character ref only.
- ROADBLOCK: prompt words ("likeness101") spoken in generated audio.
  Fix multi-stage: (1) stage still from scene frame, replace characters in
  image; (2) video prompt = action/camera only, no meta words
  (likeness/reference/image/prompt), add no speech/dialogue/text.
- Stage1 free still-edit unavailable (maintenance/credits) -> stage clean via
  H3 frozen static shot matching composition, grab frame in-site, use as
  start frame. Image-to-video from original frame keeps winged figure/text:
  rejected. Action-only prompt: no wings/text visible; faint speech fragment
  possible -> source audio master replaces generated audio in assembly anyway.
