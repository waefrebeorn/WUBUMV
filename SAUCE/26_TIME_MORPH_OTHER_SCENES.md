# Time-morph on other scenes — run log + lessons (2026-12-24)

Pipeline: tools/c11/syllable_sync.py (SAUCE/25), time-morph only.
Swarm: 3 parallel workers (MV-15, MV-24 other, MV-17/19/20) +
Agentastic code review + Keenable research (forced alignment word
timings ~100-250ms class; SyncNet LSE-C/D is the evaluation bar,
ROI frame-diff is not).

## Delivered (exit 0, BAD 0/0, contact sheets viewed, singing)
- MV-15 s04 18.48-25.04: 11/11 words (canonical song-words,
  disclosed typo fixes), 14 syllables, speeds 35-257%, 1 gap
  morph-borrow. Mouth INCONCLUSIVE (corr 0.14->0.22).
- MV-24 S07 63.52-69.52: 16/16 (disclosed ASR label corrections
  Joker->Jelqer, and->He positional), 19 syllables, 60-267%,
  0 gaps. Peak err median 76->26ms; corr lag NOT near 0, does
  not confirm sync. Passed only after tail-floor fix below.
- MV-17 S09 33.72-38.34: 12/12 ASR both sides, 16 syllables,
  37-171%, tail morph-fast. Corr 0.35->0.34 lag +458ms: usable
  signal, lag not near 0, no measured-sync claim.
- MV-19 S03 8.60-12.82: 9/9, 10 syllables, 67-178%, tail
  morph-borrow 200%. INCONCLUSIVE (corr 0.19->0.24).

## Refused / flawed (kept, renamed, NOT deliverable)
- MV-24 S12: BAD-SYLLABLE 1 (sights 300.1%) + BAD-GAP 1
  (sights-end 749.6%: 0.50s take pause, 0 song gap, borrow from
  short previous syllable cannot cover). Violent fast-forward.
- MV-15 s08: BAD-SYLLABLE 1 (held "the": take 0.18s vs song
  0.72s, easing floor 16%). First syllable: no previous to
  borrow from, planner has no lead-in fix.
- MV-20 S09: exit 0 but song ASR misheard "on"->"long", dropped
  "the floor"; sung tail classified as gap morph-fast 200%.
  BAD 0 hides it — word list eyeball is mandatory.
- Also refused in scan: MV-20 S03 (10s take vs 5.8s span, BAD
  4/3), MV-19 S05 (align 78%), MV-15 s11 (align 58%, BAD 1).

## Lessons -> code fixes (this commit, syllable_sync.py + tests)
1. Tail floor invented dead footage: max(tail*2, 0.5) forced a
   0.5s tail gap at song tail=0, borrow pushed MV-24 S07 "land"
   133% -> 441% peak + BAD-GAP. Floor deleted; S07 passes.
2. REFUSE still rendered deliverable-looking mp4 (hit 5x).
   Refused renders now write <name>.REFUSED.mp4, inspection only.
3. --song-words crashed on project dict {duration,segments,
   words}; loader accepts dict or bare list. Canonical spellings
   still carry typos (undread/openning/groupchat) — eyeball.
4. norm() stripped to [a-z]: non-Latin words all became "" and
   exact-matched; digits vanished ("200" empty). Unicode alnum
   kept; empty never exact-matches.
5. No matched words crashed IndexError; now clean REFUSE exit 4.
   Alignment denominator counts extra take words too.
6. ROI unvalidated (reversed/degenerate -> NaN), roi-end
   unvalidated, stale mouth_frames poisoned reruns. All fixed.
7. Verification "usable" fired on corr>=0.3 alone at -458ms lag;
   NaN corr could pass. Now: usable requires after-lag within
   2 frames of 0, else explicit does-not-confirm verdict.

## Open gaps (next hill-climb)
[Wave-4 audit pointer: sub-span selection and borrow-next landed in
27/28, neighbour-stretch in 29 — the borrow and 10s-take gaps below
are partly closed there. Easing-peak policy, hold<=0.5s, ASR
hallucination, and mouth verification remain open as written.]
- Borrow only from previous syllable: long take pause after a
  short syllable (S12) or held first syllable (MV-15 s08) has no
  in-band morph. Spread-borrow / lead-in borrow unbuilt.
- Song-segment ASR in isolation hallucinates/drops words
  (MV-15 s08/s11, MV-20 S09). Canonical --song-words effectively
  mandatory; forced alignment against known lyrics is the fix.
- Easing peaks >300% are warn-only (MV-15 s04 "it" 368% passed).
  BAD check is secant-only; decide band policy honestly.
- Hold <=0.5s still allowed when no dead footage (freeze) —
  strict time-morph-only reading says refuse; not yet changed.
- Mouth verification inconclusive on most scenes (small/dark/
  bearded/profile/zoom). SyncNet-style mouth crop + LSE is the
  real bar; ROI motion can falsify, rarely confirm.
- 10s takes vs ~5s song spans mostly refuse: pick takes whose
  duration approximates the span, or plan sub-span selection.
- --mouth-roi-end linear interpolation misses front-loaded zooms
  (MV-15); wide ROI leaks eyes/hair motion into verification.
