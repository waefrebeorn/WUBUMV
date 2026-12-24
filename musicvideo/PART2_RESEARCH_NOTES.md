# Part 2 research notes — what the online check found, and what it changed

Checked 2026-12-04, for the Part 2 handoff message (`HANDOFF_MESSAGE_PART2_FOR_MV_AGENT.md`). Every claim below is marked: [PUBLISHED] = stated by the source; [VENDOR] = a maker's own claim about its product, not independently verified; [OURS] = matches or extends WuBu's own measured production record in `THE_WUBU_MV_PLAYBOOK.md`.

## 1. The Suno-to-video workflow, as the outside world does it

- Lock the exact final track version before storyboarding; any extension, re-generation, or mix change after visuals are built invalidates the visual decisions [PUBLISHED — Renderforest guide]. Matches our intake md5 rule [OURS].
- WAV is the better master source when available; MP3 usable [PUBLISHED — Renderforest, Suno help as cited there]. **Adopted in Part 2 §5.**
- Review the first cut by song section, not shot by shot; the storyboard/preview pass is the cheapest place to catch a wrong look before the full render [PUBLISHED — Renderforest; Atlabs]. **Adopted in Part 2 §5.**
- The four recurring failure points of the multi-tool pipeline: the singer's face changes between shots; nobody is actually singing (singing to your vocal is a separate lip-sync step, done clip by clip); clips last seconds while the song lasts minutes (~36 generations for 3 min at 5 s a shot, plus re-rolls); the cut ignores the beat (the model does not know where the chorus starts) [PUBLISHED — MusicMV workflow guide]. **Adopted as Part 2 §1.**
- Sources:
  - https://www.renderforest.com/blog/turn-suno-song-into-music-video
  - https://musicmv.ai/blog/ai-song-music-video-workflow
  - https://www.atlabs.ai/blog/blog-how-to-turn-a-suno-song-into-an-ai-music-vide
  - https://wavespeed.ai/blog/ai-guides/how-to-turn-suno-song-into-music-video

## 2. Character consistency

