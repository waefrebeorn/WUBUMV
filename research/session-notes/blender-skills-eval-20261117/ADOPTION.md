# Blender Agent Skills adoption — execution record, 2026-11-17

**Brief:** EVALUATION.md in this directory (verdict ADOPT-PARTIAL; user msgs 585/587).
**Outcome: adoption executed; promotion NOT granted.** Blender 5.2.4 LTS is installed
side-by-side and the adopted skills are copied and pinned to it, with env/render/QA
proofs passing — but the `review_shots.py` proof step failed on this VM's known
libEGL wall, so under the pre-agreed stop rule **Blender 4.5.15 remains the default
Blender lane** and the proof sequence was halted before the geometry-nodes step.
Nothing in the pack was patched.

## What was installed where

- **Blender 5.2.4 LTS** (latest 5.2 corrective; released 2026-11-10, build hash
  `cd5dc428cce1`) at `~/workspace/tools/blender/blender-5.2.4-linux-x64/`, downloaded
  from download.blender.org; tarball sha256 verified against upstream
  (`2fd14c509874…d2d86`). `blender --version` → "Blender 5.2.4 LTS".
- **Blender 4.5.15 LTS untouched** at `~/workspace/tools/blender/blender-4.5.15-linux-x64/`
  (verified still runs; it also opened the 5.2-saved proof blend for the A/B render,
  with only benign UI region-type warnings).
- **Skills copied** (copy, not upstream install.sh) from the pinned clone
  `~/workspace/tools/blender-skills/` @ `b1b21dfb` (v1.3.1) into
  `~/workspace/custom-skills/`: blender-core, blender-scene-setup,
  blender-hardsurface-modeling, blender-pbr-materials, blender-texturing,
  blender-geometry-nodes, blender-environment-kits, blender-lighting-lookdev,
  blender-rendering, blender-stylized-npr, blender-time-of-day, blender-weather-fx,
  blender-asset-qa, blender-workflow-recipes. The remaining 14 skills stay banked
  in the clone.
- **Pin:** the runner (`blender-core/scripts/run_in_blender.py`) honors
  `$BLENDER_EXE` first. The pin is documented in
  `~/workspace/custom-skills/blender-core/README_WUBU_PIN.md`:
  `BLENDER_EXE=$HOME/workspace/tools/blender/blender-5.2.4-linux-x64/blender`.
  Verified: `run_in_blender.py --which` prints exactly that path. (The runner's
  Linux install-dir glob does not cover our tree, so the pin is load-bearing,
  not decorative.)

## Proof results (all runs on the 5.2.4 install, BLENDER_EXE pinned)

Proof scene: `proof/test_scene.blend` — ground plane, red cube, blue sphere,
sun + point fill, camera, and a Bezier `PipeCurve`; built by `proof/make_scene.py`.

1. **env_report.py — PASS.** Sane JSON: Blender "5.2.4 LTS", Python 3.13.13,
   background mode, engine list `["BLENDER_EEVEE", "BLENDER_WORKBENCH", "CYCLES"]`
   (5.x engine ids), GPU backend `NONE` with zero devices (expected on this VM),
   Cycles add-on enabled.
2. **Cycles still via render_batch.py — PASS.** `--engine CYCLES --device CPU
   --preset preview --res 1280 720 --percent 100` → `proof/render/preview_0001.png`
   written, **117.88 s/image** (preview = 64 samples + denoise). Inside the
   4.5.15-era baseline band (~1–2 min/frame at 720p).
3. **Same-scene A/B vs 4.5.15 — 5.2.4 faster.** Identical blend, stored settings
   (Cycles CPU, 128 samples, 1280×720, plain CLI render): 5.2.4 render time
   **213.17 s** (wall 217 s); 4.5.15 wall **240 s**. ≈10% wall-clock advantage to
   5.2.4 on this scene. Outputs near-identical in size (836,766 vs 837,737 bytes);
   renders were not hash-compared (never md5-gate across versions).
4. **qa_check.py — PASS.** `{"ok": true, "pass": true, "errors": [], "warnings": []}`
   with full per-object geometry stats (verts/faces/tris, islands, UV coverage).
5. **review_shots.py — FAIL (proof stopped here).** The runner returned
   `{"ok": false, "returncode": -6}`; Blender aborted with
   `Couldn't open libEGL.so.1: libEGL.so.1: cannot open shared object file`.
   review_shots renders its contact sheet with **BLENDER_WORKBENCH**, which needs
   an EGL/GPU context even in background mode — the same wall that blocks EEVEE
   on this VM (no libEGL, no GPU; see EVALUATION.md headline §5). No sheet was
   produced. The pack's scripts were **not** patched, per instructions.
6. **gn_builder.py — NOT RUN.** The proof sequence was halted at step 5 under the
   stop rule, so the 5.2 GN modifier-inputs recipe (spec prepared at
   `proof/gn_pipe.json`, target object `PipeCurve` in the proof scene) remains
   unverified live. It is a five-minute check whenever promotion is reconsidered.

## Promotion decision

**5.2.4 stays secondary; 4.5.15 remains the default Blender lane.** The adopted
skills are installed and pinned to 5.2.4 and their core path (env report, Cycles
rendering, QA gate) is proven working — they may be used for look/accent work with
the BLENDER_EXE pin set. What is missing for promotion: a working review-sheet
path and the GN live proof.

Open options for the parent/user (not executed here):

- Accept Cycles-rendered stills as the contact-sheet substitute (render_batch
  already produces them) and re-run only the gn_builder proof; or
- Chase an EGL stack for the VM (system-level change — mesa/libegl packages —
  outside this adoption's scope) to unblock Workbench/EEVEE-class paths; or
- Leave 5.2.4 as a pinned, skills-only side install indefinitely — 4.5.15 LTS is
  supported upstream until July 2027, so there is no clock on this decision.

## Files

- This report: `~/workspace/research_notes/blender-skills-eval-20261117/ADOPTION.md`
  (mirrored to WUBUMV `research/blender-skills-eval-20261117/ADOPTION.md`).
- Proof artifacts: `proof/` in this directory (make_scene.py, test_scene.blend,
  gn_pipe.json, render/*.png) — local record, not committed (WUBUMV is text-only).
- Pin note: `~/workspace/custom-skills/blender-core/README_WUBU_PIN.md`.
