# AutoMV: An Automatic Multi-Agent System for Music Video Generation

## WHAT THIS IS

"AutoMV: An Automatic Multi-Agent System for Music Video Generation" by Xiaoxuan Tang, Xinping Lei, Chaoran Zhu, Shiyun Chen, Ruibin Yuan, Yizhi Li, Changjae Oh, Ge Zhang, Wenhao Huang, Emmanouil Benetos, Yang Liu, Jiaheng Liu, and Yinghao Ma (M-A-P group, with Beijing University of Posts and Telecommunications, Nanjing University, Queen Mary University of London, HKUST, and University of Manchester; arXiv:2512.12196v1, December 2025) [PUBLISHED]. It is an open-source (MIT license) pipeline that takes a full song as its only input and produces a complete, story-driven music video, plus a 12-criterion benchmark for judging music videos. Code: github.com/multimodal-art-projection/AutoMV [PUBLISHED].

## THE USEFUL CONTENT

**The pipeline, in plain steps** [PUBLISHED]:
1. **Analyse the song first, before any visuals.** Four music tools run up front: Qwen2.5-Omni writes a music caption (genre, mood, instruments, singer attributes such as gender — used later for casting); SongFormer splits the song into intro/verse/chorus/bridge; htdemucs separates the vocal stem from the backing track; Whisper transcribes the vocal stem, and Gemini then corrects the lyrics and timestamps against lyrics found online.
2. **Screenwriter (Gemini) plans the whole video on the song's structure.** It cuts the song into segments of 3–15 seconds at lyric boundaries and section changes, with all cut points snapped to 1/24-second frame boundaries so audio and video lengths never drift apart. For each segment it writes the scene idea from the lyric's meaning, and it creates a **character bank**: fixed written profiles (appearance, hair, face, skin, outfit, age, gender) stored outside the generators and re-injected into every prompt that mentions that character.
3. **Director (Doubao, chosen because it is cheaper and faster) specifies each shot**: a shot-level script (setting, action, camera hints) and an image prompt for the keyframe. The keyframe is generated as an image first; for continuous shots, the last frame of the previous clip becomes the next clip's starting frame.
4. **Two video backends, picked per shot.** Doubao video for general scenes (3–8 second clips, merged up to 15 seconds). Qwen-Wan-2.2 for shots where the mouth matters — section starts and chorus entries — fed with the separated vocal stem (not the full mix) to drive lip-sync, then composited back with the original song.
5. **Verifier (Gemini 2.5 Pro) grades everything.** Up to 3 keyframe candidates and 3 clip candidates per shot are checked for physical plausibility (poses, lighting, believable motion) and for matching the script and the character bank; the best-scoring passing candidate is kept, the rest are regenerated.

**The numbers that matter** [PUBLISHED]:
- Tested on 30 professionally released songs (English, Chinese, Japanese, Korean). Cost: about **$10–20 per full song**, roughly 30 minutes of compute per song, versus $10,000+ and weeks for a professional human production.
- Against two commercial products (Revid.ai base, OpenArt story mode), AutoMV won on expert human ratings overall (2.42 vs 1.06 and 1.45 on a 1–5 weighted score) and on audio-visual alignment (ImageBind 24.4% vs 19.9% and 18.5% — essentially tied with real human-made MVs at 24.1%). Human MVs still scored higher overall (2.90).
- **Ablations — what each part is worth** (expert scores, 1–5): removing the character bank crashed character consistency from 3.07 to 1.22 — the single biggest drop in the study. Removing lyrics/timestamps gutted the content scores (storytelling 2.18 → 1.29; audio-visual correlation 2.10 → 1.14) while leaving technical quality almost unchanged. Removing the verifier dropped visual quality from 3.28 to 2.61 and let more physically implausible shots through.
- Their judging rubric is itself reusable: 12 criteria in 4 groups — Technical (character consistency, physical authenticity, lip-sync, visual harmony), Post-production (shot continuity, audio-visual correlation), Content (musical theme, storytelling, emotional expression), Art (visual quality, creativity, AI novelty) — weighted 20/20/30/30. The Gemini 2.5 Pro judge ranked systems in the same order as human experts but could not replace them.

## WHAT IT MEANS FOR MAKING

This is the most directly usable paper a music-video maker is likely to get: the system is open-source and the design is a recipe, not just a result [PUBLISHED]. The practices it validates with numbers:

- **Analyse the track before writing a single visual prompt** — structure, separated vocals, and corrected, timestamped lyrics are the input everything else depends on. The lyric ablation shows visuals planned without lyrics lose the story and the beat alignment, not the polish.
- **Keep a written character bank outside the generator** and paste the full description into every shot prompt. This one habit was worth more than any other component they tested.
- **Cut on lyric and section boundaries, snapped to frame boundaries**, in 3–15 second units; chain shots by feeding the previous clip's last frame as the next keyframe when continuity matters.
- **Route only the mouth-critical shots to a lip-sync model, and feed it the isolated vocal stem**, not the full mix.
- **Generate candidates and grade them with a checker model** (up to 3 tries, keep the best passing one) instead of shipping first attempts — the verifier's gain showed up mainly as fewer broken, physically wrong shots.
- **Judge finished videos on a fixed 12-point rubric** like theirs rather than by feel; an LLM judge is good enough for ranking drafts, not for final sign-off.

Caveats: the pipeline runs on paid hosted APIs (Gemini, Doubao, Wan-2.2), so the $10–20/song is API spend, and the authors' local runs used a server with eight A800 GPUs [PUBLISHED]. Usable today as an architecture to copy; running their exact stack is a research-grade setup job [INFERRED].

## FLAGS

- All scores and costs are the authors' own reported results [PUBLISHED]; the two commercial baselines were run in restricted modes (Revid.ai base only, not Pro, because Pro cost over 3× more; OpenArt with specific model choices), which the authors disclose.
- Gemini is both a pipeline component (screenwriter, verifier) and the LLM judge used for scoring — the authors note LLM judging still lags human experts, and the human study is the stronger evidence.
- This distill is from v1 (the requested version). Whether later versions exist was not checked [MEASURED].
- The benchmark's 30 songs and expert panel are the authors' own; the rubric's strict creativity scoring gave even professional human MVs low creativity marks (2.06/5), so cross-paper score comparisons should be made with care.
