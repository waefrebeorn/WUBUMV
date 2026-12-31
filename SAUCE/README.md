# SAUCE — how WuBu works, written down

You are a local agent. This folder is how WuBu works, written down so
you can do the same work the same way. Do not skim. Find your task
below, read those files in order, then work. Plain language only: say
what happens, in words a person would actually use.

## Paths by task
Canonical entry order (same in README and START_HERE): START_HERE →
this file's path for your task → ONBOARDING (taste first) →
THE_WUBU_MV_PLAYBOOK → THE_SINGING_TAKE_GUIDE →
research/prompt-craft/PROMPT_CRAFT. The paths below are the task
order inside step 2, not a rival entry order.

**Making a music video from a song** (most common):
[18 Model Routing](18_MODEL_ROUTING.md) (pick where it runs first) →
[01 Doctrine](01_DOCTRINE.md) →
[15 Plates & Storyboards](15_PLATES_AND_STORYBOARDS.md) →
[02 Prompts](02_PROMPTS.md) → [06 Casting Law](06_CASTING_LAW.md) →
[03 QC](03_QC.md) → [17 QC Numbers](17_QC_NUMBERS.md) →
[24 Singing Gate](24_SINGING_GATE.md) →
[25 Syllable Sync](25_SYLLABLE_SYNC.md) (sync + time-morph gaps) →
[26 Time-Morph Other Scenes](26_TIME_MORPH_OTHER_SCENES.md) →
[27 Time-Morph Batch 2](27_TIME_MORPH_BATCH2.md) →
[28 Time-Morph Wave 2](28_TIME_MORPH_WAVE2.md) →
[29 Time-Morph Wave 3](29_TIME_MORPH_WAVE3.md) →
[30 Time-Morph Wave 4](30_TIME_MORPH_WAVE4.md) →
[31 Smooth Interp + Full MV](31_SMOOTH_INTERP_FULL_MV.md) →
[10 Worked Examples](10_WORKED_EXAMPLES.md)

**Slopswap bootleg / repairing an existing MV (free H3 route):**
[SLOPSWAP_BOOTLEG](SLOPSWAP_BOOTLEG.md) (route law, boards/plates, director tasks, H3 rendering, montage-over-worst, every clip once, kinetic no-double-burn) →
[15 Plates & Storyboards](15_PLATES_AND_STORYBOARDS.md) →
[51 Syllable Overlap Matrix](51_SYLLABLE_OVERLAP_MATRIX.md) →
[47 No Scene Reuse](47_NO_SCENE_REUSE_COVERAGE.md) →
[38 Hard Rule Rejected](38_HARD_RULE_REJECTED.md) → [52 Taste Gate](52_TASTE_GATE.md) → [53 Devil Advocate](53_DEVILS_ADVOCATE.md)

**Fixing a bad take or a face that drifted:**
[12 Decision Trees](12_DECISION_TREES.md) → [11 Before/After](11_BEFORE_AFTER.md)
→ [04 Autopsies](04_AUTOPSIES.md) → [03 QC](03_QC.md) →
[19 Contradiction Sweep](19_CONTRADICTION_SWEEP.md) (when rules conflict) →
[20 Lipsync Warp](20_LIPSYNC_WARP.md) → [21 Testbed Results](21_TESTBED_RESULTS.md)
(every old MV measured) → [22 Research Lipsync](22_RESEARCH_LIPSYNC.md) →
[23 Research Wave 2](23_RESEARCH_WAVE2.md) →
[24 Singing Gate](24_SINGING_GATE.md) →
[25 Syllable Sync](25_SYLLABLE_SYNC.md) →
[26 Time-Morph Other Scenes](26_TIME_MORPH_OTHER_SCENES.md) →
[27 Time-Morph Batch 2](27_TIME_MORPH_BATCH2.md) →
[28 Time-Morph Wave 2](28_TIME_MORPH_WAVE2.md) →
[29 Time-Morph Wave 3](29_TIME_MORPH_WAVE3.md) →
[30 Time-Morph Wave 4](30_TIME_MORPH_WAVE4.md) →
[31 Smooth Interp + Full MV](31_SMOOTH_INTERP_FULL_MV.md)

