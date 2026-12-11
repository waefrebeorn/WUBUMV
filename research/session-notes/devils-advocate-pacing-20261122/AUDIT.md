# DEVIL'S-ADVOCATE PACING AUDIT — measured verdicts (parent-completed 2026-11-23)

User verdict (msg 954): "too many less than one second cuts of super fast motion, too many super fast motion / you lost the sauce." Escalated msg 956. Both audit agents (246240bf, a6250444) died in daemon restarts mid-measurement; the parent completed the measurement personally from the ASSEMBLY SEGMENT RECORDS — the actual edit decisions — rather than scene-detection on the masters (the dead agents' scdet cut lists undercount badly: 24 detected cuts for a 107-segment master; segment records are ground truth).

## Measured (segment durations probed per file, in assembly order)

| Master | Segments | Runtime | Mean | Median | Min | Sub-1s shots | Sub-1s runtime | Sub-0.5s | Worst 30s window |
|---|---|---|---|---|---|---|---|---|---|
| MV-32 "Fries In The Bag" | 107 | 172.42s | 1.61s | **1.33s** | 0.17s | **39** | 18.08s (10.5%) | **25** | **37 segments** |
| MV-31 "GTA6 Happened" (delivered) | 77 | 190.79s | 2.48s | 2.50s | 0.25s | 13 | 6.08s (3.2%) | 9 | 19 segments |
| MV-30 "Coal Mine Songs" (delivered) | 50 | 194.83s | 3.90s | 3.12s | 0.29s | 2 | 0.79s (0.4%) | 1 | 12 segments |

References (scdet partials from the dead agents — undercounts, direction only): Bone's Titanic restage ~14 detected cuts across ~148s (shots of 8-30s); oziwack's restage ~18 across 99.6s. The viral restages hold shots an order of magnitude longer than MV-32.

## Verdicts

- **MV-32 — RE-CUT. Do not deliver as assembled.** Median shot 1.33s; one 30-second stretch cuts 37 times (a cut every 0.8s); a quarter of the master is sub-half-second slices. This is precisely the texture the user named. Cause: warp sub-segments and msg-932 callback slices were treated as edit units — 24 scenes became 107 cuts. The re-cut merges each take's pieces into whole-line shots (see LAW). NOTE: MV-32's Theo Von takes are ALSO user-rejected (msg 959), so the re-cut happens once, at its likeness-fix assembly — not as a standalone pass over rejected takes.
- **MV-31 — pacing skeleton PASSES, fast patches FAIL locally.** Median 2.50s is at the floor; the 13 sub-1s shots cluster (worst-30s = 19). Fix1's assembly already re-cut some of this; where the msg-959 likeness refires land, merge the fast patches into whole-line shots under the LAW.
- **MV-30 — pacing PASSES.** Median 3.12s, 2 sub-1s shots, worst-30s = 12. MV-30's failure is likeness (msg 959), not rhythm. Its fix keeps this assembly shape; the LAW applies as a guard against regression, not a rebuild.

## THE PACING LAW (standing, all MV assemblies from 2026-11-23)

1. **Median shot length ≥ 2.5s** per master, mean ≥ 2.5s. Measured from the segment record before encode; the stats are ledgered in the project's COMPLETION/FIX ledger.
2. **Sub-1s shots: ≤5% of runtime and ≤8 per master**, each tied to a NAMED hit moment (chorus hit, balloon pop, slap) in the CUTLIST. No unnamed sub-1s shots.
3. **Sub-0.5s shots: ZERO**, except one designated BLAM frame-hit per master, named in the plan in advance.
4. **Density cap: ≤15 segments in any 30-second window** of the assembly.
5. **One shot per sung line.** A line is never split across cuts unless the split is a named event (a callback cutaway, at most once per line, returning to the singer).
6. **Warp sub-segments are render units, not edit units.** Assembly joins a take's warp pieces into one continuous shot; the segment record the law measures is the EDIT record after joining.
7. **Callbacks (msg 932) count toward every cap** like any other cut. Callback reuse is coverage spice, never filler.
8. Density lives in the FRAME and the SCENE (msg 954 correction to the Maximalist Doctrine) — stacked motion, layered events — never in the cut rate.

## Why the system produced this (the devil's-advocate part)

Every gate measured fidelity — frames, sync, hashes, word coverage — and none measured watchability of the cut rhythm. Assembly optimised for covering every lyric line and spending every callback, and slicing thinner always "covered" more, so the slicer kept winning and the certificates kept reporting success. Same disease as the dialogue-method and taste verdicts: the gates certify the measurable, the user judges the watchable. The LAW above moves the watchable number (shot length) into the gate set, measured from the edit record the parent can verify in one probe pass.
