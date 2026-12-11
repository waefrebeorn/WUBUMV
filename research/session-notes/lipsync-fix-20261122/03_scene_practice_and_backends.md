# LIPSYNC FIX WAVE — ANGLE C: How the scene actually does word-sync + repaint backends, measured

**Date:** 2026-11-22 · **Angle:** C (scene practice + native audio-conditioned models + repaint backends)
**Question:** How do the creators who actually ship synced AI music videos do it — and if a repaint lane is ever approved, which backend, on what evidence?
**House constraint that frames everything:** WuBu's generator takes prompt text (+ optional still) only. It accepts **no audio file, no word timings, no lip-sync parameter**. Every finding below is graded against that fact.

**Standing caution (unchanged):** the "~99% lip-sync" figure attributed to Bone remains **UNVERIFIED** — no reviewed source states it, including this pass. It is never cited as fact anywhere in this document.

---

## 0. TL;DR

1. **Nobody in the winning scene syncs by prompt text alone.** Every working pipeline gives the model the actual audio (server-side scene-audio slicing in Slopcannon; an uploaded track in Kling's Lip Sync tool, Hedra, MiniMax H3, Seedance) **or** measures sync after generation and selects/warps against the measurement. Prompt-only sync — our current modality — is the one approach with no successful practitioner behind it; the scene treats it as a staging aid, not a sync mechanism.
2. **The selection side is now a measured discipline, not eyeballing.** A productized QC skill (Hypernatural's `hn4a-lipsync-check`) runs SyncNet + face tracking on *every* take before picking it, measuring mouth lag every 0.2 s and flagging *drift spans* — it exists because a whole class of takes "starts in sync and drifts" (it names MiniMax H3 lip-sync output running 3–5% slow). That drift class is exactly our per-word warp's home turf — and it is measurable *before* assembly instead of discovered at the ear gate.
3. **Repaint backends, measured:** LatentSync is the sync-accuracy leader among commercially clean open models (HDTF Sync-C **8.9**, Apache-2.0, 512×512 face at v1.6, 18 GB VRAM). But on **stylized/cartoon faces** — our cast — its generation success rate collapses to **35.56%** in the OmniSync paper's AIGC benchmark, where OmniSync scores **87.78%**. MuseTalk is the fast, MIT-licensed fallback with the weakest raw sync (LSE-C ~6.5–6.9) and a documented failure to keep the mouth still in silence. Wav2Lip, VideoReTalking and Sonic are **license-disqualified** for shipped work.
4. **Verdict:** (a) adopt-now — add SyncNet lag-curve measurement + Bone's offset/drift/wrong-phrase diagnosis taxonomy to take QC, and formalize hero-line budgeting; all free, no new generation modality. (b) A repaint lane **is worth proposing to the user**, with a two-horse test (LatentSync 1.6 vs OmniSync) on one flat-cartoon take, per the test protocol already written in the skill — because the stylized-face number, not the headline LSE-C, is the number that decides it for us.

---

## 1. What the winners actually do — creator practice, sourced

### 1.1 Bone / Slopcannon (primary sources)

Bone's own Director's Wiki lip-sync page (slop.cc, updated 2026-09-30) plus the Slopbot Q&A already in our notes (Q1–Q49, 2026-11-01) give the clearest statement of the house method WuBu rebuilds:

- **The generator hears the song.** Slopcannon's architecture cuts **scene audio on the server** and pairs each scene with its actual audio slice and a timed plan (word-timed lyrics, exact spans). The vincitamore hermes-slopcannon plugin — a wrapper over the hosted service, MIT, read by WuBu 2026-11-03 and re-fetched in the 2026-11-22 prompt-arts pass — confirms the same mechanics from the client side: `slopcannon_produce` uploads, the server cuts scene audio, builds the timed scene plan, renders scenes (first scene gated for review, then parallel renders), and is resumable with a never-buy-a-scene-twice rule. **The sync comes from audio conditioning + the timed plan, not from prompt prose.** Our adaptation kept the plan discipline but cannot replicate the audio conditioning — the skill already states this plainly; this pass confirms there is no published Bone technique that closes that gap with text.
- **Sync is judged by vocal readability, tri-state** (Slopbot), not phoneme accuracy — a performance/readability standard, evaluated on the take.
- **A diagnosis taxonomy before any reroll** (Wiki, "Diagnose before rerolling"): check a clear consonant near the beginning and another near the end. Whole performance displaced by a similar amount → **offset** problem. Mismatch that *grows* → **timing/speed** problem. Timing roughly right but the mouth performs a *different phrase* → **wrong-performance** problem; "revising the performance generation is more relevant than sliding the audio." Named common mistakes: assuming word timestamps guarantee phoneme-level animation; **shifting audio to disguise an incorrectly generated phrase**; reusing a take after changing its source passage without re-checking.
- **Performance preparation:** choose the exact audio passage before generating; decide who is visibly performing (sung / spoken / voiceover / cutaway); use a shot where the mouth can be evaluated (profile, hand over face, severe blur, fast head turn all "complicate both generation and review"); keep the master soundtrack and the clip's source window together — changing the soundtrack later can invalidate a good take. The Wiki's example direction is a medium close-up, mouth visible, head movement restrained, camera steady — the same staging our skill mandates.
- **Singing is not evaluated like speech:** "Singing adds held vowels, breaths and exaggerated articulation, so a short spoken line and a sustained note should not be evaluated in the same way."

Sources: https://slop.cc/wiki/lip-sync · ~/memory/people/bonegpt.md · ~/memory/people/vincitamore.md · ~/workspace/research_notes/video-generation-timing-methods-20261103-0233/report.md §5

### 1.2 The Suno→video creator workflow (Kling-based)

The most-replicated public workflow for Suno songs (BizCrown Media's complete tutorial, and consistent with Kling's own tool design):

1. Generate a **base video** first (image + prompt for movement).
2. Open Kling's **Lip Sync** tool on the generated clip and **upload the trimmed song snippet** as the dubbing track ("Add Speech" → generate).
3. If the line exceeds the per-clip limit, split the audio and generate the lip-sync in halves.

That is: generation-side staging, then **audio-driven repaint of your own generated take** — the two-stage pattern (generate for look/motion, repaint for sync) that the whole scene converges on. Nobody in this workflow expects the base generation's mouth to be the final mouth.

Source: https://bizcrownmedia.com/complete-ai-music-video-tutorial-suno-kling-capcut/

### 1.3 The professional studio pattern (Kult Studios, Nov 2026)

Kult Studios' AI music-video production guide is the most explicit statement of professional practice found in this pass:

- **"A few sung close-ups, chosen well. The key lines of the chorus and lyric, not the whole song."** Sync effort is budgeted to hero lines; everything else is coverage.
- **Coverage for the rest:** "Wide shots, profiles, hands, backs, details, the world around: shots that don't need perfect lip-sync."
- **"The isolated vocal, in pieces. Work phrase by phrase on the vocal stem, not on the full mix."**
- **"Frame-level checks. On hard consonants, B, P and M, any delay shows immediately."** (The bilabial check — the same consonant-anchoring Bone's Wiki prescribes.)
- **"Model audio off. In the edit, the only track is the song's master."**
- Generate **longer than needed** (handles for choosing the cut on the beat); generate **chorus hero shots first**, then links; cut on the beat against the final master, never a provisional mix.

Source: https://kult-studios.com/en/blog/videoclip-musicale-ai

### 1.4 The automation end of the scene (dedicated Suno-video tools)

Freebeat (the category leader among dedicated tools) starts from a Suno link, extracts the audio, analyzes BPM/beats/sections/energy, **transcribes lyrics with word-level timing**, plans ~120 shots, and renders a beat-synced full-song video with lip sync. SunoMV, Neural Frames (stem-driven) and Kaiber occupy the same niche. The market's convergent architecture — *analyze track → word timings → shot plan → audio-conditioned or measured sync* — is Slopcannon's architecture. It is also a control trade: these tools offer nothing like scene-by-scene reroll discipline.

Source: https://freebeat.ai/articles/best-ai-music-video-generators-for-suno-songs-in-2026-dedicated-tools-vs-runway-kling-and-pika

### 1.5 Selection-side measurement is now productized (the key new finding)

Hypernatural publishes an agent skill, `hn4a-lipsync-check`, whose entire job is take selection by measurement:

- SyncNet + MediaPipe face tracking, run locally; measures **mouth lag every 0.2 s** against the target audio, with a tolerance band (defaults: 90 ms late / 150 ms early), flags **sustained out-of-tolerance spans**, and **names the words spoken in each flagged span**.
- Stated purpose: "Use on every lip-synced take before picking it." Stated catch class: "lip-sync drift that a duration check or a quick watch misses, **such as H3 Max lips running 3 to 5% slow**" — i.e., even a native audio-conditioned model's output drifts measurably, and the fix loop starts from the lag curve, not from vibes.
- A maintained `syncnet-python` package (PyPI) exposes the same measurement (per-crop AV offset in frames, confidence, min distance; "detects 1-frame offsets with high confidence").

This is the missing instrument in our pipeline: we currently measure take *word times* (Whisper) and warp from them, but we never measure **mouth-vs-audio lag over time** on the take itself. The lag curve is what distinguishes Bone's three failure classes mechanically: constant lag = offset (shift), growing lag = drift (warp), low confidence everywhere = wrong performance (reroll/cover).

Sources: https://app.hypernatural.ai/skill/hn/hn4a-lipsync-check · https://pypi.org/project/syncnet-python/0.2.0/

### 1.6 The three-strategy taxonomy (synthesis)

| Strategy | Who does it | Mechanism | Available to WuBu today? |
|---|---|---|---|
| **Generation-side audio conditioning** | Slopcannon (server scene audio), Kling native audio / Lip Sync tool, Hedra, MiniMax H3, Seedance, Freebeat | Model hears the actual track (or its own generated audio) and performs to it | **No** — our generator takes no audio input (verified; §2) |
| **Selection-side measurement** | Hypernatural QC skill, SyncNet tooling, Kult's frame checks, Bone's consonant diagnosis | Fire takes → measure lag/offset/confidence → pick, shift, or reject before assembly | **Yes** — pure QC addition, no spend |
| **Post-side correction** | Our per-word warp (house method); repaint backends (§3); Kling Lip Sync as hosted repaint | Warp the picture to the song, or repaint the mouth from the song's vocal | Warp: yes (current). Repaint: **gated on user approval** |

---

## 2. Native audio-conditioned models — what actually accepts an external song track

Verified per model. "Accepts the track" means *your existing song file* drives the performance — not that the model generates its own audio.

| Model | Accepts an external song/audio file? | How | Duration / aspect | Notes for our use |
|---|---|---|---|---|
| **Kling — native audio generation** (2.6 Pro, 3.0 Omni, 4.0) | **No** | Generates its *own* dialogue/singing from quoted lines in the prompt, in the same pass | 5–10 s (2.6 Pro), up to 15 s (3.0), 3–30 s (4.0); 16:9 available; 1080p | Sings, with tone-accurate lip-sync per Kling — but to *its* generated audio, not to a Suno master. Unusable as our performance source; the audio would be a different performance of the song. |
| **Kling — Lip Sync tool** (AI Human) | **Yes** | Upload a video clip + an audio file (voiceover **or singing file**) or TTS; re-renders the mouth to the audio | Clip ≤ **60 s** per the web app; talking-head framing | This is a hosted **repaint** of your own generated take — the BizCrown workflow's sync stage. The realistic hosted route if a repaint lane is approved but local GPU is not. |
| **Hedra Character-3** | **Yes** | Still portrait + audio file (required); audio sets words *and* length | Up to **10 min** per Hedra's own model page (older third-party reviews say 60–90 s — Hedra's current spec page governs); 540p/720p/1080p; 16:9 available; $0.05/s at 720p | Explicitly built for **singing** as well as speech, phoneme-aligned lip motion, works on illustrated/cartoon portraits. Limits: image-driven only (no existing-video repaint), upper-body framing, limited body motion, audio quality drives results (clean vocal advised). A *performance-generation* lane, not a repaint lane. |
| **Runway Act-Two** | **No** (not directly) | Driving **performance video** + character image/video; transfers the driving video's movement, expression **and audio** | Up to 30 s; 1280×720 16:9; 24 fps; 5 credits/s; Standard plan+ | The audio channel exists only inside a filmed human performance. There is no way to feed it a song track alone. Not a route for us unless a human performs every line on camera. (Runway's standalone Lip Sync tool availability remains **conflicting** in secondary sources — UNCONFIRMED, per the skill's standing correction.) |
| **MiniMax H3** (open weights, Aug 2026) | **Yes — reference audio** | Ref2VA checkpoint accepts up to 9 images / 3 videos / **3 audio files** per request; community ComfyUI workflows drive lip-synced singing I2V from a reference image + reference audio | 4–15 s clips; 24 fps; ~768p short side (2K module not open-sourced) | **Runs locally** (ComfyUI day-zero support; int8-pruned ≈19.5 GB diffusion file; community low-VRAM paths exist). Caveats: H3 synthesizes its *own* output audio — the reference conditions the performance, it is not the output track (fine for us: master audio is the song regardless); measured community caveat — H3 lip output can run **3–5% slow** (drift class, §1.5); license is a Community License — commercial use allowed under $20M revenue, **geographically restricted** (US/EU/UK/KR). |
| **Seedance 2.5** (Dreamina) | **Yes — audio references** | Accepts up to 10 audio clips as generation references | 30 s per pass, multi-round extension | Secondary-source reporting (guide, Oct 2026), not yet verified against ByteDance primary docs — treat as promising, unverified in detail. |
| **Wan2.2-S2V-14B** (open weights) | **Yes** | Image + audio (+ optional pose video) → audio-driven cinematic video | 480p/720p; **80 GB VRAM** for the stock single-GPU command | Apache-2.0. A generation lane (photo→performance), not a repaint; compute footprint is datacenter-class. |
| **Dedicated tools** (Freebeat et al.) | Yes (whole-song) | Song link/upload → full video | Whole song (≤6 min, Freebeat) | §1.4 — automation without scene-level control. |

**Bottom line for §2:** external-track audio conditioning exists and is mainstream — but every route is a *different generator or a hosted service*, i.e. a new lane needing its own user go-ahead, exactly as the skill's escalation ladder already states ("Audio-driven lip-sync, Kling multi-shot, Seedance timestamps, and performance capture are the honest escalation ladder… each needs its own user go-ahead"). Nothing in this pass contradicts that ladder; MiniMax H3 is the one addition — it is the only external-track model that could run **on our own compute** with no per-generation fees.

Sources: https://docs.imagine.art/ai-models/video/kling-2-6-pro · https://kling.ai/blog/kling-video-3-omni-native-lip-sync-audio-guide · https://www.atlascloud.ai/blog/tips/kling-ai-lip-sync · https://www.hedra.com/models/video/hedra/character-3 · https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two · https://neuralspace.pro/en/blog/minimax-h3-local-run/ · https://www.patreon.com/TheLocalLab/posts/youtube-video-h3-175871499 · https://purposewithpresence.com/blog/best-ai-video-generator-for-suno-songs.html

---

## 3. Repaint backends, measured

"Repaint" = take an existing generated take + the song's vocal, regenerate the mouth/lower face (or, for InfiniteTalk, the performance) so the lips match the song. All numbers below are **published** figures; §3.3 explains why they must be compared carefully.

### 3.1 The table

| Backend | Method | Sync (published) | Face region | Compute | License | Singing / music-bed evidence |
|---|---|---|---|---|---|---|
| **LatentSync 1.6** (ByteDance, 2025) | Latent diffusion inpainting, Whisper audio features, SyncNet-supervised training (TREPA) | **Sync-C 8.9 on HDTF** (its paper; Wav2Lip 8.2 in the same eval); FID 7.22, FVD 162.74 (vs Wav2Lip 304.35) | **512×512** (1.6; 1.5 was 256) | 18 GB VRAM (1.6); 8 GB (1.5); 25 fps pipeline | **Apache-2.0** ✅ | Trained on speech (HDTF/VoxCeleb2). Silence test 0.81 (mouth mostly stills in silence). **Stylized-face success only 35.56%** (§3.2). Feed it a vocal stem — its Whisper front-end expects a dominant voice. |
| **OmniSync** (NeurIPS 2025 spotlight) | Diffusion transformer, mask-free, flow matching | LSE-C 7.31 on HDTF (below LatentSync's 8.05 in the same table — LatentSync's SyncNet loss inflates its own judge metric); best FID/FVD/CSIM in its table | Full-frame DiT (no fixed crop published) | Diffusion-class GPU; code public | Code released; **license not verified in this pass — check before any use** | Built for "universal" sync incl. AI-generated video: **87.78% success on stylized characters**, 97.40% overall generation success on its AIGC-LipSync benchmark (615 videos: real, stylized, non-human). User study: lip-sync accuracy 3.92/5, best in table. |
| **MuseTalk 1.5** (Tencent, 2025) | Single-step latent inpainting (not diffusion) | LSE-C **6.53** (its paper, HDTF) / 6.8–6.9 in others' evals — weakest of the three; best FID (6.43–6.52) and CSIM (0.86) | **256×256** | Real-time 30 fps+ on V100; ~8 GB; runs (slowly) on 4 GB fp16 | **MIT** ✅ ("available for any purpose, even commercially") | **Silence test 0.68 — worst**: mouth keeps moving without speech, i.e. it infers lips partly from visual context. Under a song's instrumental gaps that means mouthing through non-vocal spans unless gated by vocal activity. Human-eval lip accuracy lowest of the compared set (3.14/5) despite highest picture quality (4.34/5). |
| **Wav2Lip** (2020) | GAN + SyncNet discriminator | LSE-C 7.46–7.89 depending on eval; LSE-D 6.386 (beats real LRS2 video's 6.736 — see §3.3) | **96×96** | ~6 GB, fast | ❌ **Non-commercial** (trained on LRS2; README prohibits commercial use) | The historical baseline. Disqualified on license and resolution regardless of score. |
| **VideoReTalking** (2022) | 3-stage: expression-neutralize → lip edit → enhance | LSE-C ~7.05–7.7 across evals | Medium | Slow, multi-stage | ❌ **CC BY-NC-SA 4.0** (non-commercial) | Disqualified on license. |
| **SadTalker** (2023) | 3DMM coefficients + neural rendering, **image+audio** | n/a as repaint (it is not one) | 256 or 512 face model | ~6 GB; runs on modest hardware | Code Apache-2.0; weights inherit upstream (SD 1.5 OpenRAIL-M, research-only components) ⚠️ | Animates a still photo; cannot repaint an existing take. Not a candidate for the repaint lane. |
| **Sonic** (Tencent, CVPR 2025) | Audio-driven portrait animation, global audio perception, **image+audio** | Highest Sync-C / lowest Sync-D on HDTF + CelebV-HQ **in its own paper**; user study +45% lip-sync preference vs prior SOTA | Portrait-scale | Medium | ❌ Weights non-commercial; commercial use via Tencent Cloud API only | Notable: explicitly evaluated on **singing and rap** inputs, long-audio stable. But it is a photo animator, not a repaint — and license-blocked for shipped work anyway. |
| **InfiniteTalk** (MeiGen-AI, Aug 2025) | Sparse-frame video dubbing on Wan2.1-I2V-14B — regenerates lips **plus head, body, expression** | No LSE-C published in sources reviewed (a third-party blog's "1.8 mm lip error" is unverified vendor-adjacent copy — not relied on) | 480p / 720p full frame | 14B-class; low-VRAM path via Wan2GP; ComfyUI via Kijai's WanVideoWrapper | **Apache-2.0** ✅ | The only open V2V option that re-performs the whole body to new audio, unlimited length. Costs: full diffusion pass per clip, camera motion re-rendered "not identically" per its README, image-mode color drift past ~1 min. Heavier than a mouth repaint; changes more of the take than a repaint should. |

### 3.2 The number that matters most for WuBu: stylized faces

Our cast is flat cartoon / illustrated. The OmniSync paper's AIGC-LipSync benchmark (615 AI-generated videos: real humans, stylized characters, non-human entities) is the only published evaluation that isolates that case:

| Method | Overall generation success | **Stylized-character success** |
|---|---|---|
| LatentSync | 74.96% | **35.56%** |
| OmniSync | 97.40% | **87.78%** |

LatentSync's headline LSE-C crown is earned on photoreal speech (HDTF). On stylized faces it fails to produce a usable result roughly two times in three. Any repaint test we run must therefore be judged on **our** face type — which is precisely what the skill's existing repaint-test protocol already demands (one flat-cartoon take, sung line, ear/Whisper + frame gate). This pass upgrades that protocol from "test LatentSync/MuseTalk someday" to a **two-horse test: LatentSync 1.6 vs OmniSync**, because the published evidence says the LSE-C leader is the *less* likely of the two to survive our cast.

### 3.3 Metric caveats (read before quoting any number above)

- **LSE-C/LSE-D are SyncNet scores, and SyncNet is beatable by its own students.** Wav2Lip — trained against a SyncNet discriminator — scores *better than real footage* on LSE-D (6.386 vs 6.736 for real LRS2 video). LatentSync's sync confidence collapses from 8.9 to 4.6 when its SyncNet supervision is removed. High LSE-C partly means "pleases the judge it trained against."
- **Numbers are only comparable inside one paper's evaluation.** Wav2Lip's HDTF Sync-C is 8.2 in LatentSync's eval and 9.054 in another. The table above attributes every figure to its own eval for this reason.
- **Human judgment disagrees with the metric ranking.** In the KIT user study, the best model by human sync rating (3.92) was not the LSE-C leader; Wav2Lip rated 2.91 with a top-tier LSE-C. DeepForgeHub's 2026 comparison concludes LSE-C/LSE-D "should not drive procurement" and proposes the **silence test** (does the mouth stop when the audio does?) as the best one-shot veto — MuseTalk 0.68, LatentSync 0.81, best-in-class 0.93.
- **All of these benchmarks are speech.** Singing is a documented harder case: sustained vowels break speech-trained sync assumptions (VocaLiST, Interspeech 2022, studies exactly this transfer gap), and the singing-avatar literature (MusicAvatar, SynSinger) exists because speech pipelines underperform on songs — MusicAvatar's core design move is *decoupling* the vocal stream (drives lips) from the BGM stream (drives rhythm/expression) because feeding the full mix naively degrades both. Practical consequence, unanimous across creator and research sources: **repaint input = isolated vocal stem, phrase by phrase** — never the full mix.

### 3.4 Where repaint beats warping — and where it doesn't

**Repaint wins** when the take's *performance* is wrong in ways time cannot fix: mouth shapes that never form the line's visemes, a take whose pacing is outside warp caps (our structural class — GAP-B at 0.438x, S12 at 0.258x, S11, S02 were all abandoned to coverage precisely because no warp lands them), and any slot where the mouth must articulate a line it visibly does not say. Warping retimes a performance; it cannot create articulation that was never generated. That is the entire structural-slot backlog's shape.

**Warping wins** when the performance is right and only its timing is off (the grey band) — it is free, local, preserves the take's exact look, and carries no license/compute baggage. Repaint also loses when: the face is small, profile, occluded, or fast-turning (every backend's documented weak case — and Bone's "shot where the mouth can be evaluated" rule in mirror image); the character is heavily stylized *and* the backend is LatentSync-class (§3.2); or the span is non-vocal (silence-test failures mouth through gaps).

**The honest framing:** repaint is not a replacement for the warp pipeline; it is the missing treatment for the one class the warp pipeline provably cannot treat — structural slots currently shipped as covers. The question for the user is narrow: spend GPU/cloud on a measured test for that class, or keep covering it.

Sources: https://uncensoredvideolab.com/news/latentsync-wan-s2v-phoneme-lip-sync-latency-audit-2026/ · https://voxbooster.com/blog/audio-driven-facial-animation-lip-sync-statistics-2026/ · https://en.papernotes.org/NeurIPS2025/image_generation/omnisync_towards_universal_lip_synchronization_via_diffusion/ · https://huggingface.co/papers/2412.09262 · https://arxiv.org/pdf/2410.10122 · https://deepforgehub.com/lip-sync-models-report-2026/ · https://jutsustudio.com/blog/open-source-lip-sync/ · https://tomodahinata.com/en/blog/ai-lip-sync-talking-head-model-selection-guide-2026 · https://arxiv.org/html/2411.16331v1 · https://huggingface.co/spaces/renjunok/InfiniteTalk2-test/blob/d527c51b8383a2e75b86d118d0f0c1025752a52a/README.md · https://www.isca-archive.org/interspeech_2022/kadandale22_interspeech.html · https://dl.acm.org/doi/10.1145/3805622.3810854

---

## 4. Bone-specific: anything beyond the unverified claim?

- **The Director's Wiki lip-sync page** (§1.1) is Bone's substantive published sync writing found in this pass: performance preparation + the offset/drift/wrong-phrase diagnosis taxonomy + the three named mistakes. It describes targets to review, "not a guarantee of accurate generated mouth shapes" — Bone's own text makes no accuracy percentage claim.
- **Slopbot Q&A (already in our notes):** lip-sync tri-state judged by vocal readability; scenes cannot be split/merged/retimed inside the service; pre-cut 5–11 s, renders 5–15 s. No drift threshold or numeric sync gate is published.
- **The hosted architecture is the method:** server-cut scene audio + timed plan + first-scene review gate + never-buy-twice (vincitamore plugin, §1.1). There is no published Bone prompt trick that substitutes for the audio conditioning — the "sauce" is the pipeline shape, which WuBu already mirrors minus the one input our generator cannot accept.
- The snail-post / "99%-from-90%" claim: **still not located in any source, including this pass. UNVERIFIED — never cite.**

---

## 5. Recommendations

### (a) Adopt now — practice changes for the warp pipeline (no new spend, no new modality)

1. **Add SyncNet lag-curve measurement to take QC.** For every singing take, run SyncNet (the maintained `syncnet-python` package or the reference implementation) against the take's own audio: record global AV offset + confidence and the lag-over-time curve. This converts three things we currently eyeball into numbers: (i) **take ranking** — when several takes of a slot exist, the min-|offset| / max-confidence take is the warp candidate; (ii) **failure classification** — constant lag → shift; growing lag → drift (per-word warp's exact input); low confidence throughout → wrong performance (reroll or cover, never warp); (iii) a **drift figure per take** to sit beside the time-ratio we already record. This is Bone's diagnosis taxonomy made mechanical, and it is the Hypernatural skill's proven loop transplanted into our QC. (Internal measurement only; SyncNet weights are research-licensed — scores never appear in deliverables.)
2. **Formalize the bilabial spot-check.** Bone (Wiki) and Kult (frame-level B/P/M checks) independently prescribe the same cheap human gate: verify one clear bilabial near the take's start and one near its end against the song. Add it as a named QC row for hero lines — it catches the constant-offset class in seconds, before warp math is spent.
3. **Budget sync effort to hero lines, explicitly.** Kult's rule — a few sung close-ups chosen well, coverage for the rest — ratifies our structural-coverage practice and sharpens it into a *plan-stage* decision: mark hero lines in the cue sheet (chorus keys), spend rerolls and warp effort there, and plan coverage for non-hero sung lines from the start instead of arriving there after failed pulls. (Our pace-floor/structural rules already stop the waste; this moves the decision earlier.)
4. **Keep the vocal-stem discipline ready.** Every repaint and audio-conditioned route, and the research consensus on music beds, demands an isolated vocal, phrase by phrase. Our takes' *generated* audio is discarded today, but the *song's* vocal stem is the input any future lane consumes — having stems cut per phrase at plan stage costs nothing now and is the precondition for both the repaint test and any H3/Kling lane later.
5. **Do not adopt:** shifting audio to rescue a wrong-phrase take (Bone names it a mistake; our law already forbids warping the song — extend the same refusal explicitly to *sliding* it); evaluating sustained sung notes by speech standards (judge held vowels as performances, per Bone + VocaLiST).

### (b) Repaint lane — verdict: **worth proposing to the user**, as a bounded test

**Proposal shape (for the parent to put to the user):** one test, exactly the protocol already written in the skill — one short, front-facing, face-visible **flat-cartoon** take repainted to its isolated vocal slice, word-checked by ear/Whisper plus the frame gate, on a sung line. Two changes to the protocol on this pass's evidence:

- **Run two backends, not one: LatentSync 1.6 and OmniSync.** LatentSync is the measured sync leader (Sync-C 8.9, Apache-2.0, 512×512 face, 18 GB VRAM) but its stylized-character success rate is 35.56% against OmniSync's 87.78% — for our cast, OmniSync is the evidence-backed favorite despite the lower headline metric. (OmniSync's license must be verified from its repo before the test — unverified in this pass.) MuseTalk 1.5 is the fallback if neither diffusion backend runs on available compute: MIT, real-time, 256×256 — acceptable only with vocal-activity gating, given its 0.68 silence-test score.
- **Plausibility order stays the skill's:** GAP-B first, then S12, then S11 — the structural slots where warping provably cannot land and coverage is the current ship. A pass on GAP-B's class is worth real money; a pass only on an easy grey would not be (warp already treats greys for free).

**Explicitly not proposed:** Wav2Lip or VideoReTalking in any shipped path (license); Sonic (license + wrong tool class); SadTalker (wrong tool class); InfiniteTalk as the first test (Apache-clean and capable, but it re-renders the whole performance — a bigger change to a take than the test question asks, at 14B compute); Kling's hosted Lip Sync tool as the *test* vehicle (it is a legitimate production route later, but a hosted black box can't answer "does repaint beat warp on our faces" as cleanly as a local, inspectable backend — and it bills per generation).

**What would change if the test passes:** structural slots stop being automatic covers. The pipeline gains a third treatment — generate → measure → warp the greys, **repaint the structural sung slots**, cover only what fails both. That is the single largest quality lever this research wave found, and it is aimed exactly at the failures MV-2 documented slot by slot.

---

## 6. Source index (primary first)

- Bone / Slopcannon Director's Wiki, "What is lip-sync?" — https://slop.cc/wiki/lip-sync
- Runway help, Act-Two performance capture — https://help.runwayml.com/hc/en-us/articles/42311337895827-Performance-Capture-with-Act-Two
- Hedra, Character-3 model page — https://www.hedra.com/models/video/hedra/character-3
- Kling blog, VIDEO 3.0 Omni native audio guide — https://kling.ai/blog/kling-video-3-omni-native-lip-sync-audio-guide
- LatentSync paper page — https://huggingface.co/papers/2412.09262
- MuseTalk paper — https://arxiv.org/pdf/2410.10122
- Sonic paper (CVPR 2025) — https://arxiv.org/html/2411.16331v1
- InfiniteTalk README (HF) — https://huggingface.co/spaces/renjunok/InfiniteTalk2-test/blob/d527c51b8383a2e75b86d118d0f0c1025752a52a/README.md
- VocaLiST (Interspeech 2022) — https://www.isca-archive.org/interspeech_2022/kadandale22_interspeech.html
- OmniSync (NeurIPS 2025) paper note + benchmark tables — https://en.papernotes.org/NeurIPS2025/image_generation/omnisync_towards_universal_lip_synchronization_via_diffusion/
- UVL, LatentSync vs Wan-S2V metric explainer — https://uncensoredvideolab.com/news/latentsync-wan-s2v-phoneme-lip-sync-latency-audit-2026/
- Kult Studios, AI music video production guide — https://kult-studios.com/en/blog/videoclip-musicale-ai
- Hypernatural, hn4a-lipsync-check skill — https://app.hypernatural.ai/skill/hn/hn4a-lipsync-check
- syncnet-python (PyPI) — https://pypi.org/project/syncnet-python/0.2.0/
- DeepForgeHub, Lip-Sync Models Report 2026 (licenses, silence test) — https://deepforgehub.com/lip-sync-models-report-2026/
- JutsuStudio, open-source lip-sync comparison (licenses/VRAM, Nov 2026) — https://jutsustudio.com/blog/open-source-lip-sync/
- BizCrown, Suno + Kling + CapCut tutorial — https://bizcrownmedia.com/complete-ai-music-video-tutorial-suno-kling-capcut/
- Freebeat, Suno video generators compared — https://freebeat.ai/articles/best-ai-music-video-generators-for-suno-songs-in-2026-dedicated-tools-vs-runway-kling-and-pika
- MiniMax H3 local-run analysis — https://neuralspace.pro/en/blog/minimax-h3-local-run/
- Atlas Cloud, Kling Lip Sync tutorial (tool mechanics) — https://www.atlascloud.ai/blog/tips/kling-ai-lip-sync
- House notes: ~/memory/people/bonegpt.md · ~/memory/people/vincitamore.md · ~/workspace/custom-skills/slopcannon/SKILL.md (WORD-SYNC; repaint-test protocol) · ~/workspace/research_notes/video-generation-timing-methods-20261103-0233/report.md