**Writing a show / episode / story:**
[05 Synthesis Index](05_SYNTHESIS_INDEX.md) → [06 Casting Law](06_CASTING_LAW.md)
→ [13 Per-MV Lessons](13_PER_MV_LESSONS.md)

**Engine / wuBu3D / C11 code:**
[08 Engine & wuBu3D](08_ENGINE_WUBU3D.md) → [01 Doctrine](01_DOCTRINE.md)

**Posting / distribution / delivery:**
[07 Distribution](07_DISTRIBUTION.md) → [03 QC](03_QC.md)

**Restarting background machinery:**
[09 Restart Playbook](09_RESTART_PLAYBOOK.md) — only on explicit user order.

**Why the docs are shaped this way:**
[16 Walk-in Audit](16_WALKIN_AUDIT.md) (what a fresh agent could not
do from these docs, and what was fixed).

**New here, read everything:** 01 → 02 → 03 → 04 → 05 → 06 → 07 →
08 → 09 → 10 → 11 → 12 → 13 → [14 Timeline](14_TIMELINE.md) (when each
rule was set; newer beats older) → 15 → 16 → 17 → 18 → 19 →
20 → 21 → 22 → 23 → 24 → [25 Syllable Sync](25_SYLLABLE_SYNC.md) → [26 Time-Morph Other Scenes](26_TIME_MORPH_OTHER_SCENES.md) → [27 Time-Morph Batch 2](27_TIME_MORPH_BATCH2.md) → [28 Time-Morph Wave 2](28_TIME_MORPH_WAVE2.md) → [29 Time-Morph Wave 3](29_TIME_MORPH_WAVE3.md) → [30 Time-Morph Wave 4](30_TIME_MORPH_WAVE4.md) → [31 Smooth Interp + Full MV](31_SMOOTH_INTERP_FULL_MV.md).

## The short version
The lyrics are the script: show what the line says when it plays.
Likeness comes from the reference images, never from describing the
person in text. Singing and action are separate takes; cutting between
them fixes weak parts of each. Something happens every 3 seconds.
Singing sync is per syllable AND per phoneme with forced-alignment anchors (25/36/38), applied to EVERY singing scene in the video with an all-scene verdict table — no partial-scene shipping, no checking only the first scenes (37, tool tools/c11/fix_whole_mv.py, strict by default); HARD RULE: not synced proper = REJECTED, mouth INCONCLUSIVE = REJECTED, rejected scenes stay at master timing and are never substituted (38); dead time is time-morphed, never
jump-cut, faded, ghosted, or frozen (25/26/27/28/29/30), and no take is called
lip-synced on an envelope number alone (24/25). Rendering motion-
interpolates between adjacent real frames for smoothness and a full
MV is assembled whole, not delivered as tiny clips (31) — interpolation
never repairs a jump cut. Rejected renders
(.REJECTED.mp4) are inspection only, never deliverable (26/27/28/29/30). Finish the whole
thing, push it, check it landed on the remote, and report plainly. Work that only exists on this machine might as well
not exist. Exception: a swarm/coordinator assignment that says do
not push — leave the working tree for the coordinator; that beats
the push rule for that assignment only.

## Routing and which rule wins (audit fix 2026-12-23)
Newest wins: the newest dated rule wins; inside SAUCE the
higher-numbered file wins over a lower one, and SAUCE rules win over
older playbooks and onboarding docs where they conflict. A dated run
log (26/27/28/29/30) records what happened then; a later file's method
supersedes its method claims, not its measurements. Real-person likeness: image only, never described in
text. Invented character: canon text plus references. Show the lyric
exactly for likeness/coal-mine songs; suggest without illustrating for
montage and graphics. Machines: this CPU machine does intake, QC, and
assembly; the workstation GPU does local generation; the cloud runs
the hosted generator, Slopcannon, and Muse tools. If the cloud
refuses, split the prompt in half once to find the trigger, cover the
slot, or route it local. Detail: [16 Walk-in Audit](16_WALKIN_AUDIT.md),
[18 Model Routing](18_MODEL_ROUTING.md),
[19 Contradiction Sweep](19_CONTRADICTION_SWEEP.md).
