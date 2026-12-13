# Loop 7 / G7 build — progress
- 04:43 EST start. Spec read: loop 6 §3 #2 (unchanged from loop 3 §2 #5 / loop 4 §2 #4 / loop 5 §3 #3).
  Metric: word-set overlap(take ASR, scene planned from SONG_WORDS.json) < 0.5 -> REJECT;
  hand-check override for homophones + near-identical choruses; provenance quarantine for identical choruses.
  Bar: cross-pairs (65 KEEP takes x every other scene) < 0.5; own-pairs >= 0.5, zero false REJECTs;
  real positive MV-2 S04 t3 (sang 30-40s lyrics at the 43-48s slot).
- House ASR config (from MV-14 work/mv14_take_asr.py): large-v3-turbo int8, cpu_threads=2, NO VAD,
  beam 1, condition_on_previous_text=False, repetition_penalty 1.1, no_repeat_ngram_size 3,
  compression_ratio_threshold 2.4, log_prob_threshold -1.0, no_speech_threshold 0.6, numpy input.
- Ledger parse: 65 KEEP takes (one per scene S01-S65), 63/65 take files matched by ledger md5;
  S64/S65 files use the volley-13 naming (media-generation-mv14-s64-0-<uuid>.mp4) - md5 check pending in build script.
- Planned words: PRIMARY = lyric fragments quoted in MV_PREPRO_MV-14.md per scene (the scene's planned words);
  grid-window slice (SONG_WORDS.json over the assembly window) computed as a cross-check variant.
  Reason: the song grid is itself ASR output and garbles chant (S21 slot reads "trip it posted";
  S63's window contains the plan-flagged unverified "We'll be right back" blip - plan says wordless, not built on).
  18 scenes are wordless under the window slice; plan-text agrees (S62 peak + S63 wordless included).
- MV-2 positives located: takes/mv2_s04_t3.mp4 exists; S04 slot line = grid 41.90-48.84
  ("weave in weave out the speeds don't match at all / one car's racing the other one's about to fall");
  t3 sang the 34.56-40.94 segment ("now they got the flashlines / the rich ones fly on by / ... money flash by").
- Fixture built: 67 items (65 MV-14 KEEP, all ledger md5s verified on disk; 2 MV-2 positives).
  Primary-vs-grid planned disagreement on 34/65 scenes - grid windows run ~a phrase late on the
  chant and garble tokens (don+t split, "trip"); plan-text primary stands, grid kept as variant.
- g7_check.py + build_fixture.py + transcribe_set.py + score.py written.
- Transcription running (house config, one model load, checkpointed per take): ~15-30 s/take,
  67 takes -> ~25 min wall. Fresh ASR differs slightly from the project's stored ASR on junk
  segments (S02: "." this run vs "What's up?" stored) - decoder fallback variance on noise;
  sung lines are stable. Scoring waits on the full set.
- DONE. Transcription: 67/67 checkpointed (~30 min wall). Scoring complete.
  Positives: mv2_s04_t3 overlap 0.125 (FLAGGED; 0.667 vs the segment it really sang),
  mv2_s21_t1 overlap 0.0 (FLAGGED - loop 6's candidate is a true positive).
  Own-pairs: sung 43/43 >= 0.5 (min exactly 0.5: S46 wanna, S49 screen cost);
  wordless 21/22 - S14 false REJECT on a confident whisper hallucination
  ("We'll be right back.", avg_logprob -0.959) on a verified-wordless take.
  Cross-pairs: discriminating stratum (1,692) median 0.0, 92.5% < 0.5; breaches
  decompose into 2-word-set/'it' pairs (108 @ 0.5), chant containment (17 @ 1.0),
  shared-vocabulary families (13 @ 0.5-0.667). Bar missed by exactly one own-pair;
  reported as such, nothing re-tuned.
  Deliverables: g7_check.py (+ build_fixture/transcribe_set/score harness),
  validation_results.json, report.md, PROPOSED_G7_RULE.md. CLI smoke-tested on
  mv2_s04_t3 via cached ASR -> REJECT as expected.
