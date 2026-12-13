# Forced-jump candidate notes — @anabology (aimv.gg recipe, read 2026-11-11)

Source: https://aimv.gg/v/anabology--suno-song-12-hour-opus-5-5-run-with-a
Published 2026-09-25. Video: "Escape Velocity" by anabology (Suno v6, 5:06, 131.5-133.9 BPM, 16:9, Hybrid/Claude Code).
Write-up: claudia.gallery. Google Drive folder linked from recipe page.

Pipeline (step by step, as documented):
1. Research — Opus 5.5 agents gathered SF tech history; separate verifier fact-checked every item.
2. Lyrics — four lyric writers, different angles; judges scored; merger combined; critic pass. 31 agents, $44.
3. Song — Suno v6, anabology picked the take by ear.
4. Beat map — Demucs (htdemucs) stem split + wav2vec2 word alignment on home RTX 3090 Ti; "the grid every later step sits on."
5. Idea — character look held in written canon in prompt text (reference images drifted).
6. Agent run — three director agents boarded the song; three judges scored; head director merged a 141-shot board. $95.
7. Stills — Midjourney v8.2, 636 images from 188 prompts, each ending in same style terms; 130 became plates.
8. Motion — Seedance 2.5 via OpenRouter; 77 clips from 91 submissions, 421s at 720p, ~$93; each clip fed its plate + exact vocal window.
9. Lip sync — script measured drift against real vocal and cut before it; 86% of sung seconds held sync; LatentSync fallback.
10. Graphics — JavaScript motion engine in headless Chromium; one animator agent per chapter, art director reviewed rendered frames, fixers. 40 runs, 3,145 tool calls, $301.
11. Edit — v1 too grey; print pass became color halftone; grey clips recolored from Midjourney plates.
12. Render — FFmpeg, 7,354 frames at 1920x1080 in ~63 min on 4-core machine, CRF 16 master.
Cost: ~19h wall clock to v2 master, ~50 messages from director; ~1/3 of $200 Claude subscription + ~$90 Seedance; ~$626 Claude at API list prices.
Suno prompt (verbatim in recipe): fashion show electroclash techno, 128 BPM, 4/4, dry analog kick, rolling acid bassline, cold detuned synth stabs, sweeping orchestral strings on builds, deadpan female spoken-word verses, euphoric sung female trance chorus, catwalk energy.
First Seedance prompt pattern: "The scene from @Image1, moving in time with @Audio1" + timed beats (eyes open at 1s, head turn at 4s) + locked camera, very slow push in, no cuts, mouth stays closed.
aimv.gg "Up next" shows more anabology recipes (Super The Clodyssey, Macrohard: Windows XP) + @zealcaiden + @eudaemonea — the recipe DB itself is a lilypad farm.
