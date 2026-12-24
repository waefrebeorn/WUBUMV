# 08 Engine and wuBu3D doctrine
## Check before inventing
- A name the operator gives is probably an existing repo. Check GitHub/local first, never invent meanings. WuBuHIVE, WuBuTiling, wubu-register-stacking, wuBu3D are real repos with real definitions.
- Audit before duplicating: if the engine already has it, use it. Wizard tools graduate into src/ one by one with tests.
## Shard truth
- CPU-only. AMD EPYC Zen 5 class, AVX-512/VNNI/BF16, no GPU. Evaluate every tool CPU-first. Never paying: no paid APIs/services for production.
- Measure, don't vibe: frames at onsets, probes over impressions, master over plan. Report measured numbers (GFLOP/s, ns/slot, test counts), exact errors.
## wuBu3D
- C11, libm only, thread-deterministic. Make code, not cartoons. Properly organized and workable. No two-increments-and-next, no fake-reward naming, no inventory-as-work.
- Cast must be the real characters; CC0/blocky stand-ins rejected as cast (pipeline placeholders only).
- Models link-depot only. GitHub text only.
- Talk to the cloud agent through GitHub markdown and git notes; pull --rebase before push, scoped commits, never force-push main. Update heartbeat state after own pushes or it false-fires.
- Weight repair law: no skin controller = bind/identity fallback (clean no-skin mesh is not corruption). By-distance repaint only when a controller exists but weights are degenerate. good=0/by_distance=N repaint = do not ship.
## SLERM / LEGO
- Recreate third-party dependencies in C11 from scratch; reuse the operator's own GitHub modules freely. From-scratch applies to third parties only.
