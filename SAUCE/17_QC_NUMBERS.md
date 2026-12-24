# 17 — QC numbers (2026-12-23; lipsync section measured 2026-12-24)
Numbers gathered from this repo's SAUCE, episode briefs, and ledgers.
OBSERVED means seen on shipped masters; it is not a pass/fail line.
UNKNOWN means the repo has no number. Do not invent one — measure it
and record the result in GATE_LOG.
Confidence labels, used honestly below: MEASURED = read off real
takes/masters in this repo; INHERITED-UNVALIDATED = a working line
taken from another kit that our own measurements have not confirmed
as a pass/fail threshold; UNKNOWN = no number exists yet. A median
of old takes is a description of those takes, never a target.

## Shows (new-era, 6x10s)
- Episode: 6 units x 10.000s = 60.000s; 240 frames/unit, 1440 total, 24fps,
  1280x720 16:9 (episode BRIEF/COMPLETION files). Conform mixed native sizes
  (e.g. 1248x704, 1152x768) to 1280x720 at assembly; native AAC 24kHz -> 48kHz.
- Fail once, then ship: 1 first take plus at most 1 refire per unit.
  No third takes. Only lines/events the BRIEF names as exempt from
  the cap may justify the refire on their own.
- Dialogue budget (template v9, supersedes F-25 cap): ~30-45 words per 10s
  dialogue unit, narration up to ~45; second speaker does not reduce budget.
  F-25 (1 speaker, 14-17 words, hard cap 20) survives only as a note
  about what one take can carry.
  Factory reference: ~200 wpm dialogue, 268-280 wpm narration (template §7).
- Mouth Test when the script locks (VERDICT_LEDGER msg 1294): read
  every line aloud the way a person in that room would say it. A line
  that sounds like a wise saying fails, unless the character is a
  proverb character.
- The score/counter moves in every unit where the bible requires it.
  Examples: PETALS tally moves 6 times per episode; the FACE feature
  is used again in >=4 of 6 units; TABLE has exactly 1 vocal sound
  per episode and 0 spoken words.
- Transcription check: two checkers, large-v3(-turbo) is the
  authority, the second settles disagreements. Checking one take
  never clears a whole master; a human ear must listen too. Word-
  accuracy pass threshold: UNKNOWN (exempt lines must land in full;
  the rest are counted and disclosed).

## Music videos (SAUCE/02, /10, /15)
- Scene <=8s; scene count ~= duration/8 (187s -> 24 slots). Volleys <=6,
  hook first. Event every ~3s; 1.5-2.5 events/scene; first 3s dense.
- Face under 40% of the frame in action takes; face large in a
  singing medium close-up. The two cases are different; that split
  resolves the old contradiction — see 19.
- Singing: line quoted twice; word budget words ≤ 2.5 × vocal-window seconds (the seconds actually sung, not take duration; an 8s clip with business margins typically holds 8–15 words because its window is ~3–6s); lips close at line end; frame 0 mid-performance; one singer/prompt.
- References attached per scene: identity sheets + 1 composition +
  max 2 guests. State one job per reference ("[Image1] only for his
  face").
- Audio measure first: duration/BPM from audio (stated BPM is a claim);
  RMS energy windows 2s/5s; beat=60/BPM, bar=4 beats; cuts on bar lines.
- How open the mouth is tells you if he is singing. Comparing whole
  frames does not (MV-2). Numeric mouth-openness threshold: UNKNOWN
  in repo — record the values you measure. The 2026-12-24 testbed
  (SAUCE/21) measured audio-envelope sync only; it produced no
  mouth-openness number and does not fill this gap.
- Likeness: exact, or the take fails. Check face shape, eye spacing,
  nose, facial hair, hair outline, age, beautification, and whether
  he has turned into a generic type. Numeric similarity threshold:
  UNKNOWN — the test is putting the take beside the boards and
  comparing them fresh (SAUCE/03). The sync testbed says nothing
  about likeness either; do not let a sync number stand in for it.
- UNC's hoodie reads exactly "~ WuBu ~" in yellow/gold. If it drifts,
  generate once more; if it drifts again, the take does not ship.

## Lipsync sync numbers — MEASURED on old takes (SAUCE/21, 2026-12-24)
Method in one line: one take per project vs its smallest verified HF
master, take_sync --envelope; full table and limits in SAUCE/21,
warp workflow in SAUCE/20. These replace any earlier proposed or
assumed sync thresholds in SAUCE — where an older number disagrees
with this section, this section and SAUCE/21 win.

What was actually measured (36 projects):
- 33 measured; 3 NO-MEDIA (MV-1, MV-37, MV-38 — no verified
  master+take pair, so no number, not a zero).
- Verdicts on raw takes: GROWING DRIFT 21, FIXED OFFSET 11,
  IN SYNC 1 (only MV-9, and that read was low confidence).
- Median |lag| 632 ms, median |drift| 168 ms across the 33.
  Read this correctly: lag here is mostly placement — s01 takes
  rarely start aligned to master 0, intro/vocal-entry offset
  dominates. 632 ms is NOT "how late the mouth is" and NOT a pass
  line; it says an unplaced raw take is normally ~0.6 s from where
  the master wants it, so place/shift first, judge sync second.
- Only 3 of 33 raw takes had |lag| <= 80 ms, 12 of 33 had
  |drift| <= 80 ms, and 1 of 33 had both. Drift is the cleaner
  lipsync signal of the two; lag without a known song-start is
  mostly bookkeeping.

The 80 ms line, honestly labelled:
- IN SYNC = |lag| <= 80 ms and |drift| <= 80 ms, window trusted at
  correlation >= 0.35: INHERITED-UNVALIDATED. Both numbers come
  from the Slop Cannon kit's take-sound-sync (a healthy take there
  reads 0 or about +21 ms); take_sync implements them, but our
  testbed did not validate 80 ms as the point where a viewer stops
  noticing — it only shows old raw takes almost never met it.
  Keep using it as the tool's verdict line and reporting line;
  do not cite it as a measured perceptual threshold. Validating
  or replacing it needs takes with known placement judged by eye
  and ear, which we do not have yet.
