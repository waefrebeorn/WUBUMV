# Singing alignment, visemes, ITU window — index, 2026-11-02
URLs: https://arxiv.org/html/2605.04613v1 ; http://en.wikipedia.org/wiki/Viseme ; https://www.forasoft.com/learn/audio-for-video/articles-audio/lip-sync-itu-r-bt-1359-tolerance-windows ; https://community.openai.com/t/transcription-data-returned-by-whisper-api-has-intersecting-start-and-end-timestamps-for-some-words/771645
- VocalParse retrains SOFA (singing-oriented forced aligner) on singing data and discards alignment confidence <0.35 as typically ambiguous/effected — supports a confidence gate, not a universal threshold.
- MFA-for-singing paper: off-the-shelf MFA on singing improved significantly after training on manually refined singing samples — supports domain mismatch, not a plug-and-play claim.
- Visemes: many phonemes -> one viseme (p/b/m; t/d/n/l; k/g/ng); voiced/unvoiced pairs look identical; ~3x phonemes vs visemes in English per EPFL summary. Frames alone cannot recover phoneme identity.
- ITU-R BT.1359 detectability: +45 ms audio-ahead to -125 ms audio-behind; aim <±40 ms per secondary summaries. Film ±22 ms also cited on Wikipedia.
- Whisper API word timestamps can be exactly equal start=end (degenerate) — user report, not a controlled benchmark; treat as a real failure mode to guard, not a rate.
- Whisper word timestamps via DTW on cross-attention (secondary wiki): <0.133 s or >2 s durations flagged anomalous in silence heuristic — useful sanity bounds, not singing ground truth.
