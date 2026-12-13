# Part 3 research notes — the singing/performance prompting check

Checked 2026-12-04, for `THE_SINGING_TAKE_GUIDE.md` and `HANDOFF_MESSAGE_PART3_FOR_MV_AGENT.md`. The question: why do generated characters stand around instead of singing, and what prompt craft makes them perform? [PUBLISHED] = stated by the source; [VENDOR] = a maker's claim; [OURS] = WuBu's own measured record (Slopcannon skill, video-api lab, production folders).

## 1. The line must be in the prompt, exact and quoted

- WuBu's generator synthesizes quoted speech verbatim — lab take V-01 performed the exact quoted line back (ASR p=0.994); with no speech instruction, output audio is a lottery between an invented line and near-silence [OURS — video-api lab audit].
- Dialogue guides for Veo 3.1 converge on the same rule from the other side: "A man says something about being late" produces improvised, mumbled speech; the exact line in quotes produces that line. Formula: [shot/camera] + [speaker] + [action] + [exact dialogue in quotes] + [delivery] + [ambience] [PUBLISHED — Magic Hour's Veo 3.1 dialogue guide; DreamDrive's Veo prompting guide].
- One visible speaker; describe delivery separately from the line; keep the action simple enough for the clip; do not bury the dialogue inside several unrelated actions [PUBLISHED — Magic Hour]. This is the published twin of WuBu's action-ordering law (business before the first word or after the last, never stacked on the vocal window) [OURS — Slopcannon vehicle construction].
- Word budget: an 8-second clip holds one line of roughly 6–12 words; count words against seconds — what you can say aloud in the clip's length is the most it will hold [PUBLISHED — Veo guides]. WuBu's production budget is the same shape: ~2.5 words/sec performed, ~13–15 words per loaded 10s unit [OURS].
- Frame the speaker's face: lip sync is only visible in medium shots and close-ups; in a wide shot the voice reads as off-screen [PUBLISHED — DreamDrive]. Matches WuBu's face ≥20% of frame height + medium-close-up-or-tighter singing framing [OURS].
- Sources:
  - https://magichour.ai/blog/how-to-prompt-for-speaking-in-veo-3
  - https://www.dreamdrive.ai/learn/google-labs/veo-3-prompting-dialogue-and-sound/
  - https://www.makeinfluencer.ai/guides/veo-3-prompting
  - https://frameport.ai/blog/veo-3-1-prompt-guide

## 2. Singing-specific prompting on the big platforms

- Kling's audio-synced models treat quoted dialogue as the lip-sync target; the language must be stated explicitly ("speaks in Mandarin Chinese", "narration in English") for accurate phonemes; a singing prompt is written as performance + manner: "A singer performs a pop chorus, upbeat tempo, clear pronunciation" [PUBLISHED — Kling 2.6 Pro docs via ImagineArt].
- Kling Avatar's own showcase performance prompts are direction, not description: "The female singer sings to the audience while looking confident, occasionally looking and smiling at the camera, hand on the microphone, natural movements on the arms, stationary shot"; "The singer sings earnestly, enjoying the stage with a smile, and her body movements sway naturally in coordination with the performance" [PUBLISHED — Kling AI Avatar release notes / user guide]. Note the recurring furniture: microphone in hand, gaze to camera/audience, body swaying with the performance, camera held.
- A full published Seedance performance prompt (a lip-sync fashion film) writes the performance in layers: an explicit lip-sync paragraph ("her lips, jaw, cheeks and subtle facial muscles should naturally follow the actual sung syllables, vowels, consonants, phrasing, breaths and pauses"), a continuous-motion paragraph ("she should never feel static: gentle swaying, head tilts, blinking, flowing hand gestures…"), and the non-vocal rule ("during instrumental or non-vocal moments, do not create random lip movement; let her naturally smile, breathe, blink") [PUBLISHED — mkanime.ai prompt corpus]. All three layers match WuBu doctrine: articulation clause, continuous performance, mouth-rest on non-vocal spans [OURS].
- Working prompt sets for singing photos-to-video (Tiny Desk generator, Wan-based) write performance as a sequence of facial beats: "They sing with their eyes closed, open them, smile at the band and point to the keyboard player" — the point lands AFTER the singing beats, inside a performance, not instead of one [PUBLISHED — Modelflare Tiny Desk].
- Avatar-prompt structure from KreadoAI (OmniHuman-based): Camera Movement + Character Emotion + Speaking State + Specific Action — the speaking state is an explicit slot in the prompt, not an implication [PUBLISHED — KreadoAI guide].
- Phoneme/viseme basics worth knowing when directing mouths: p/b/m bring the lips together; f/v bring the lower lip to the upper teeth; "oo" rounds the lips; lips moving during a pause reads as disconnected [PUBLISHED — Kling's lip-sync explainer].
- Sources:
  - https://docs.imagine.art/ai-models/video/kling-2-6-pro
  - https://kling.ai/blog/what-is-lip-sync
  - https://www.kling4.co/blog/kling-ai-music-video-2026
  - https://mkanime.ai/video-prompts/model-comparison-2087108348164673811
  - https://origin.modelflare.dev/features/tiny-desk-ai
  - https://www.kreadoai.com/article/kreadoai-movie-avatar-tutorial

## 3. Why image-conditioned takes go static

- Peer-reviewed paired test (Choi et al., KAIST): image-conditioned generation is more static than text-only at equal quality — Wan 2.1's dynamic degree dropped 18.6% vs text-to-video; high-frequency detail in the conditioning image locks the sampling trajectory early; low-pass filtering the input raised dynamic degree monotonically [PUBLISHED — via the video-api-mastery skill's 2026-11-22 fold]. This is the model-side explanation of the statue take. Softening the reference is a candidate reroll axis on WuBu's tool — NOT yet measured here, marked as an experiment in the guide, not a law [OURS].

## 4. What WuBu's own record adds (not found in the outside guides)

- The performance-window construction: exact line quoted at least twice, timed window, silent-mouth sentence for every other character, articulation clause, closure sentence after the final word [OURS — Slopcannon].
- The closed set of closed-mouth forms, the per-second mouth-state timeline, the timed off-screen form [OURS — Slopcannon].
- Non-lexical sounds spelled phonetically with behaviour (held notes, wails, chants) [OURS — Slopcannon A1].
- Emotion as muscle recipes; emotion labels banned as direction [OURS — Slopcannon BP-2].
- The MV-2 mouth census: 27 takes measured frame-by-frame; a minority sang across most of their length; one never opened its mouth in 10s; the standing rule that came out of it — no warp can put singing on a take that never opens its mouth [OURS — MV-2 production record].
- Mouth-openness (lip distance) is the only valid mouth-motion signal; frame-difference in a mouth box correlated with shuffled controls at r 0.93, above the true signal at r 0.698 [OURS — Slopcannon mouth-openness rule, 2026-11-13].
