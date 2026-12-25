# 34 — Full MV batch smooth48 (2026-12-24/25)
Queue done: MV-19 (10 scenes, 153.65s), MV-22 (4, 174.46s), MV-23 (4, 176.85s),
MV-24 (4, 166.48s), MV-17 SLERM re-render (13, 162.87s). Plus MV-20 earlier.
All 1280x720 48fps master audio, syllable_sync time-morph + interp + SLERM,
assemble_mv full length, contacts viewed, BAD 0/0, no refusals in batch.
Mouth verification INCONCLUSIVE throughout — measured sync not claimed.
Code fix: render_retime extract_pool input-seek (output seek interpolated
from t=0, ~25x waste on late SLERM spans). Known: syllable_sync holds Whisper
resident during render (OOM under parallel load — run serially); base interp
cap x4 can leave repeats at 48out/24take near 40% speed.
