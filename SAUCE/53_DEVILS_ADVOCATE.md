# Devil's advocate — tools vs every MV's weaknesses
Weakness -> tool assumption -> fix:
- MV-2 1/27, MV-4 8/29, MV-5 3/29, MV-16 7/28, MV-17 8/32, MV-18 15/34,
  MV-19 18/36, MV-23 11/24, MV-25 10/16, MV-22 19/22 (3 impossible), MV-24 6/6.
  Assumption "warp fixes all" FALSE. Gate stays hard, rejects labelled,
  coverage wordless unique, never PASS by substitution.
- MV-6 v1-v10: montage over best lipsync, worst talkies left, kinetic lost/
  double-burned, underwater minterpolate mush, real human hands, reuse
  chorus1=chorus2, beginning lyric ignored, bland first half vs topical second.
  Fixes in code: taste_gate (talky>3s, bland event, dance-machine 3x),
  duplicate_audit C11, smoothness_gate, kinetic_ass (montage windows only),
  scene_inventory (each once), bootleg walkway SAUCE/SLOPSWAP_BOOTLEG+52.
- Tool assumptions audited:
  duplicate_audit dhash<=6 may miss same-type reuse (viewer-level) -> taste_gate
  same-type rule + human contact-sheet check required, audit is floor not proof.
  smoothness_gate freeze_frac at 10fps dhash<=2 overcounts slow scenes ->
  report longest_hold as primary, frac as warning; calibrate per project.
  taste_gate plan-only -> must also run smoothness/duplicate on rendered file.
  kinetic_ass even word split -> use lyric timeline word timings when available,
  never double-burn baked kinetic.
  overlap_matrix 150ms gate -> phoneme endpoint both sides, mouth inconclusive
  labelled, green span alone does not prove joined cut; re-measure whole.
- Strengths to keep: forced alignment splice, time-morph only, thirds,
  every clip once, lyric-as-script, likeness in ref only, free H3 route,
  one visible pipeline, honest counts, push+verify remote.
- timeline_frames: fixed-fps frames miss beat boundaries -> extract at phrase/
  silence boundaries from ASR/lyric timeline, fps only first pass; plan.csv
  type/event are TODO placeholders, agent must read each frame and fill
  sing|action + named event before taste_gate/generation. Tool is workflow
  scaffold, not understanding by itself.