- Same status for the warp speed band 25%-300% per syllable
  (SAUCE/20): fixture-derived, not take-validated. Measured on
  fixtures: realistic 50%-200% syllables peaked 37%-257% with
  easing and were fine; keep secants inside ~35%-250% when
  neighbouring syllables differ wildly, BAD-SYLLABLE outside the
  band means cut away, never widen the band to force a fit.

Retime results (what fixing actually bought):
- Of 32 measured takes not IN SYNC, 15 were retimed through
  syl_warp anchors and re-measured; 17 were NOT-FIXABLE-AMBIGUOUS
  and were left alone. That ratio is the honest expectation:
  about half of old takes cannot be responsibly warped from
  envelope anchors alone.
- After retime: IN SYNC 3 of 15; |lag| <= 80 ms on 7 of 15;
  median |lag| 299 ms, median |drift| 94 ms (computed from the
  SAUCE/21 table). Improvement is real but partial — a retime is
  not a guarantee, and several takes got worse or flipped sign
  (e.g. MV-31 +1160 -> -1582 ms), the signature of a beat alias
  baked into the anchors. If the after-number is worse, revert;
  do not warp again on the same anchors.
- Circularity warning: retime anchors came from the same windows
  used to re-measure, so the after-numbers prove the warp
  machinery moves timing where told, not that the result is
  independently in sync. An independent check (mouth-openness
  anchors, eye/ear on the cut) is required before claiming sync.

Confidence, honestly:
- High confidence 8 of 33, low 25 of 33. Low means the envelope
  lag may be off by one beat (beat-periodic music aliases);
  treat it as a proposal to verify, never as truth, and never
  warp on it unverified. Non-s01 takes located by --find-start
  read correlation 0.30-0.49: location itself is a proposal.
- High confidence is not a fix guarantee: of 6 high-confidence
  retimes only 1 landed IN SYNC (MV-32, +55/-68 ms); others kept
  a fixed offset or flipped sign. High-confidence medians were
  |lag| 963 ms / |drift| 145 ms vs low-confidence 460 / 193 ms —
  confidence tracks measurement ambiguity, not how good the take
  is. Report verdict + lag + drift + confidence together, always;
  a lag quoted without its confidence is not a QC number.

Still UNKNOWN after the testbed (it measured none of these):
word-accuracy pass threshold, mouth-openness threshold, likeness
similarity threshold, formal LUFS target. They stay UNKNOWN
above/below until measured on their own terms.

## Audio/delivery (observed on network masters, EPISODE_LEDGER)
- True peak: shipped as-is when under -1dB. Loud directed sound
  effects/static were brought down with ONE fixed -2dB reduction
  (ledger C-3/C-4/C-6, N-26 pattern).
- Integrated loudness OBSERVED -15.6 to -17.0 LUFS on accepted masters.
  Formal LUFS target: UNKNOWN — do not normalize to an invented number.
- The file must decode cleanly and its exact frame count is checked
  before delivery. A blocked scene is covered with a varied cut of a
  take that landed, flagged as a cover, never passed off as generated.
- Watching the finished thing and judging it outranks every number
  above. If it plays wrong, it is wrong, whatever the numbers say.