- The style-block / action-block split: a locked block (physical details down to a mole or lip shape, exact clothing fabric and cut, lighting, palette, hair length/texture/part) pasted identically into every prompt plus the reference image, with only the action block changing per shot — reported to cut the regeneration rate from ~60% to under 15% on multi-shot commercial jobs [PUBLISHED — madebysaira CharacterConsistency toolkit, a practitioner's own case numbers]. Independently confirms our frozen identity canon [OURS]. **Adopted as Part 2 §2.**
- Reference pack: front-facing clean portrait (face fully visible, good light, no filters, no sunglasses), plus three-quarter and full-body angles; the same set for every shot in a scene [PUBLISHED — StartupsIntel reference workflow; Caspelle guide]. Mouth closed/neutral in the reference gives lip sync more to work with [PUBLISHED — WaveSpeed guide]. **Adopted in Part 2 §2.**
- Image-to-video: prompt the motion only — re-describing the image confuses the model; flaws in the input still (blurry hands/faces) get worse once it moves, so fix the still first [PUBLISHED — Google Veo best practices and Runway guide, as rounded up by Soundverse]. Start/end frames fix where a shot begins and lands; the prompt describes only the journey. "The further a clip runs from its first frame, the more the model invents — keep clips short and start each new shot from its own key frame" [PUBLISHED — Caspelle]. All match our chaining and stills-first rules [OURS]. **Adopted in Part 2 §2.**
- Sources:
  - https://github.com/madebysaira/CharacterConsistency
  - https://startupsintel.com/articles/consistent-characters-ai-video-reference-control
  - https://caspelle.com/guides/kling-veo-runway-character-consistency

## 3. Prompt construction

- The vendor guides (Kling, Veo, Runway, Sora — read via a 2026-11-19 roundup of each maker's own guide) converge on one slot order: subject → action → setting → camera → light → style [PUBLISHED]. Matches our house prompt build [OURS].
- One focused moment per short clip; one action and one camera move; shorter clips follow instructions more reliably, and two 4-second clips cut together can beat one 8-second clip [PUBLISHED — Veo best practices; Sora guide].
- Concrete nouns over adjectives; avoid counts (video models are not sensitive to numbers); avoid quotation marks so the model does not render text on screen [PUBLISHED — Kling guide; Veo best practices].
- For image inputs, name the character and paste one fixed description unchanged into every prompt [PUBLISHED — Veo best practices]. **All adopted in Part 2 §3.**
- Source: https://www.soundverse.ai/blog/article/prompt-engineering-techniques-ai-video

## 4. Lip sync — the honest landscape

- General-purpose generators do not perform word-level sync to an arbitrary track. In one music-video-specific comparison, word-level accuracy scored: Freebeat 9/10, Veo 7/10, Kling 6/10, Pika 6/10, Runway 5/10, Luma 3/10 [PUBLISHED — comparison table at thatericalper.com; the dedicated tool's top score is its home category, treat the general models' low scores as the signal]. Runway has no music lip-sync system — the mouth approximates singing without tracking words; Luma has no lip-sync feature [PUBLISHED — Freebeat's tool tests; a competitor's page, but consistent with the comparison table].
- Dedicated phonetic-analysis singing tools claim ~90% lip-sync accuracy across 100+ languages [VENDOR — Freebeat's own figures]. They are paid subscription services → closed under our never-pay law [OURS]. **Conclusion adopted in Part 2 §4: the WuBu generate-then-align pipeline (take's own audio → DTW → capped warp → ear test) is the correct architecture for a free/CPU production, not a workaround.**
- Evaluation criteria worth stealing for take judgement: first-pass accuracy, identity stability, language readiness, and what a retry costs under the tool's metering [PUBLISHED — Freebeat test methodology]. **Adopted as the three-score take judgement in Part 2 §4.**
- Guides recommend isolating the vocal stem and using a front-facing image for lip-sync passes [PUBLISHED — MusicMV]. We already separate the vocal with Demucs for alignment [OURS]; Part 2 extends it to every sync judgement.
- Sources:
  - https://freebeat.ai/articles/6-most-efficient-ai-tools-for-character-singing-in-2026-tested-for-first-pass-accuracy-identity-stability-and-language-readiness
  - https://freebeat.ai/articles/what-is-the-best-ai-music-video-generator-with-lip-sync

## 5. Karaoke / subtitle numbers

- Reading speed: 17 characters per second is the conservative standard; comfortable band roughly 14–17 CPS; ~20 CPS is the ceiling [PUBLISHED — Netflix Timed Text conventions as applied by the Lyric Line Splitter tool; SubtitleForge guide].
- Line length: ~32 characters is the karaoke norm (28–34); the Netflix ceiling is 42 characters per line; BBC guidance ~37; max 2 lines [PUBLISHED — same sources].
- Cue duration: minimum 5/6 s (~0.83 s), maximum 7 s [PUBLISHED — Netflix limits].
- Place caption starts slightly BEFORE the vocal onset — around 50–100 ms — so the eye registers the text [PUBLISHED — Syncara SRT guide]. At 24 fps this is 2–4 frames, exactly our house highlight lead [OURS].
- Break at clauses/breath punctuation, never mid-word; merge orphan fragments into neighbours [PUBLISHED — Lyric Line Splitter; TranscriptAI].
- **Adopted as the completed spec in Part 2 §7.**
- Sources:
  - https://www.altftool.com/tools/all/lyric-line-splitter
  - https://www.syncara.org/blog/30-day-srt-mastery-guide
  - https://www.sky-scribe.com/en/blog/ai-song-translator-real-time-subtitles-for-karaoke

## What the research did NOT change

- No outside source contradicted a playbook law. The never-pay and CPU-only laws close the dedicated lip-sync tools the research surfaced; that is recorded here so the next agent does not re-litigate it.
- Vendor accuracy claims (~90% sync) were NOT adopted as numbers — only as a reminder to measure our own takes (Part 2 §8, last exhibit).
