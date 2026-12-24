# 17 — QC numbers (2026-12-23)
Numeric thresholds gathered from this repo's SAUCE + episode briefs/ledgers.
OBSERVED = seen on shipped masters, not a pass/fail line. UNKNOWN = no number
in repo; do not invent one — measure and record it in GATE_LOG instead.

## Shows (new-era, 6x10s)
- Episode: 6 units x 10.000s = 60.000s; 240 frames/unit, 1440 total, 24fps,
  1280x720 16:9 (episode BRIEF/COMPLETION files). Conform mixed native sizes
  (e.g. 1248x704, 1152x768) to 1280x720 at assembly; native AAC 24kHz -> 48kHz.
- Fail-once-then-ship: 1 first take + max 1 refire per unit; no third takes.
  Cap-exempt lines/events named in BRIEF may alone justify the refire.
- Dialogue budget (template v9, supersedes F-25 cap): ~30-45 words per 10s
  dialogue unit, narration up to ~45; second speaker does not reduce budget.
  F-25 (1 spk 14-17/hard 20) survives only as take-stage carriage note.
  Factory reference: ~200 wpm dialogue, 268-280 wpm narration (template §7).
- Mouth Test at script lock (VERDICT_LEDGER msg 1294): every line read aloud
  as a person in that room; aphorism = fail unless proverb character.
- Score/counter moves every unit where bible requires it (e.g. PETALS tally
  6 moves/episode; FACE feature re-spent >=4 of 6 units; TABLE exactly 1
  vocal sound/episode, 0 spoken words).
- ASR: dual checkpoint, large-v3(-turbo) authority, second adjudicates;
  per-take ASR never clears a master; ear-read required. ASR word-accuracy
  pass threshold: UNKNOWN (cap-exempt = land full; others counted/disclosed).

## Music videos (SAUCE/02, /10, /15)
- Scene <=8s; scene count ~= duration/8 (187s -> 24 slots). Volleys <=6,
  hook first. Event every ~3s; 1.5-2.5 events/scene; first 3s dense.
- Face <40% of frame in action takes; large in singing medium close-up
  (lane split resolves the old contradiction — see 19).
- Singing: line quoted twice; 2.5 words/sec budget; 8s clip holds 8-15
  words; lips close at line end; frame 0 mid-performance; one singer/prompt.
- Binds: identity sheets + 1 composition + max 2 guests. Cite-with-purpose.
- Audio measure first: duration/BPM from audio (stated BPM is a claim);
  RMS energy windows 2s/5s; beat=60/BPM, bar=4 beats; cuts on bar lines.
- Mouth openness is the singing signal; frame-difference is invalid (MV-2).
  Numeric mouth-openness threshold: UNKNOWN in repo — record measured values.
- Likeness: exact or dead (face shape/eye spacing/nose/facial hair/hair
  silhouette/age/beautification/generic type). Numeric similarity threshold:
  UNKNOWN — cold side-by-side vs boards is the test (SAUCE/03).
- UNC hoodie "~ WuBu ~" yellow/gold exact: re-fire once, drift again = no ship.

## Audio/delivery (observed on network masters, EPISODE_LEDGER)
- True peak: shipped native when under -1dB; hot directed SFX/static tamed
  with ONE static -2dB attenuation (ledger C-3/C-4/C-6, N-26 pattern).
- Integrated loudness OBSERVED -15.6 to -17.0 LUFS on accepted masters.
  Formal LUFS target: UNKNOWN — do not normalize to an invented number.
- Decode-clean, exact frame count probed before delivery; blocked scene =
  varied cut of landed take, flagged, never passed as generated.
- Playback verdict outranks every number above.
