# 08 Engine and wuBu3D doctrine
## Check before you invent
- A name the operator gives you is probably an existing repo. Check GitHub
  and the local disk first. Never invent what a name means. WuBuHIVE,
  WuBuTiling, wubu-register-stacking, and wuBu3D are real repos with real
  definitions.
- Check before you duplicate: if the engine already has it, use it. Move
  wizard tools into src/ one by one, each with tests.
## The machine you are on
- CPU only. AMD EPYC Zen 5 class, AVX-512/VNNI/BF16, no GPU. Judge every
  tool CPU-first. Never paying: no paid APIs or services for production.
- Measure. Do not go by feel. Check frames at onsets, run probes instead
  of trusting impressions, trust the finished file over the plan. Report
  measured numbers (GFLOP/s, ns/slot, test counts) and exact errors.
## wuBu3D
- C11, libm only, thread-deterministic. Make code, not cartoons. Keep it
  organized and workable. No two-small-things-then-"next". Do not name things to fake progress. No list of what exists passed off as work.
- The cast must be the real characters. CC0/blocky stand-ins are rejected
  as cast; use them only as pipeline placeholders.
- Models are links only. GitHub is text only.
- Talk to the cloud agent through GitHub markdown and git notes. Pull
  --rebase before you push. Keep commits scoped. Never force-push main.
  Update the heartbeat state after your own pushes or it fires for nothing.
- Weight repair law: no skin controller means bind/identity fallback (a
  clean no-skin mesh is not corruption). Repaint by distance only when a
  controller exists but its weights are degenerate. good=0/by_distance=N
  repaint means do not ship.
## SLERM / LEGO
- Recreate third-party dependencies in C11 from scratch. Reuse the
  operator's own GitHub modules freely. From-scratch applies to third
  parties only.
