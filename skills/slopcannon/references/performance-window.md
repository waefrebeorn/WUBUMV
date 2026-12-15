# Slopcannon performance-window lipsync (WuBu rebuild)

Source: user-supplied sauce (boneGPT posts + slop.cc Director's Wiki), audited
2026-11-01 against WuBu's tools and proven on MV-2's redo volley 1 (5 KEEP /
1 text-REJECT). The wiki pages confirm the core in softer form; the
non-negotiable framing and the SFX mechanism rest on bone's posts/direction
notes as supplied, not on wiki text. Read this before writing any SINGING
vehicle and before QC-ing any SINGING take.

## The window

A line's window runs from its first word to its last word. During the window
the singer must be on screen, facing camera (or 3/4), medium close-up or
closer, mouth fully visible and unobstructed. This pipeline's media tool
passes NO audio to the generator (text-to-video only), so framing IS the
sync: there is no audio-conditioned mouth to fall back on.

## Staging rules (hard gate for SINGING vehicles)

- The vehicle names its line. The singer is written as
  `THE VOICE (facing camera; static, medium close-up)` during the line.
- Order of events: choreography, gesture, reveal, pull-back, march, weave,
  and every other big action go BEFORE the first word or AFTER the last
  word, never stacked on the vocal. T2V models front-load the first action
  described, so the action-first sentence order is the mechanism, not a
  preference. MV-2 S18 proves the working order; S07 t1 proves the failure.
- Delivery wording (shared, verbatim where it repeats): the singer "sings
  the line clearly to camera with open, articulated mouth shapes, jaw
  relaxed on held notes, mouth returning to rest only after the last word."
  Never whisper, mumble, or deadpan closed mouth across a line.
- WHAT ACTUALLY OPENS A FLAT-CEL MOUTH (measured on a free text-to-video
  backend, cartoon character, 5 s slot). A take prompted with "sits, lifts the
  mic and sings... then settles back" came back with the mouth CLOSED in every
  sample. The same shot with three changes came back open in 3 of 4 samples:
  (a) "sings straight to camera **for the whole shot**" — the duration span is
  the fix, because anything left unassigned gets used for an end-beat;
  (b) "mouth wide open with a **visible jaw drop and teeth** on every syllable,
  **chest rising with the breath**" — physical, checkable nouns beat the word
  "sings"; (c) deleting the closing beat entirely ("then settles back", "then
  leans back") — any settle verb in the prompt buys a closed mouth at the end.
  Do not put a second performance burden (hand action, turn, prop business) in
  the same take; pick one.
- RERUN THE SAME VEHICLE ONLY ON THE MISSING AXIS: a closed mouth with correct
  identity and framing is a DELIVERY miss, so the fix is articulation + span
  wording, not restaging the scene.
- Restrained head movement and a steady camera during the vocal. Facing and
  motion go in parentheses after the name.
- **Open the prompt with the camera lock, not with the scene.** A vehicle whose
  window was correct still came back with a walk-toward-the-tunnel that pushed
  in for the whole slot and left the mouth closed until the last second: the
  model spent the window on the move. Put `Camera locked off, no camera
  movement, no push-in, no zoom` in the FIRST sentence, state that the frame is
  already tight at frame one (`At frame one the medium close-up is already
  tight`), and give the singer a close-up plate — an i2v plate where the figure
  is small makes the model walk/zoom him forward to fill frame, which is the
  same failure by another route. Diagnose it as STAGING, not DELIVERY.
- **A take that fails as continuous sync is a fragment source, not a reject.** Fire
  several takes per line, then cut only the words that land and stitch them across takes,
  retimed onto the master word windows; unmatched spans become montage fodder. Full
  procedure, gate and the lyric-refusal ladder: `references/word-cut-stitch.md`.
- One singer, one readable event per shot. Profile, hands, blur, and fast
  head turns hurt REVIEW: use them intentionally (a declared CUTAWAY beat),
  never by accident.
- Declare who visibly performs. Every prepro scene is tagged SINGING or
  CUTAWAY at plan time. A CUTAWAY scene carries no vocal burden and is never
  promised sync: mouth closed or turned away, face in profile or wide.
  Spend face time on chorus hooks, held notes, and emotional close-ups;
  cut away on fast runs, dense choruses, and hard lyrics (coverage budget).

## Judging a take (majority of samples, 2s/5s/8s)

- KEEP if at least 2 of 3 samples show face-to-camera with the mouth visible
  AND at least 1 sample shows an open-mouth vocal passage. Widen the sample
  when reads disagree instead of picking one read.
- A still of a face with an open mouth is checked against its speaking beat
  before being called a break. Frames alone cannot tell "between lines"
  from "not performing": judge closed-mouth passages against the final
  true windows in LYRIC_TIMELINE.md.
- Diagnose before rerolling, one named axis: FACING (never faces camera),
  DELIVERY (faces camera, mouth never opens), or STAGING (action stacked on
  the vocal). Never reroll a facing failure with a delivery fix.
- Phonemes are not visemes: judge held vowels and line-start/end closures,
  never letter-by-letter mouth shapes. Flat-cartoon mouths need FEWER
  visemes, not more: broad, clean shapes pass; a blurry or over-detailed
  mouth fails. Judge shape clarity, not realism.
- **A perfect ASR transcript is NOT evidence of visible singing.** These
  backends return their own generated audio track, and that audio can carry the
  prompted lyric word-for-word while the on-camera jaw stays shut for most of
  the slot (measured: 7/7 words exact across 0.0-4.7 s, mouth closed until the
  final second). Score words and mouth as two separate columns every time:
  words = ASR vs sheet line (sound-alike rule below), mouth = the 6-frame sheet
  at 1 s steps against the lyric onsets. A take passes a singing slot only when
  BOTH pass, and the generated audio is still dropped in assembly.
- **Sound-alike pass (user gate rule):** an ASR transcript that differs in
  exact words is still a PASS for a singing slot when (a) the heard words
  are sound-alikes whose mouth shapes match the sheet line — same vowel
  openness, bilabial closures at the same beats, same held-note shapes —
  AND (b) the vehicle used full H3 prompt discipline (performance window
  with the exact lyric quoted, articulation clause, mouth-closes-after-
  last-word end state, prohibition footer, spelled-out aspect/duration).
  Exact-word similarity is advisory evidence, never the sole gate: a
  low-sim sound-alike with matching mouth shapes passes; wrong words with
  wrong shapes, a silent take, or a closed mouth fail regardless of sim.
  State the heard text and the shape match explicitly in the QC row.
- **Audit onsets at the slot, never on one frame.** Sample the assembled master at
  `slot_start + 0.3 s` (FA lyric onsets can precede the cut by ~0.6 s when groups
  overlap, putting the sample in the previous slot's tail), and confirm any CLOSED
  reading with sequence sampling across the slot at 0.25 s steps: a single frame can
  catch a bilabial closure ("be", "gone") on a take that is performing, and open on
  vowels across the slot is a pass. Only a mouth closed at the slot sample and across
  the slot is a mouth-lie worth a refire.

## Killed or downgraded on transfer (do not write these into vehicles)

- KILLED: "model lip-syncs to the supplied audio chunk" (no audio input
  exists here); "correct auto lyrics / lipSyncMode: required" (no such
  parameter; the transferable remainder is that the lyric timeline itself
  must be true); "loud SFX steals mouth sync" as a generation claim
  (generated audio is dropped in assembly; kept only as an edit note).
- DOWNGRADED: "entire window, non-negotiable" to a sustained passage by
  majority (the model does not hold framing 10 s); "1-2 singers max" to
  readability; "check a clear consonant" to mouth-open + facing.
- DEAD, do not reuse: the cheap peak-tween assembly stage (ordinal RMS
  peak pairing + clamp/rescale). It produced fake alignment on MV-2 v1 and
  was rejected by the user. Assembly is window-first section-timing only
  (see references/assemble.md).

## Honest limit (state it at delivery, never soften it)

This maximizes the PLAUSIBILITY of mouth motion against the Suno master.
It does not produce phoneme-accurate lipsync: this pipeline has no
audio-conditioned generation.

Do NOT propose a masked-mouth repaint pass as the fix
for FLAT-CEL / CARTOON takes. It was built and tested on a flat cel character
and rejected by the user on sight: the 96 px patch lands the mouth below the
drawn mouth, floats the mustache over a repainted blob, and reads as a sticker
at any size. Cartoon mouth fidelity comes from prompt discipline, take
selection, and coverage — not from a paste pass.

Photoreal, face-locked plates are the exception and the user asks for it: the
lip-sync upgrade there belongs to an external ComfyUI lane (LatentSync 1.6 via
driven by the exact master-audio line slice cut from the lyric windows. Feed it
only face-to-camera singing slots — never cutaways (action, hold, wide, insert,
back-view), whose mouths are closed or turned by design. The host lane still
ships no audio to the generator; it stages plausible mouths, it does not sync.
