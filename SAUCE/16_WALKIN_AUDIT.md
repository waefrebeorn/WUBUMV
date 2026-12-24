# 16 — Walk-in audit (2026-12-23, dry run, no generation)
A fresh agent tried to plan every MV-1..38 and every wubutv show on
paper, using only README -> START_HERE -> SAUCE, generating nothing.
Result: the docs teach taste well but do not yet work as a step-by-step
procedure a new agent can repeat. ~45 issues: 6 critical/blocker, the
rest high/medium.

## Critical
1. No pointers to the media: the repo is text-only, so it holds no
   audio, references, or takes, and it lists no exact HF path per
   project. Step 1 of intake (measure the audio) is impossible from
   the docs alone.
2. SAUCE never named which model to use. The hosted generator,
   Slopcannon, Muse tools, and workstation Loremotion all differ in
   clip duration, how references attach, what they refuse, and cost.
3. Rules contradicted each other with no winner stated: show the
   lyric exactly vs suggest it without illustrating; never describe
   identity vs paste the canon paragraph word for word; face under
   40% of frame vs face large; scenes <=8s vs 5-15s vs exactly 10s;
   look away from camera vs end facing camera.
4. The final version was not marked. Example: the top-level MV-7/8
   plans are rejected/held, MV-37 has three plans, and MV-38 has four
   storyboards, one with a rejected plot. A new agent cannot tell
   which file to follow.
5. wubutv had no list of what is current: 9 channels in one doc, 10
   in another, 5 new-era shows in a third. Show bibles could not be
   found from the walkway, and the governing brainrot doc sat outside
   the repo.
6. The local route was unreachable from SAUCE: denoise/LoRA settings
   and CPU-vs-GPU routing were missing, so a fresh agent on this
   CPU-only machine would try GPU work it cannot do.

## Fixes applied with this file
- SAUCE/README: a routing and precedence header (in the README).
- The split cases are now stated. Real-person likeness: image only,
  no text description. Invented character: canon text plus references.
  Show the lyric exactly for likeness/coal-mine songs; suggest without
  illustrating for montage/graphics builds.
- Machine routing stated: this CPU machine does intake, transcription,
  QC, assembly, and code. The workstation GPU does local generation.
  The cloud runs the hosted generator, Slopcannon, and Muse tools.
- Refusal routing stated: if the cloud refuses over likeness, crude
  content, or a name, split the prompt in half once to find the
  trigger, cover with a wordless shot, or route it local. Never just
  generate the same prompt again and hope.
- wubutv CURRENT_SLATE.md added. MV-37/38 notes added marking which
  plan is locked.
## Still open (needs operator/workstation)
A media manifest with exact HF paths per project; banners marking the
final version for MV-2..19; numeric QC thresholds; templates brought
in line with SAUCE; archiving the old wubutv README; a production card
per show; finishing the ban list for MV-31/32.

## Re-test 2026-12-23 (paper, MV-3 / MV-37 / MV-38)
The walkway now reaches intake, the LOCKED plan (37/38), the manifest
(paths UNVERIFIED), QC numbers, and model routing. Remaining gaps: HF
paths are unverified until someone checks the manifest; whether
MV-2..19 plans are final is mostly UNKNOWN-CHECK-OPERATOR; likeness
and mouth thresholds are proposed, not measured; local denoise/LoRA
values are unknown; the Slopcannon credit quote must be re-read live
before firing.
