# 35 — Desync diagnosis + fixes (2026-12-25)

User verdict on MV-17/19/22/23/24 full smooth48 batch: lots of
desync between lyrical timing and screen. Measured, not vibed:

- MediaPipe mouth openness vs delivered audio, 27 measurable fixed
  scenes pooled: peak -21ms (CI90 [-42,+21]), zero near-optimal in
  every MV. No single systematic bias >~50ms. Per-scene spread is
  huge (IQR hundreds of ms) and mouth signal is weak on generated
  faces — sync was never actually verified per scene, only
  "INCONCLUSIVE" and shipped anyway.
- Existing error tables: AFTER |err| median 47-96ms per MV,
  18-43% of syllables >120ms from nearest mouth peak.

Root causes found in code (all silent, proof clips hid them):

1. **Lead-in early shift (0-119ms).** plan_segments emitted no
   anchor when first word started <120ms after scene start, so the
   clip began at first-word time; assemble placed clip t=0 at scene
   start = whole scene early. Fix: always anchor at song_start.
2. **Assemble seek frame-discard (0-41.7ms early)** on every
   non-frame-grid master scene + **cumulative rounding drift**
   (per-scene round(span*fps), up to ~250ms/video). Fix:
   frame-boundary seek + trim offset frames; frame counts from
   cumulative timeline position. test_assemble_mv.py added (there
   were no assemble tests).
3. **Whisper silence-bleed.** Word starts bleed into preceding
   silence, worst phrase-initial, unequal per side: MV-19 S23 take
   "I" 0.00-1.16 over silence (voice ~1.06), canonical song "i"
   86.80 vs segment-ASR 87.22. Fix: refine_word_onsets moves
   boundaries to the acoustic onset only where audio is actually
   near-silent (full-mix song words untouched); canonical
   song-words cross-checked against segment ASR for phrase-initial
   words (intra-phrase jitter left alone — it refused MV-22 S06).
4. **Borrow-next delayed onsets up to 120ms** by design. Cap now
   60ms; gaps that need more refuse BAD-GAP instead.
5. **Verification +1 frame bias**: mouth-diff labeled at interval
   end. Now midpoint.

Research (Keenable): Whisper word starts ~100-150ms early, fat
tail on music (p90 ~396ms); mouth gesture prepares 100-300ms
before phrase onset but the syllable event is near-synchronous
(+-50ms) — do not shift tracks 150ms. AAC priming 21ms is
edit-list compensated in ffmpeg MP4s. Real fix for anchor quality
is forced alignment (torchaudio MMS_FA on vocal stem, ~16ms median
on songs) — not yet integrated; Whisper anchors remain the weak
link and per-syllable error will stay tens of ms.

Honest limit: generated takes' mouths may not match their own
singing phoneme-by-phoneme; no warp fixes that. Mouth verification
inconclusive != synced. Do not ship a batch on inconclusive again
without saying so plainly.
