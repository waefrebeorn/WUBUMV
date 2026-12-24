# 31 — Smooth interpolation + full-MV assembly (2026-12-24)

User verdict on the time-morph scene clips: "stuttery syncing, tiny
clips bad, need natural frame interpolation not choppy."

## Why it stuttered
`render_retime.py` picked the nearest source frame per output frame.
Below 100% speed that repeats frames, above it drops them, in an
irregular pattern (0,1,1,2,2,3…) even when the syl_warp speed curve
is perfectly smooth. The quantization was the stutter, not the warp.

## The fix (render path, for everybody)
- `render_retime.py --interp auto` (default): the take span the
  framemap uses is upsampled first with ffmpeg
  `minterpolate=mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=fdiff`
  (motion-compensated interpolation between adjacent real frames;
  scene-change detection stops morphing across a cut), then each
  output frame picks the nearest upsampled frame at its mapped
  `take_s`. Factor is adaptive from the slowest framemap speed
  (25%→4x, 50%→2x, ≥100%→1x pure), cap `--interp-max-factor 4`.
  `--interp off` = old pure nearest-frame behaviour.
- Interpolation is smoothness only. It happens on the source timeline
  before mapping, so a framemap jump still jumps: no fade, no ghost
  dissolve, no jump-cut repair. Time-morph law stands unchanged.
- Cost: 720p mci ≈ 9.5x realtime per 2x upsample on this CPU
  (measured). Adaptive factor + trimming to the used span keeps a
  typical singing scene at 2x, ~40-80s. Settings from Keenable
  research (FFmpeg wiki "How to speed up / slow down a video":
  `minterpolate='mi_mode=mci:mc_mode=aobmc:vsbmc=1'`; blend mode is
  the ghost look — never use it here).
- Measure, don't vibe: `tools/c11/stutter_metrics.py clip.mp4`
  (repeat_frac, jump_frac, diff_cv_all, longest repeat run; optional
  `--framemap` step-quantization stats). Compare same scene off vs
  auto. Real take at constant 65%: repeat_frac 0.354 → 0.000.

## Full MV, not tiny clips
`tools/c11/assemble_mv.py --master master.mp4 --scenes scenes.csv
--out full.mp4` — scenes CSV `scene,start_s,end_s,clip` tiling the
song; blank clip = master span (action scenes), clip = fixed
syllable-synced scene substituted frame-exactly; master audio
unbroken. Every segment is minterpolated to `--fps-out 48` (original
frames on exact timestamps, interpolated frames between neighbours),
segments in parallel (`--jobs 4`). Proof: MV-17 "Fridge Light
Mystery" full 162.8s, 34 scenes, 13 fixed substituted.

## Rules that did not change
No jump cuts. No fades/ghosts as an effect. Gap dead time is still
time-morphed upstream. Interpolation never repairs a planner bug —
a discontinuity is still reported loudly.
