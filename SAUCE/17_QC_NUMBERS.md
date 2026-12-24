# 17 — QC numbers (2026-12-23)
Numbers gathered from this repo's SAUCE, episode briefs, and ledgers.
OBSERVED means seen on shipped masters; it is not a pass/fail line.
UNKNOWN means the repo has no number. Do not invent one — measure it
and record the result in GATE_LOG.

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
- Singing: line quoted twice; 2.5 words/sec budget; 8s clip holds 8-15
  words; lips close at line end; frame 0 mid-performance; one singer/prompt.
- References attached per scene: identity sheets + 1 composition +
  max 2 guests. State one job per reference ("[Image1] only for his
  face").
- Audio measure first: duration/BPM from audio (stated BPM is a claim);
  RMS energy windows 2s/5s; beat=60/BPM, bar=4 beats; cuts on bar lines.
- How open the mouth is tells you if he is singing. Comparing whole
  frames does not (MV-2). Numeric mouth-openness threshold: UNKNOWN
  in repo — record the values you measure.
- Likeness: exact, or the take fails. Check face shape, eye spacing,
  nose, facial hair, hair outline, age, beautification, and whether
  he has turned into a generic type. Numeric similarity threshold:
  UNKNOWN — the test is putting the take beside the boards and
  comparing them fresh (SAUCE/03).
- UNC's hoodie reads exactly "~ WuBu ~" in yellow/gold. If it drifts,
  generate once more; if it drifts again, the take does not ship.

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
