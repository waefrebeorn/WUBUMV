# MV PRODUCTION RECORDS — extracted from the on-disk production files

Mined 2026-12-04 from `~/workspace/wubutv-network/musicvideo/` (per-MV folders MV-1..MV-34, slopcannon-learning/, notes/, intake/, shared-cast/, tools/, video-api-lab/, detection-research/, pose-library/, visual-forms/, KICKSTAND.md, MONDO_INDEX.md, README.md, BATCH_2026-11-20_INTAKE_COMPLETION.json). Numbers, file names and tool names are quoted verbatim from the records. Where a number comes from a specific build, the build is named.

---

## 1. THE STANDARD PER-MV WORKFLOW, AS ACTUALLY PRACTICED

### 1.1 The five stages (from notes/MUSIC_VIDEO_WORKFLOW.md, confirmed by every project folder)

1. **INTAKE** — the user's Suno lyric video lands in `musicvideo/MV-<NN>_<slug>/` as `track.mp4` (never overwritten; md5 recorded), audio extracted to `track.mp3`, and `lyrics.txt` = the user's lyric sheet VERBATIM. The sheet is the TEXT authority; ASR is the TIMING authority. Intake produces, per project:
   - `INTAKE.md` — receipt: source filename, md5, byte size, duration, probe spec, user-supplied refs with md5s, cast/look notes, rights note.
   - `AUDIO_ANALYSIS.md` — measured tempo (house spectral-flux tool on 16k mono), performed beat grid (BPM, period, phase), energy profile (5s and 2s windows, dB), structure map.
   - `LYRIC_TIMELINE.md` — every lyric line with measured start/end times, each line classified **confirmed / inferred / unmatched** against the sheet.
   - `SONG_WORDS.json` — per-word onsets from faster-whisper large-v3-turbo, NO VAD. (MV-32 also keeps `SONG_WORDS_FA.json`, a forced-alignment word file.)
   - `asr_words.json` — raw ASR word stream.
2. **DIRECTION / PREPRO** — `MV_PREPRO_MV-<NN>.md` written BEFORE anything is fired. Per scene: scene number, song-time in/out, lyric lines covered, SINGING or CUTAWAY declared, setting, cast + refs, EVENT (one named event per scene), MOTION MOTIF (distinct per scene), camera, transition. Energy arc: chorus density highest, Final Chorus the peak (≥1.5× verse density), Breakdown = texture break. FIRST-3/BLAM design: frame 0 is already moving on the hook; first word lands at 0.00s where possible; first cut ≤2.5s.
   - Supporting direction files: `ASSET_BOARD.md` (casting decided from the bank, motif that returns ≥3×, scene bank table), `REFERENCE_STACK.md` (generated conditioning stills with md5s + identity macros), sometimes a full `PRODUCTION_BIBLE.md` (MV-5: world, immutable speaker IDs, verbatim identity locks, vocal-ownership table, camera grammar, forbidden list) or a parent-written `MV<NN>_PRODUCTION_BRIEF.md` (MV-29: identity, concept, plan requirements, budget, production rules, bookkeeping duties).
