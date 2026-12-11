# Distill — InVideo: "AI Character Consistency: How to Keep Characters the Same Across Every Shot Without LoRA"

Source: https://invideo.io/blog/ai-character-consistency/
Fetched: full text retrieved on the first route (plain fetch), saved as page.txt in this folder. Page metadata: published 2026-07-15, updated 2026-11-13 [PUBLISHED].

## WHAT THIS IS

A vendor how-to from invideo [PUBLISHED] arguing that character consistency does not need LoRA fine-tuning: it comes from a locked multi-angle character reference sheet that a persistent agent attaches to every shot prompt automatically. The mechanism being sold is invideo's agent context — the sheet "travels" with the character across whichever video model a shot routes to (Veo, Kling, Seedance 2.0 are named). Under the sales layer is a concrete, checkable workflow: how to build the sheet, which image model for which stage, how to fix two-character contact shots, how to lock environments the same way, and how to repair drift at the sheet instead of re-rolling shots.

## THE USEFUL CONTENT

**The sheet spec** [PUBLISHED]: one character, four angles — front, three-quarter, profile, back — plus face and mid-angle close-ups, generated at 4K. The sheet is the character's memory: "video models have no memory of your character between generations, so the sheet acts as that memory." 3D model renders of the same views work equally well as sheets. Props get sheets too — anything that recurs on screen needs a canonical reference. One documented animated episode used 11 reference images total (headshots and head-to-toe) covering 4 characters and 1 prop, and held identity across 164 video generations.

**Two-stage build, one model per stage** [PUBLISHED]:
- **Cast the face in Recraft V4** — chosen because it renders skin-level imperfections (pores, lines, stubble), which keep a face from reading as synthetic in motion.
- **Build the turnaround in Nano Banana Pro** — 4K, four angles plus face and mid-angle close-ups; stated to outperform Nano Banana 2 on character fidelity.
- **GPT-Image-2** for supporting work — environment plates, props, frames that don't need the turnaround treatment.
- Casting method: run the same character prompt on two image models in parallel, pick the aesthetic, then develop the sheet.

**Three build rules from documented productions** [PUBLISHED, quoted/paraphrased exactly]: (1) remove objects from the character's hands before generating the turnaround, because held props create inconsistency across angles; (2) include close-up panels, not just wide views, so small details like scars and accessories survive across models; (3) generate around four options per character, select the best, and lock it before any video generation begins.

**Cost figures given** [PUBLISHED, vendor's own]: one production needed 5 generations to lock one character at $9.78 per character — a cast of four locks for under $40 before any video credit is spent. The proof-case short: 70 seconds, 2 characters, consistent across every scene, made in 2 days for $750, no LoRA.

**The contact-shot fix — sketch it** [PUBLISHED]: shots where two characters are in physical contact (ropes, props, bodies touching, one carrying another) break models faster than almost anything else and often cannot be reached by text prompting at all. The fix: hand-draw the exact physical configuration — how A holds B, where limbs and props sit — and upload the sketch; the agent feeds it to Nano Banana as a visual reference and builds a *fused character sheet* for that configuration, which is then locked like any sheet. Documented case: a vampire carrying a juice-box character; the resulting carry shot appears in 75% of the finished film. "The sketch quality doesn't matter — the model needs spatial information, not draftsmanship."

**Lock the world the same way** [PUBLISHED]: lock one scene element (a room, a vehicle, a key set piece) and the agent generates every camera angle of it — wide, close, side — as the spatial reference the character is placed into. For broader world-building, work in image grids: generate multiple grids per round, iterate on the preferred ones, extract the best panels — and the extracted panels *replace* the original reference images, so later scenes generate from panels already inside the film's visual world rather than from outside references.

**Repair at the source, not the shot** [PUBLISHED]: when a character drifts in a shot (wrong scar, missing accessory, shifted costume detail), do not regenerate the shot — inspect the sheet, find the exact panel containing the error, correct that panel, store the updated sheet; only what is needed regenerates, and every subsequent shot inherits the fix. Corollary rule: a costume or prop change requires a *new* sheet — one production made a separate sheet for each costume-change moment in a continuous take.

**Why no LoRA** [PUBLISHED]: a LoRA is bound to one model; a reference sheet works across all of them. At short-film scale the sheet plus persistent context is presented as a full substitute for fine-tuning.

## WHAT IT MEANS FOR MAKING

- The transferable core, independent of invideo: consistency is a reference problem, not a prompting problem. One locked multi-angle sheet per character (and per recurring prop), built and approved before any video is generated, attached to every shot.
- The hands-empty rule and the close-up-panel rule are cheap and specific: held props poison a turnaround, and small identity details (scar, accessory) only survive if they exist at close-up scale in the reference.
- The sketch fix is the first concrete method in this corpus for the two-character contact problem: when text cannot specify a physical arrangement, draw the arrangement and let the image model fuse it into a sheet. A rough drawing is enough because only the spatial layout is being read.
- The panel-replacement move for environments — promote the best generated panels into the reference set — means the world reference improves from the film's own output instead of staying an outside input.
- Drift repair at the sheet panel, not the shot, is the cost-saving discipline: fix the canonical reference once and the fix propagates; re-rolling shots treats the symptom one shot at a time.
- Costume change = new sheet is a planning rule for scripts: wardrobe changes have to be known at sheet-building time, not discovered mid-production.

## FLAGS

- **Vendor page.** invideo sells the agent this workflow runs on; the "lock it in context and it attaches automatically" mechanism is invideo-specific. The sheet method itself is portable, but the automatic attachment is their product [PUBLISHED as their claim].
- **"Documented productions" are unnamed.** The 70-second/$750 short, the 164-generation episode, and the vampire carry film are cited without titles, links, or makers in the fetched text — none of the case evidence can be checked from this page.
- **All prices and model rankings are invideo's own** ($9.78 per character lock, $750 short; Nano Banana Pro over Nano Banana 2; Recraft V4 for faces) — plausible and specific, but not independently verified [PUBLISHED only].
- The page links out to separate invideo articles for the turnaround build steps, the drift-fix method, and the LoRA-vs-sheets comparison; those were not fetched for this distill, so the step-by-step detail behind the summaries here remains behind those links.
