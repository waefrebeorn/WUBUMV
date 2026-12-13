# ffmpeg + Meyer workflow — index/open, 2026-11-02
URLs: https://ffmpeg-cookbook.com/en/articles/change-video-speed/ ; https://www.thedaringcreatives.com/creator-stories/simonmeyer-director-ai-music-video-lip-sync/
- setpts coefficient is reciprocal of speed; setpts alone adds no frames: 30 fps at 0.25x = effective 7.5 fps; minterpolate mi_mode=mci can synthesise frames, CPU-heavy, smears fast/chaotic motion (secondary corroboration).
- Variable speed: conditional setpts needs cumulative offset, or trim+setpts+concat is safer, especially with audio.
- Meyer (practitioner case, sponsored Kling material — treat as workflow evidence, not benchmark): song first, black-frame audio + still, split into 20 s parts, only 3-4 s usable per generation; later 15 s Seedance chunks; 50 iterations on one opening close-up; re-roll and cut best parts together.
- Prompting guides (index): one action per shot; negative prompts are model-dependent (Seedance negatives reportedly only for subtitles/audio in one guide) — do not assume a negative prompt is honoured.