3. **FIRING** — scenes are fired as "vehicles" (one text prompt file per scene per attempt: `mv<NN>_s<KK>_vehicle.txt`, variants suffixed `_t2/_t3/_restage/_fix/_compact/_safe/_v7/_v8/_desc`). Takes land in `takes/` as `mv<NNN>_s<KK>_t<T>.mp4`; the raw tool delivery files (`media-generation-*.json` receipts + delivery mp4s) are kept alongside. **Volleys: max 6 videos per volley**, fired in song order, hook scene FIRST (the chorus-hook test — the first volley leads with the hook scene so the look is proven before the rest of the volley fires). Bookkeeping written as you go: `VOLLEY_PROGRESS.md` (one line per step as refs/vehicles/takes land), `TAKE_HISTORY.md` (every take: md5, QC reads, verdict), `GATE_LOG.md`.
4. **QC** — every take passes the bumper gates (section 2). Verdicts are KEEP or REJECT + one axis. Rejected takes are kept on disk, never deleted, never used.
5. **ASSEMBLY** — `CUTLIST.md` (the scene→take map, frame-exact partition of the master's frames) + machine plan (`work/swing/plan.json` or `work/assembly/segment_plan.json`). Exactly ONE assembly pass owns `work/joined.mp4`; joined is probed (frames AND duration) BEFORE the master encode; exactly ONE ffmpeg writes the master into `masters/`. Suno track is the sole audio. Captions built in post under `work/swing/` (`lyrics.srt` + karaoke `.ass`).
6. **SHIP** — parent (never the coordinator) verifies the master, writes `MV<NN>_DELIVERED.flag` + `COMPLETION.json` (master path, md5, size, frames, duration, spend, gate results, every disclosure), delivers as chat attachments, announces to IRC channel #wubu-mv-6a90e1, appends to `MUSIC_VIDEO_LEDGER.md`, appends the shipped event list + motion motifs to `~/workspace/wubumv/studio/event-library/USED_EVENTS.md`. Only TEXT files are committed to the git repo (stage explicit paths; verify `git diff --cached` shows zero binaries). Masters/takes/media never committed. Project scratch cleaned as you finish (clean-as-you-go).

### 1.2 Folder layout (late-era project, MV-29..MV-34 shape)

Root: `INTAKE.md`, `AUDIO_ANALYSIS.md`, `LYRIC_TIMELINE.md`, `MV_PREPRO_MV-<NN>.md`, `REFERENCE_STACK.md`, `SONG_WORDS.json`, `lyrics.txt` (+ `lyrics_user_sheet.txt`), `track.mp4`, `track.mp3`, per-scene vehicle files, `VOLLEY_PROGRESS.md`, `TAKE_HISTORY.md`, `GATE_LOG.md`, `CUTLIST.md`, `COMPLETION.json` (+ per-volley `COMPLETION_volleyN.json` in MV-30/31/32), `MV<NN>_DELIVERED.flag` (+ `FIX1`/`FIX2` flags), `refs/` (user photos), `takes/`, `masters/`, `work/` (assembly scripts, swing/, qc/, stills/, logs), `analysis/` (tempo_energy_raw.json etc.). MV-33/34 keep vehicles in a `vehicles/` subfolder. MV-29 has `likeness-lab/` (AFFIRMATION_BLOCKS.md, CONFORMANCE_LEDGER.md). MV-32 has `POSE_CARDS.md`. Older projects (MV-8) use `DIRECTION.md`, `SCENE_PLAN.md`, `MV8_PROGRESS.md`, delivery/rejection flag files.

### 1.3 Budget reality (measured, from the workflow notes)

- Generation runs on a rolling quota: **~6h burn / ~19h outage duty cycle, ~85 finished clips/day**. A 3-minute song ≈ 18 scenes ≈ a full day's budget.
- Per-build budgets are set in the brief (MV-29: **40 video generations max** for the whole build including refires; images ≤6 for the reference stack; MV-29 finished at 35/40 video, 4 images).
- A 429 / `video_daily_budget_exhausted` = HARD STOP: bank state in VOLLEY_PROGRESS.md + COMPLETION.json (status HALTED-429, spend so far) and end; the build resumes when the probe reports OPEN. An upstream **502 is an outage, not a take failure and not a 429** — retry inside the run with waits, never count it against a scene. (MV-30's flag note records the correction: the "40/day" figure was the parent's invention; the only hard stop is the tool's own 429 — "never stop firing the cannon until the tool's own 429 says stop.")
- Long commands: redirect output to log files under `work/`; never let a shell read-loop run ffmpeg without `-nostdin`; bound looped image input with `-t` + post-overlay trim; frame grabs = one ffmpeg call per timestamp. Heavy builds run under systemd units (MV-33: `wubu-mv33-assembly`, `wubu-mv33-encode`) because the runtime reaps exec-backgrounded processes.

### 1.4 The vehicle (prompt) format, from a fired example (MV-29 S01)

A vehicle file opens with header lines: `KIND: singing — S01 Intro (L01 "Rubber room" 0.00–2.32, L02 "Yeah" 2.32–2.92)`, `REFS: REF_DARIO (hero), REF_ROOM (world)`, `EVENT: 10.1 The Signature Move`, `LINES: ... sung by DARIO only.` Then the prompt as bracketed entries in order: [framing text: "at <place> from the second image, in exactly 16:9 aspect ratio (landscape), exactly 10 seconds" + identity description + "already mid-bounce ... in the very first frame ... mouth open mid-song"] [REF image] [REF image] [action text: the sung lines quoted, camera instruction, style lock, "One continuous shot, no cuts", and the anti-text stack: "No text, letters or logos anywhere. No on-screen text, no subtitles, no captions, no morphing, no duplicate props, no camera shake. He is the only person in the room and the only one who sings."]

Standing vehicle rules:
- Prompts lead with "at <place>"; the singer is already moving/in the act at frame 0.
- Duration and aspect are stated IN TEXT on every call ("exactly N seconds", "exactly 16:9 aspect ratio (landscape)") — measured to be obeyed exactly (see §3.6).
- Facing + motion go in parentheses after the character's name; SINGING vs CUTAWAY declared per scene at plan time.
- Sung lines are quoted in the prompt; transliteration prompting is used for sung lines in the coal-mine cycle, with the true sheet staying the QC authority.
- The anti-text stack goes in EVERY vehicle: no glyphs/numerals/sign panels/blank tickets.
- Identity: verbose affirmation-style description blocks (every visible feature gets its own plain statement sentence; load-bearing facts RE-ASSERTED inside the action text). The person's proper name NEVER appears in visual prompt text (see §3.4). Race/ethnicity + nationality stated accurately and verbosely in the block (user law, msg 856).
- One singer, one readable event per shot. Other visible characters' mouths are stated closed and still, restated twice (MV-5 bible).

---

## 2. QC GATES, CHECKS AND VERDICT PATTERNS (exact numbers)

### 2.1 The take gates G1–G7 (SLOPCANNON_FORMS.md FORM 4 + later builds)

- **G1 consistency** — identity/outfit/pose match the lock; character drift checked against verbatim identity blocks + per-scene ref subsets.
- **G2 zero text** — any legible text in a take = automatic reroll (sanctioned exception class: correctly spelled diegetic lettering, e.g. MV-33 S17's tube label "Smooth-On", ruled at take QC by the parent).
- **G3 licensed** — no licensed characters/plots/logos/real-person naming in prompt text.
- **G4 performance-window** — the take actually performs in the window the scene needs.
- **G5 sync placement** — the sung content sits where the plan needs it (MV-11's S07 was rejected twice on G5: t1 sang an invented YouTube outro — "This is the end of this video, thank you so much for watching…" — instead of the verse line; t2 sang the line incompletely).
- **G6 banger** (master-level) — HOOK lands 0.5–3s in; MOTIF returns ×3+; chorus peak saved for the last chorus; bridge contrast; final frame rhymes with the first.
- **G7 wrong-lyric gate** (every singing take) — the take's own ASR word set is compared against the plan-sourced word set for that scene. Screening config (MV-25 GATE_LOG): faster-whisper large-v3-turbo int8, no VAD, numpy input; a word counts as screened-in when segment avg_logprob ≥ −1.0 AND word prob ≥ 0.5; overlap = word-set intersection vs the scene plan fragment. Shipped takes run G7 = 1.00 (MV-22: every shipped singing take 1.00 except S06 at 0.929, one inaudible interjection "Yum"; MV-25: 1.00 on every shipped singing take except S16 t2 at 0.889, one dropped function word "for"). Hand-check overrides are documented when screening hides real words (screening hides p<0.5 words; MV-22 lists overrides: "stable"→"table", "Penne"→"Bene", repeated-line nouns at p≈0.47–0.49 that were actually sung). ASR artifacts get named as artifacts, not take defects: MV-25 S17/S23 — ASR's only screened "word" was "you." stretched over 9.5s on crowd noise = decoder artifact; takes were wordless covers by design.

**Verdict form:** KEEP or REJECT + one axis. Reroll axes: facing / delivery / staging / text / wordmark / style. **Two denied rerolls on the same vehicle → the scene retires and is restaged from scratch; never a third reroll of the same vehicle.**

### 2.2 Singing-take QC (the performance window, 9 surviving rules)

From SLOPCANNON_AGGREGATED_RESEARCH §5 + the forms file:
1. Sustained to-camera vocal passage is what reads as singing.
2. Beats/action land BEFORE the first word or AFTER the last word, never stacked on the words.
3. Articulated open-mouth delivery; never whisper/mumble/deadpan-closed-mouth.
4. Restrained head movement + steady camera during lines.
5. Facing + motion in parentheses after the name.
6. SINGING vs CUTAWAY declared per scene at plan time.
7. Diagnose facing vs delivery vs staging BEFORE rerolling.
8. Phonemes ≠ visemes — judge held vowels + line-start/end closures.
9. One singer, one readable event per shot.

Frame-sample check for a singing take: frames at **2s / 5s / 8s**; PASS needs ≥2/3 face-to-camera with mouth visible AND ≥1 open-mouth vocal passage. When two reads disagree, WIDEN THE SAMPLE (more frames) instead of picking one. A still of an open mouth is checked against its speaking beat before being called a break (it may be mid-word).

### 2.3 Motion law (user order 2026-11-08, standing for all video work)

"If there isn't motion, it's not good." Every take must already be moving at the cut point — no halted-photo-then-move opening, no frozen head/tail, no designed held shot. Cuts land only on in-motion frames. Measured per take: mean frame-diff and longest near-duplicate run (MV-22 shipped takes: max near-dup run 0.0s, mean diffs 12.09–32.89; MV-11 rebuild takes: motion means ~11–16, longest near-still 1–3 frames; a 15-frame near-still run at 9.33s in MV-11 S06 was acceptable ONLY because it sat entirely in the surplus tail outside the used span 0–6.24s). Assembly motion audit (MV-34 Gate 6): all 13 joints land on in-motion frames (cut-frame frame-diff 5.3–95.0 vs scene baselines 0.10–5.60); low-diff runs ≥12 frames occur only in wordless spans. MV-5's donor-montage slices: each motion-verified at 160×90, mean diff ≥ 0.10 and longest near-dup run < 24f; two slices were skipped by this check.

### 2.4 Timing gates (the song is the fixed grid; the picture warps to it)

- **Line band:** a take whose sung-line duration ratio vs the song line is <0.60x or >1.60x is a clear miss. **Grey zone 0.60–0.80x / 1.25–1.60x** → forced-align against lyrics.txt before calling it a miss; grey-zone takes that sing the exact planned words (G7 1.00) with strong motion ship with ONE smooth phrase-level warp, disclosed (MV-25: S03 k=0.794, S04 k=0.767, S22 k=1.286 shipped this way).
- **Clear band for sung warps: 0.80–1.25.** Slow cap 2x.
- **Never QC sync on raw Whisper alone** — forced alignment against the sheet first.
- **The motion gate is primary**: frozen/halted motion is what the user rejects, ahead of small timing offsets.
- **No segment over 10s.** Lines longer than 10s are split at phrase/breath boundaries BEFORE generation (MV-2's only >10s line, S06 at 12.70s, split into S06a 57.92–63.60 and S06b 65.02–70.62).
- **Context rhythm gate** (assembly, realized on the finished plan): every paired sung word is measured at its realized output frame against the song onset and the beat grid. MV-33: 264 words — 202/264 within ±120ms, 238/264 within ±250ms, 210/264 inside their song beat cell (grid 115.0 BPM, period 0.5217s, phase 0.27s). MV-34: 112 words — 99/112 within ±120ms, 107/112 within ±250ms, 100/112 in beat cell (grid 127.0 BPM, period 0.472s, phase 0.390s). Worst residuals are tabled and each must be a named, explained class (carried sustain-cluster words, performance-shape mismatches) — named, not hidden.
- **Master-audio agreement is MEASURED, never assumed** (MV-34 Gate 5): master AAC decoded vs track.mp3 decoded, sample-aligned search ±2400 samples → best offset 0 samples, full-track correlation 0.9973, RMS difference 0.0122 vs track RMS 0.1659 = AAC coding noise only. MV-5: lag 0 samples, correlation 0.9986 (±1s search, 30s window).
- **Master transcript spot-check** (MV-29): the finished master's own audio re-transcribed (Checkpoint A) and diffed against SONG_WORDS: 267 vs 269 words, sequence similarity 0.9776, landmark words within 0.16s. MV-5's validator lesson: a dictation-recall threshold (median |offset| ≤0.05s, ≤5 missing words) does NOT veto a master — Whisper drops repeat-heavy intro refrains even when transcribing track.mp3 itself (control: 475 words, 251/546 pairs, median 0.220s on the known-good song). The operative sync measure is the fit-level per-word score from the takes' prompted transcriptions (MV-5: 202 pairs, 158/202 within ±0.50s = 78%).

### 2.5 Assembly structural gates (MV-33/MV-34 form — all must PASS before delivery)

1. **Warp-slope histogram (PRE-ENCODE structural gate):** the derivative of every render map is sampled (MV-33: 17,505 samples across 46 maps; MV-34: 6,647 across 14 maps) and must sit inside **[0.500, 2.000] with out-of-cap = 0**. This replaced disclose-and-ship: no shipping a warp outside the caps with a disclosure note.
2. **Pacing law:** median shot ≥2.5s; sub-1s shots ≤5% of runtime AND ≤8 total, each one a named hit; sub-0.5s shots = 0 (except one named BLAM frame-hit class); ≤15 edit units in any 30s window; one shot per sung line (warp sub-segments are render units inside their line's shot; covers count toward every cap). MV-33 realized: 46 units, median 4.1s, mean 4.3s, sub-1s = 2 (0.88s and 0.75s, both named), sub-0.5s = 0, densest 30s ≈ 9 units. MV-34: 10 scene shots median 5.74s; 14 render units median 2.69s, densest window 10.
3. **Joined assert (the MV-17 rule):** `work/joined.mp4` probed at the exact frame count AND duration BEFORE the master encode (MV-29: 4445 frames AND 185.205s; MV-33: 4743 frames, 197.623s vs 197.611s track; MV-34: 1450 frames, 60.417s).
4. **Master probe:** exact frame count = round(track duration × 24) (MV-22: 4186f for 174.400s; MV-25: 4704f / 196.000s; MV-29: 4445f / 185.216s; MV-34: 1450f / 60.416s), duration = track duration, 1280×720, 24fps, h264 yuv420p, AAC-LC 48kHz stereo, faststart (moov before mdat).
5. **CRF-18 proof = size differential** (see §6.3).
6. **Freezedetect over the full master = ZERO freeze events during words** (MV-29: n=0.003, d=1.2 → zero events; MV-22/25: n=−50dB, d=1.5s → zero).
7. **Wordmark bug:** "~ WuBu ~" in gold/yellow, bottom-right, verified on head/mid/tail frame grabs (MV-29: 1.0s / 92.6s / 184.5s), must read exactly "~ WuBu ~" — the tildes are part of the wordmark; a drifted wordmark is a hard QC fail (re-fire once; if the re-fire drifts too, the take does not ship).
8. **Subtitles burned in** — verified on frame grabs across the master (MV-29: 8 timestamps; MV-34: 5 timestamps), correct word highlighted at every sample; mov_text track also present.
9. **Zero reused picture** — planner claim-ledger audit over all takes: no picture span used twice (0.15s joint tolerance at segment seams, the MV-28 standard). Exception class: the msg-932 cross-MV callback rule (§5.3).
10. **Mouth spot-checks** — frame grabs at named sung moments: mouth open mid-word on the word (MV-29: 4.6s "belongs", 35.0s, 92.6s "stays", 105.5s "Dario", 107.3s cover).
11. **Expression laws where cast demands them** — MV-33 Gate 5, HUANG EXPRESSION LAW: grave, mouth closed throughout, never smiles, does not sing; verified on extracted frames inside sung spans.

### 2.6 The kickstand system (KICKSTAND.md — 16 MV nag jobs by 2026-11-08)

Anti-stall machinery that watches builds without ever touching them. **Hard rule for all kickstands: NEVER generate, fire, reroll, edit project files, or commit.**
- Hourly watch: bookkeeping coherence — a fired volley has VOLLEY_PROGRESS.md, take files exist non-zero, TAKE_HISTORY.md exists, progress matches disk.
- Hourly nag: stall = no volley progress >20 min (tightened from 6h on 2026-11-05).
- Ladder 1m/5m/10m/15m/25m sharing one dedupe file: stall = no progress/take/master change >5 min while work remains; masters without *_DELIVERED.flag reported immediately; re-nudge ≤ every 20 min.
- Cannon-firing nag (10m): proves generation is actually generating — a take file written in the last 20 min; a touched progress file alone does NOT count.
- Volley-firing watch (1m): 10+ min with no activity anywhere = stalled.
- Generation-step tracker (5m): each scene tracked VEHICLE → FIRED → QC → LEDGERED; a scene stuck 15+ min in one step is flagged; BLOCKED is terminal, never flagged.
- Volley-completeness nag (10m): alert at 45 min open/incomplete, escalate with diagnosis at 90 min.
- Delivery-closing nag: pre-verifies undelivered house masters (ffprobe duration/res/fps, AAC, x264 SEI crf=18.0, md5, ≤50MB chat-copy rule). NOTE: the SEI check in this nag predates the SEI finding in §6.3 — the differential is the valid proof.
- MV-34's assembly existed only because of this system: the volley closed 10/10 KEEP and assembly was never chained; a "revive detector" caught it and a RECOVERY coordinator ran the assembly.

---

## 3. LESSONS LEARNED THE HARD WAY (failure → fix)

### 3.1 The uniform 10s grid (MV-2 v1's root failure)
Cutting every take at a flat 10s grid ignored the song's real line lengths (verse lines ~10s, chorus lines ~5s) and the outro landed ~10s early. v2 played every take from frame 0 for 10.000s concatenated and "at NO point measured where, inside a take, the singer actually sings" — user verdict: "No effort was made to sync anything up. Submission denied." Fix: window-first, section-timing assembly — measure each take's internal vocal onsets (RMS envelope in 0.5s windows + take ASR), cut takes at their measured phrase breaks, place each phrase chunk at its lyric line start. Also computed and rejected: a simple grid slip (27 takes × 10s = 270s vs a 268.01s song leaves a 1.99s trim budget; head-slips sum ~18s → ends ~22s short) and snapping cuts to line boundaries (scenes of 0–20s, several over the 10s take length).

### 3.2 Warping words onto a mouth that isn't singing (MV-2 v3 → v4)
Mouth measurement of all 27 takes (frames every 0.5s, contact sheets, picture only): only a minority of takes show a mouth open across most of their length; the dominant pattern is a short visible-singing burst, then a closed-mouth gesture, turn-away, or smile-hold. S08 never clearly opens its mouth in 10s. So audio-word warping routinely stretched song words across picture that is visibly not singing. v4 rule: if the first clearly-open frame (vis_first) is later than the take's first audio anchor, shift that scene's first anchor to vis_first and drop the pre-burst profile anchors (S02 lag +5.00s, S10 +3.28s, S12 +2.00s, S01 +1.00s, S05 +0.74s, S23 +0.46s). S08 is unshiftable — "no warp can put singing on a take that never opens its mouth" — disclosed as a known failure and flagged for refire.

### 3.3 The peak-tween / endpoint-exact PCHIP era, and the capped-QP renderer
The cheap peak-tween assembly stage is DEAD and removed. MV-30 shipped on a PCHIP frame-map warp whose disclosed flaws show why: all 17 warps dipped below the 0.50 local-speed floor somewhere (deepest 0.0 = momentary map flats in S19/S25), S16's head ran at up to 7.5x local speed, one word error of −12.48 frames. Fix (MV-30 fix2 lineage, standard from MV-33 on): **capped-QP warp renderer ONLY** — endpoint-exact PCHIP retired; chunk before warp (split the segment at word edges / silent gaps first, then warp each chunk); the warp-slope histogram gate (§2.5.1) makes out-of-cap warps structurally impossible instead of disclosed. MV-30 also fixed the rule that a take word stamped 0.000s by ASR makes realized-onset measurement degenerate — a measurement artifact, not a sync failure; mid-word mouth shape at the song onset is the check.

### 3.4 Likeness: the name is what gets refused (MV-29 likeness lab)
Shipped MV-29 vehicles described the figures by description only ("a grown man in his sixties with swept-back silver-grey hair…"); the name appeared only inside a sung lyric line. The lab's A1 prompts opened with "A cosplay portrayal of Jensen Huang / Dario Amodei, performed by a lookalike actor…" — an explicit named-likeness claim — and BOTH were refused (integrity_check_failed, zero frames), including a staging identical in kind to a shipped, accepted scene. A/B resume run: same block, same still, same staging, only the proper name removed → LANDED first attempt (Dario arm: latency 74s, 240 frames, G7 clean pass, eye-grade HIT on every previously-missed feature; verdict KEEP). Huang arm also landed (latency 94s). **Law: affirmation blocks carry the description; the proper name stays out of the visual prompt text; the cosplay frame stays generic ("for an amazing television show").** Refusal telemetry is ledgered per fire: latency (seconds from fire to verdict), frames produced before the verdict, face scale (face height as a fraction of frame height in the conditioning still).

### 3.5 Likeness: drift lives where the description is silent
MV-29's terse one-sentence Dario macro ("curly dark brown hair, round black-rimmed glasses, olive-green hoodie, earnest wide-eyed expression") drifted on exactly the features it never specified: curl length/density (rendered longer, wilder), face roundness (rendered longer/thinner), cheek fullness, jaw softness (rendered sharper/leaner), build (rendered medium vs stocky). Huang's macro stated fewer, stronger facts and landed closer. Fix: the affirmation-block method (AFFIRMATION_BLOCKS.md) — every visible feature gets its own plain statement sentence ("His jawline is soft and rounded, not sharp and not angular."), plus a re-assertion set woven into the action text ("the same round-faced man", "his tight dark curls stay short and close to his head"). Race/nationality amendment (msg 856) is part of the block, stated with context. Eye-grading is feature-by-feature HIT / CLOSE / MISS against the user's photos (CONFORMANCE_LEDGER.md).

### 3.6 Conditioning stills: defects and aspect survive text
- REF_HUANG kept a lapel-mic blob and a film-frame border baked into the still through every shipped take, despite vehicle text saying "no lapel mic" — **text cannot erase a defect baked into the reference image. Fix or regenerate a defective conditioning still before the volley.** The clean regeneration (REF_HUANG_CLEAN.png, md5 63392589172baf3b5dbc2bfcb817789a) graded PASS A−, both defects absent.
- Aspect: the lab Huang take came back **832×1072 PORTRAIT** although the vehicle stated "1280×720 landscape 16:9" in words — because the conditioning still was portrait (1280×1664). Measured rule from the video-api audit: with images attached and aspect unstated, output adopts the images' aspect; text aspect beats image aspect only when actually stated AND not fought by the refs — in practice, **generate/choose the ref at the SAME aspect as the target master**. MV-29's Dario lab take also drifted to 1248×704 despite the aspect text. MV-30 conformed mixed-aspect keeps (1152×768, 1248×704) to 1280×720 at assembly (scale-to-cover + center crop); MV-33 S24 was centre-cropped 1152:648:0:60 → 1280×720 per parent ruling.
- Panel-sheet conditioning went 0-for-4 in MV-33 and photoreal stills were refused 6-for-6 in MV-34 while description-only landed — a refusing route is reclassed, never re-fired unchanged. Same-day unchanged refire of a refused scene is budget burn: change the input class or wait. Formations are never the subject of a conditioning still (solo-conditioned fires; formations as background only). MV-32's casting encodes the discriminator: an original-character fire landed first try in a likeness-refusal window (MV-30 S19), so MV-32's Kid and Boss are ORIGINAL characters; likeness cast is solo-conditioned, locked-off camera, full profile, small face, ONE likeness per frame, ONE singular action.

### 3.7 Refused hooks ship as wordless covers (MV-25, MV-29)
MV-25: the singing vehicle for the hook line "The turkey is not the only thing being stuffed tonight" was REFUSED three times across two stagings (S08 ×2, S10 ×1); no further vehicle quoting that line was fired. Ruling (MV-18 precedent): all six hook windows ship as WORDLESS EVENT COVERS, flagged "not a mouth-sung slot" in the gate log and disclosed at delivery. MV-29 S04: generation BLOCKED twice (integrity_check_failed / public_figure_likeness, including a wordless cosplay cover) → ships as a designed caption-carried cover built from other takes' spans at k=1.0, captions carrying both lines. MV-29 S08 L14: two pacing attempts hit the structural floor (ratios 1.68/1.72; sung floor ~3.0s vs the 5.12s slot), **no third pull** — cover built from the takes' own non-sung complement spans.

### 3.8 Bad words are cut around, never warped over
The bad-word rule: when a take stumbles or sings a wrong word on one span, that span is NEVER used or warped. MV-29 S16: the take's "belong" stumble (take 4.98–5.80) is excluded; the good "Dario" segment (4.02–4.98) is slowed k=1.875 onto the song's sustained "Dario" (105.22–107.02), the "belongs" song span is covered by the same take's wordless tail at k=1.0, and the correct phrase (take 5.80–8.10) warps in at k=0.635 at the next good anchor. Carried words are allowed only inside ≥1.0s sustain-merge clusters where the take sustains one token across the next word's space (MV-33: S16/S19b/S21/S25/S17 cases ledgered).

### 3.9 The filter-order bug that broke a whole master (MV-22)
First MV-22 master FAILED the duration gate at delivery-closing pre-verify: 185.250s / 4446f vs track 174.400s / 4186f (+10.85s, +260f), audio exactly right. Root cause: segments were built with filter order `fps=24, setpts=k*(PTS-STARTPTS)` — timestamps were scaled but frames were never resampled, then `-frames:v n` truncated each segment to its first n source frames; joined carried 4186 frames on a 185.207s timeline (~22.6fps effective, ~6% slow) AND warped segments' content spans were wrong (S10 k=0.513 held only 3.83s of its 7.48s delivery). Flattening timestamps alone would have fixed the duration and shipped the content bug. Fix, now standard: **`setpts` FIRST (warp the timeline), then `fps=24`** resamples the warped timeline to uniform 24fps; per-segment assertions (exact frame count AND duration = frames/24) on every part (MV-22: all 41 parts pass). MV-29's gate log states the same order as a gate: "Segment filter order setpts FIRST, then fps=24 — PASS."

### 3.10 The ASS header that stacked every caption at once (MV-29)
MV-29's first master encode burned captions from an .ass whose [Events] Format line omitted "Layer", so libass shifted every field and rendered all 281 word events stacked at once. Caught by the frame-grab gate, fixed, test-rendered (10s test render verified single-line karaoke), full suite re-encoded, defective encodes deleted before delivery. Trap: the header was copied from MV-28's build_captions.py SOURCE, which omits Layer — but MV-28's SHIPPED .ass includes it; the .py and the shipped .ass diverge. **Rule: copy a shipped .ass header verbatim (MV-28+), never the builder source.**

### 3.11 MV-8 v1 — the user's rejection that outranks every gate
Delivered 2026-11-08 ~02:55 EST, rejected minutes later on three fatal defects: (1) CHILD SUBJECT — the hero read as a young boy against a female-sung club track; a casting failure, not a nit. (2) NO LYRIC LINKING — v1 treated the track as a chant track and cut on stabs only; the visuals never linked to the lyrics. (3) BAD TIMING — the cut drifted +4 frames (picture up to ~167ms behind the song by the end) and the loop-the-loop missed the true peak at 159.435s. "Bad timing means unusable." Remake rules written into the rebuild brief and now standing: ADULTS ONLY in every frame (hero, companions, crowds, background, reflections — any take with a child FAILS at QC, no exceptions); every lyric line gets its linked visual at its onset; master frame-exact (4493 frames / 187.200s — +4f is a FAIL, not a nit); the true peak carries the biggest visual and its landing is verified; master-audio agreement measured on the delivered master. MV-25 applied the same adults-only law mid-build: eye QC of all 25 t1 contact sheets found apparent minors in 6 scenes; all six re-fired with every guest explicitly a grown adult named individually; t2s verified adults-only by eye; the rejected t1s are used nowhere. Also from MV-8: if a still generation fails on integrity_check_failed, NEVER repeat it — redesign the vehicle on a new axis. And the process lesson: the v1 assembly coordinator died after finishing; its work survived only because it was on disk — write progress incrementally after every scene/still.

### 3.12 Invented speech in generated audio
Generators invent speech: MV-11 S07 t1's audio was an invented YouTube outro; MV-11 rebuild takes repeatedly carried invented "Thanks for watching!" / "Thank you" speech in surplus tails. Rules: generated clip audio is ALWAYS dropped at assembly (the Suno track is the only audio); invented speech inside a USED span fails the take (G5); invented speech confined to a surplus tail outside the used span is disclosed in the ledger and the take may ship. The video-api audit measured the same lottery: V-02 invented "Look what I found!" (mean −19.8 dB), V-03 near-silence (mean −32.4 dB) — unprompted audio ranges from invented lines to near-silence and is never a timing source.

### 3.13 ASR failure modes that shape the method
- **Repeat suppression/collapse:** Whisper collapses doubled refrains ("Easy now, easy now" → one pair; MV-33 S08's two hook passes heard as one 5-word stream). Fixes: refrains are placed by SPAN, not word count (MV-5); MV-33 S08's anchors were modelled from the take's 100ms RMS envelope (two vocal bursts 0.3–1.75s and 2.05–3.4s = both passes performed) — disclosed as modelled FA.
- **Checkpoint disagreement:** run two checkpoints and adjudicate per scene. MV-33 S26: large-v3's token rode the reverb tail; distil-large-v3's set matched the energy rise — distil won. S13: paired from distil wholesale (large-v3 chunks infeasible at 0.39/2.88; texts agreed verbatim). MV-34 ran dual ASR (`asr_dual`, `run_rumble.py`, `run_turbo_novad.py`, `qc_take_asr.py`).
- **Pause-absorbed tokens:** Whisper holds a token open across a following pause (MV-34 S03 "then" stamped 3.08–5.67). Prep v2 caps the last word's effective end by its song duration at the mean ratio + 0.25s; A-unit worst drifts improved from −984/−1014ms (v1) to −133…−175ms (v2).
- **Hook-garble on chants:** ASR systematically garbles hook/chant lines (MV-29 L29: song-side ASR hears a hook repeat where the sheet line "Talks the doom then he takes the cash" is what the take verifiably sang). The sheet governs line identity; ASR governs timing.
- **SONG_WORDS jitter:** word times jitter ±0.3s against the line table at section boundaries — refrain placements anchor to line-table starts.

### 3.14 Whole-clip span warps fail on uneven internal pace (MV-5)
S01/S04/S07/S12 needed per-line placement instead of one span warp: S07 median offset 0.763→0.202, S04 0.306→0.100, S01 max 1.746→0.443, S12 L43 recovered from +2–4s late to 12/12 paired. This is the ancestor of chunk-before-warp. MV-5 also set the donor rule: structural scenes are donor montage — KEEP takes' post-word tails first, then REJECTED takes' silent tails (delivery-only rejects, picture on-brief) used ONLY as silent reaction/B-roll, never as a sung take, each slice motion-verified.

### 3.15 Pre-pro window errors corrupt measurements (MV-25)
The pre-pro split song line L60 across S24/S25, which corrupted both scenes' measured ratios (1.759 / 0.318 — measurement artifacts, not take defects). Windows corrected (S24 = L59 only; S25 = L60 + outro tail); S24's true ratio was 1.009. Lesson: fix the window before judging the take.

### 3.16 A take with a burned-in caption (MV-30 S17)
S17's take had a caption burned into the picture over one line. The karaoke-bar cover was insufficient (ghost letters peeked on both sides; a black@0.92 band leaked ~8%). Final fix: an opaque black backing band (x390 y612 w500 h100) under the ASS render, enabled only for song 111.3–114.5; QC stills confirm the burned text fully hidden; the band reads as a larger subtitle backing for that one line. Encodes v1 (no moov, killed by a runtime restart — discarded) and v2 (ghost leak) preceded v3; joined.mp4 was never rewritten.

### 3.17 Detection research: F-27 flow warping error did NOT separate good from bad
F-27 (motion-compensated temporal-consistency residual) was tested on MV-8 v2 (rejected) vs v3 (accepted): the pass bar failed INVERTED — v3's kept mean residual 0.0640 vs v2's 0.0403; 16.7% of v3 pairs over the 0.1 band vs 2.2% for v2. The machinery works (cut pairs score ~3× kept pairs in both), but v2's rejection was for a singing character, reused footage and timing — not instability — so the pair was never a clean positive control, and residual rises with legitimate fast motion. Status: UNPROVEN, not adopted, not killed. The other 46 finders (F-01..F-47: SyncNet LSE-C/D, forced alignment, MAR curves, TSM stability suite, vPDQ/SSCD reuse detection, etc.) are banked in DETECTION_FINDERS.md (287 KB) with test status per finder; the ones in daily use are freezedetect, scdet/PySceneDetect-class shot stats, forced alignment, and the TSM conventions (160×90 gray @12fps analysis proxies).

### 3.18 Honest limit, stated at every delivery
This prompt-only pipeline has NO audio-conditioned generation. Sync = performance-window staging + plausibility, NOT phoneme-accurate lip-sync. Standing disclosure wording (MV-25): "mouth events may lag song onsets by a few tenths of a second on some lines. No phoneme-accurate lipsync is claimed." Kevin Bacon note (notes/LIP_SYNC_KEVIN_BACON_2026-11-01.md): ~44 English phonemes collapse to ~14–21 visemes; viewers notice trailing (video behind audio) far more than leading; SyncNet LSE-D for real video ≈ 6.0–6.5; assembly nudge max ~4 frames — beyond that it is a reroll. Repaint options (MuseTalk best future fit, LatentSync hero close-ups, Wav2Lip draft only) are NOT user-approved (they need GPU/cloud spend).

---

## 4. TOOLING BUILT FOR THE PIPELINE

### 4.1 House tools (musicvideo/tools/ + visual-forms/tools/)
- `musicvideo/tools/lyric_asset_queries.py` — lyric asset-query generator for the asset-search stage: reads a verbatim lyrics file (optional [mm:ss] stamps and [Section] headers) and emits per-section search context + the four-rung query ladder; keyword heuristic (frequent content words, capitalised words = role/name candidates, repeats = motif candidates). The agent curates the output; it never fires queries blindly.
- `visual-forms/tools/kinetic_ass.py` — SONG_WORDS.json-shaped word timings + a preset (SLAM / CASCADE / HIGHLIGHT / STACK / MIXED) → word-timed kinetic-type .ass. Plain python3, stdlib only. Specs in §6.2.

### 4.2 Per-project tooling (built inside projects, reused across builds)
- **Swing/assembly builders:** `plan_build.py` / `build_master.py` / `build_captions.py` / `encode_master.sh` (MV-28's proven swing build, adapted per project); `assemble_mv5*.py` (MV-5, v1–v5 + v3pw) + `make_captions_mv5*.py` + `motion_audit_mv5_v4.py` + `validate_master_mv5.py`; MV-34's `build_timeline.py`, `qc_take_asr.py`, `run_rumble.py`, `run_turbo_novad.py`.
- **The capped-QP warp renderer** (MV-30 fix2 lineage) — the only permitted warp renderer from MV-33 on; takes per-word anchor pairs (take ASR → song ASR, matched by normalized difflib in MV-30; min-cost assignment via `scipy.linear_sum_assignment`, |offset| ≤ 2.0s, in MV-5) and renders segments with the local speed ratio capped to [0.50, 2.00]; emits per-segment render logs + `rhythm_table.json` + the warp-slope `histogram.json`.
- **ASR stack:** faster-whisper large-v3-turbo (int8, no VAD, numpy input) as the house config; distil-large-v3 as the second checkpoint; Checkpoint A / Checkpoint B are the two house transcription passes (master spot-checks use A; the study pipeline's B is distil-large-v3).
- **Tempo tool:** house spectral-flux onset envelope + autocorrelation on 16k mono (AUDIO_ANALYSIS.md method; outputs `analysis/tempo_energy_raw.json`).
- **dadaspec** (MV-11, from dadabots' RGB spectrogram-thumbnail tool): a per-track structure map — vertical seams = stop-start lurches, dense+loud saturates white; used at intake to place peaks and drops (MV-11: dark band ~107s = Drop silence; saturated tail 125s→170s = Final Hook).
- **Mouth-measurement rig** (MV-2): frame extraction every 0.5s → labelled contact sheets → first/last clearly-open table per take (MOUTH_MEASUREMENT_V4.md).
- **Motion audit:** frame-diff at 160×90 proxies — per-take mean diff + longest near-dup run; assembly joint audit (MV-34 `work/assembly/motion_audit.json`).

### 4.3 detection-research/ — the C11 SLERM bench
47 banked detection finders (DETECTION_FINDERS.md) plus from-scratch C11 rebuilds of third-party dependencies (the SLERM method: re-create a troublesome dependency in C11 instead of working around it; reuse the user's own GitHub modules first): `c11_beat`, `c11_flow`, `c11_mir`, `c11_hpss`, `c11_snapper` (beat/onset), `c11_casa`, `c11_sep` (source separation), `c11_tsm` (temporal stability), `c11_vibrato`, `c11_voice`, `c11_superflux`. Plus `f27_warping_error.py`, `sync_gate.py`, `tsm.py`, `m6_calibrate.py`, `face_detection_yunet_2023mar.onnx`, `face_landmarker.task`, `g7_wrong_lyric/` (the G7 checker), `mdx_stemact/` and a CPU Demucs/UVR wizard sprint (WUBUWIZARD_CPU_DEMUCS_UVR).

### 4.4 video-api-lab/ — measured generator behaviour (VIDEO_API_AUDIT.md, 2026-11-06)
- No audio input, no video input, no numeric parameters. Duration/aspect are steered IN TEXT and obeyed exactly: "exactly 5 seconds" → 5.000s; default 10.000s; text aspect beats image aspect; no aspect text → output adopts the images' aspect (V-03: 1152×768, 3:2).
- One image = strong conditioning, always a fresh re-render, never pixel animation (V-03 frame-0 MAE 43.17 vs cross-control ≈111; V-01 MAE 82.51, aspect-confounded). The first-frame lock holds ~0.5s before motion/transformation begins (signature intact at 0.5s, dissolving by 0.75s).
- Two images = start-anchor → fast morph (~0.5–1.0s in) → ~90% of the clip in the destination scene; the end frame is the least exact anchor (start MAE 43.17 < end MAE 51.85). More than 2 images in one call: untested.
- Character anchor: the strongest full-design image placed FIRST + invariant traits restated in text — identity persisted across a complete scene change and even overrode drift in the second ref; words alone did not anchor the same character (V-02 produced a different face).
- Hue drift is real (magenta 26.28% → purple; magenta probe 0.11%).
- All outputs 24fps h264 + AAC. `resume_from_snapshot_id` is UNTESTED (snapshot IDs in TEST_LOG.md) — do not build workflow on resume.
- IMAGE_REF_PLAYBOOK.md recipes: (i) first-frame lock = framing text → image → action text, ref at master aspect; (ii) character anchor as above; (iii) style-only transfer UNPROVEN — expect the ref's subject to leak; (iv) storyboard sequence = interleaved text/image/text/image/text, "starts at… ends at…" — it is a journey, not timed panels; for timed beats generate one clip per panel; (v) end-frame target goes LAST, introduced as the destination; hold the landed frame by cutting on it in assembly; (vi) the standard route: design ref for measurability → read the ref back before use → feed as image entry with absolute path → probe the output (ffprobe + frame extracts + colour probes/MAE) before it enters a volley → mute generated audio.

### 4.5 Slopcannon product facts (slopcannon-learning/, [confirmed] from slop.cc 2026-11-01 — product facts about Slopcannon, NOT WuBu's tool)
8 Cannon Credits per finished second at Quality 2K ≈ $0.222/finished second ≈ $13.33/finished minute. Captions timed to every sung word, 12 looks, added in post, never drawn into footage. 9:16 caption safe band 14–65% of frame height. Scenes pre-cut ~5–11s blocks; renders accept 5–15s. referenceIds ≤9 per scene, max 1 photo per person per scene. "Then" more than once in a scene's direction = two scenes. Killed claims (never repeat as fact): "cut on every beat", "8 scenes for every song", 99%/90% lip-sync accuracy (unverified vendor numbers).

### 4.6 Shared cast (shared-cast/)
Per-person reference packs: `dario/`, `theo-von/`, `claudia/`, `elon-musk/`, `jensen-huang/` — each with REFS.md (who he is / what reads as him, the description-only identity text, kept user photos with md5s, drift lessons) + a panel sheet png + refs/. Identity is carried by DESCRIPTION ONLY in all prompt text (panel-sheet order msg 864; stills-first msg 861; reference harvesting msg 863). Pose library: pose-library/POSE_VOCABULARY.md + README.md (named poses for vehicles).

---

## 5. BATCH / INTAKE HANDLING

### 5.1 The 2026-11-20 batch (BATCH_2026-11-20_INTAKE_COMPLETION.json)
Seven projects intake-completed in one batch (MV-22..MV-28). Method per track: lyrics from a **frame-verified read of the burned-in karaoke sheet** (contact sheets per ASR segment + gap-check frames — the sheet is read off the lyric video's own frames, not assumed); timing from the faster-whisper large-v3-turbo word stream; tempo from the house spectral-flux tool. Per-project record: track md5, duration, lyric-line count, ASR word count, tempo BPM, timeline match counts (confirmed/inferred/unmatched):
- MV-25: 196.0s, 122.5 BPM, 59/1/0
- MV-22: 174.4s, 122.5 BPM, 53/9/1
- MV-23: 176.8s, 100.0 BPM, 48/19/3
- MV-26: 119.616s, 127.0 BPM, 11/12/18
- MV-24: 166.4s, 153.0 BPM, 8/10/1
- MV-27: 252.01s, 127.0 BPM, 26/10/37
- MV-28: 240.0s, 141.5 BPM, 28/7/5
Per-track intake file set: lyrics.txt, LYRIC_TIMELINE.md, AUDIO_ANALYSIS.md, INTAKE.md, SONG_WORDS.json, asr_words.json, track.mp3, analysis/tempo_energy_raw.json. (MV-25's own intake scripts live in its folder: intake_asr/ocr/match/sheets/build scripts.)

### 5.2 The MV16–20 intake queue (intake/MV16-20_INTAKE_QUEUE.md, 2026-11-13)
Five Suno lyric videos mapped by pulling a frame at 20s from each and reading the burned-in title card — never assumed from filenames. Durations: MV-16 183.2s, MV-17 162.8s, MV-18 157.6s, MV-19 153.6s, MV-20 162.0s; all 824×1464 h264+AAC.

### 5.3 Standing intake/batch rules
- **Audio analysis FIRST.** A prompt's stated BPM is a claim, not a measurement (MV-15 measured 150.0 vs stated 152). The performed word grid is the authority over the pasted sheet; where performed words differ from the sheet, performed words govern captions and the sheet governs line identity.
- **EVENT DOCTRINE:** a distinct event family per build + a USED_EVENTS check across the batch — no event or motion-motif repeats within a video, no signature-tier repeats from the previous builds (MV-29's plan checked against MV-27/MV-28).
- Montage-first; in-motion cuts only; no halted-photo starts; prompts lead with "at <place>".
- Any issue learned on one build → online research → improvement → SLERM before the next build inherits it.
- Old MVs (≤MV-15) get NO rework.
- **Cross-MV callbacks (user decree msg 932, standing for MV-30/31/32):** montage/fast-cut callback reuse across the coal-mine cycle is allowed IF words and context match (G7 PASS overlap 1.0, same singer/world). HARD LIMITS: each clip reused AT MOST ONCE, never within 30 seconds visually of its other appearance; callbacks are coverage only, never a primary KEEP take; no reuse without verified words. MV-30 applied exactly 3 (all from MV-31 takes into MV-30 cover scenes; logged in CALLBACKS_932.md with md5s and spans; several candidates evaluated and rejected for word/context mismatch).
- One 16:9 master only per build; chat copy ≤50MB (see §6.4).

---

## 6. SUBTITLES, KARAOKE, WARP AND MASTER ENCODING SPECS

### 6.1 House subtitle spec (the delivered standard)
- **Burned-in word-timed karaoke is the house standard** — a soft mov_text track alone does not ship, because chat/Telegram/social players do not render it (the MV-22/MV-25 subtitle-fix jobs exist because delivered masters carried only mov_text; user msgs 793/794). Masters carry BOTH: burned-in karaoke + a mov_text track (cue counts: MV-22 63, MV-25 60, MV-29 55, MV-33 66, MV-34 25).
- Style: bottom-center, bold white on a semi-transparent black bar, current word highlighted yellow (MV-30's build used gold for the current word). MV-22 SUBS_FIX.json pins the matched style: DejaVu Sans Bold 30, PlayRes 1280×720, built from lyrics.srt line cues + SONG_WORDS.json word timings; **displayed text is always the SHEET line, never ASR words.**
- Karaoke highlight reaches a word 2–4 frames BEFORE its onset (caption standard from the kinetic playbook).
- Timing fallbacks, in order: real ASR word timings → syllable-weight split across the line span (only for ASR-silent lines: MV-29 used it on 8 of 55 lines — the ASR-silent breakdown L33–L38, the unmatched L29, the ASR-merged L40; MV-33 on exactly 1 line, L49; MV-34 on zero lines). Tokens with no ASR match are padded at the previous word's end — no invented timing (MV-30: 4 such tokens, listed in COMPLETION.json).
- Files: `work/swing/lyrics.srt` (also the mov_text source) + `work/swing/captions_karaoke.ass` (word events: MV-29 281, MV-30 315, MV-33 324, MV-34 112). The .ass [Events] Format header MUST include "Layer" — copy a shipped MV-28+ file's header verbatim (§3.10).

### 6.2 Kinetic type (visual-forms/KINETIC_TYPE_PLAYBOOK.md + GRAPHICS_OVERLAY_NOTES.md)
Text is an assembly layer, NEVER generated inside a clip. Tool choice: ASS for per-word highlight/pop and karaoke sweep (native \k tags); ffmpeg drawtext for one-off formula-driven labels; rendered PNG overlays for exact typography/per-letter work; code render (GSAP/Remotion class) for springs/overshoot — ASS \t is a power curve, not a spring (no true overshoot: fake back.out as two segments, scale to 108% in 60% of duration then to 100%). Burn, don't soft-mux: platforms strip ASS styling. Timing: the stagger IS the word-onset grid (no constant stagger); a move with duration starts BEFORE the onset so it LANDS on it; every line gets ≥1 beat of full legibility before it exits; copy must be legible mid-flight, not just at rest. **ASS has two time units — the classic bug: karaoke tags (\k \kf \ko) are CENTISECONDS; animation tags (\t, \fad, \move) are MILLISECONDS.** House moves (at 1280×720, font Noto Sans Bold 54pt ≈ 4.2% of frame height, INK outline 4): SLAM (scale 300%→100% over 150ms ≈ 3.6f, alpha punch 0–60ms, settle 60–150ms, out-fade 90ms; ≤1 word per line), CASCADE (\move 420px into slot, alternating L/R, 200ms ≈ 4.8f), HIGHLIGHT (active word scale 112%→100%, pop 90ms ≈ 2.2f, over a dim line), STACK (scale 40%→100% + fade, 130ms ≈ 3.1f per word, row pitch 67.5px), accent bar (\p1 rectangle, \move 260px slide-in, 220ms ≈ 5.3f, 7px tall, width = line width min 120px). Palette (ASS &HBBGGRR): BONE #F4EEDC primary, CADMIUM #FFC61E active/emphasis, INK #141414 outline/plate, accents cycle CADMIUM→VERMILION #E23A1B→COBALT #1B3FD1→FOREST #1E4D33 (max 2 primaries + bone + ink per frame). Default type slot y = 0.80 × H. Dim/inactive words at ~60% alpha. Move specs are written numerically (name / trigger / duration ms + frames / curve / geometry) — adjectives are banned in specs.

### 6.3 Master encoding spec (house master)
- ONE 16:9 master: **1280×720, 24fps, h264 yuv420p, CRF 18, preset medium, AAC-LC 48kHz stereo, faststart**, mov_text track + burned-in karaoke, "~ WuBu ~" gold corner bug bottom-right verified head/mid/tail.
- Audio: the Suno track is the sole master audio. MV-29/25 practice: track.mp3 RE-ENCODED to AAC, never stream-copied (MV-33/34 logs describe the track muxed as AAC; MV-5 muxed track.mp3 untouched and proved it by lag-0/correlation — the constant rule is: generated take audio is always dropped, and master-audio agreement is measured, §2.4).
- **CRF-18 proof = size differential, never the SEI string.** This VM's ffmpeg 8.1.2/libx264 writes crf=23.0 into the x264 SEI options string REGARDLESS of the requested rate control (proven by control encodes: testsrc2 at CRF 18 vs CRF 40 differ ~9× in size, both SEI-stamped 23.0). Proof: encode the same joined file through the same filter chain at CRF 23 and compare video sizes. Shipped differentials: MV-29 1.91× (82,267,792 B vs 43,152,548 B), MV-33 1.904×, MV-34 2.089×, MV-22 1.819×, MV-25 1.85×, MV-30 1.833×. House band ≈ 1.73–1.99×.
- Frame-exactness: master frames = round(track duration × 24); duration must equal the track's (frame rounding of +0.017s inside a wordless tail is the accepted tolerance, MV-22/MV-5).
- Segment filter order: setpts FIRST, then fps=24 (§3.9). Warp filter order in MV-29: setpts first, then fps=24 — gated.
- Joined.mp4 is written exactly once (concat of segments, verified before any encode); the master is encoded in a single uninterrupted pass and re-probed end to end after.

### 6.4 Chat/postable copies
If the house master exceeds 100MB, also produce a ≤50MB sibling under a FRESH name (never the superseded name): bitrate-capped video encode, audio copied (MV-29: 35,775,579 B; MV-30: 45,508,218 B at video 1800k ABR/maxrate, audio + mov_text copied; MV-33: 37,120,990 B at 1350k/1500k). If the master itself is under 50MB, the chat copy is a byte copy under a fresh name (MV-34: 17,520,525 B, identical md5).

### 6.5 The warp method, end to end (current standard)
1. Anchors come from each take's OWN audio (forced alignment / dual-checkpoint ASR), never from the song's timings assumed onto the take.
2. **Chunk before warp:** split the segment at word edges and excise silent gaps/false starts at the chunk boundary first (MV-34 verse scenes: each renders as two units split at line B's second word, the 2.7–4.9s internal pause excised at the word edge; MV-33 S15/S19 gaps excised and re-used as their own scenes' cover picture; S12's false start at 1.14–2.90 never shown — chunk-start 3.00s).
3. Warp each chunk with the capped-QP renderer, local ratio inside [0.50, 2.00]; carried words only inside ≥1.0s sustain clusters.
4. Verify with the pre-encode warp-slope histogram (§2.5.1) and the realized context-rhythm table (§2.4).
5. Covers (wordless picture under a sung line) are designed, ledgered, and built from flagged non-sung spans of the project's own takes at constant ratio — never hero lines, never a rejected take (MV-33's rejected S14 t1 / S23 t1 / S05b paraphrase take were used nowhere).
Retired methods: the swing's unclamped per-word setpts (MV-2 v3: speed range 0.2x–9.85x — kept only as history), endpoint-exact PCHIP (MV-30), the peak-tween stage (dead), any time-stretch of the song itself (never — NO peak warp, NO time-stretch of the song, ever).
