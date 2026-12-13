# Velora AI Studio — Getting Started Guide

Source: https://velorastudio.in/guide

## WHAT THIS IS

The getting-started page for Velora AI Studio [PUBLISHED], an all-in-one script-to-video platform: you write a script, the platform cuts it into scenes, generates visuals, adds an ElevenLabs voice or an AI presenter avatar, and exports from a timeline editor. The page is a product overview plus a one-page "Prompt Engineering Cheat Sheet." The full manual (18 chapters) sits behind links on the page; this distill covers only what is on the guide page itself.

Platform facts as stated on the page [PUBLISHED]: 20+ video models (the footer names Google Veo 3.1, Sora 2, Kling 3.0, Wan 2.6), 40+ languages and voices, 50+ AI avatars, 32 standalone tools (URL to Video, Document to Video, Shorts generator, audio dubbing, subtitle generator), an MCP server for connecting agents (Claude Desktop, Cursor), export at 1080p or 4K with no watermark, and 20 free compute credits on signup.

## THE USEFUL CONTENT

**The four-step workflow** [PUBLISHED]:
1. Pick a creation engine: Autopilot (hands-off), Standard Generator (scene-by-scene control), or a standalone tool.
2. Write the script with the formatting rules below.
3. Select voice, avatar, and style; aspect ratio 16:9 for YouTube, 9:16 for Shorts.
4. Edit in the multi-track timeline editor (animated subtitles, music volume), then export.

**Script formatting is the control surface** [PUBLISHED]:
- **Paragraph breaks = scene cuts.** Double carriage returns are read as a strict cut to a fresh visual scene.
- **Bracketed visual hints:** put a cue in square brackets at the start of a paragraph to enforce the background visual, e.g. `[Show a modern Tokyo street in rain]`, `[Drone flyover]`.
- Pick the background soundtrack mood (Cinematic, Tech, Lo-Fi) early — the engine auto-syncs cut points to rhythmic beats.
- If a single scene fails to render, those credits are auto-refunded.

**Cinematic prompt formula, verbatim** [PUBLISHED]:

```
[Cinematic drone shot: low angle gliding through mist over ancient Scandinavian fjords at golden hour, 8k resolution, photorealistic, anamorphic lens flare, slow motion 60fps, atmospheric volumetric fog]
```

**Director pro tips** [PUBLISHED]:
- Lens keywords: "anamorphic", "85mm f/1.4", "wide-angle macro".
- Lighting conditions: "golden hour", "neon-lit dusk", "volumetric god rays".
- Camera motion: "slow dolly zoom", "smooth orbital pan", "steadycam tracking".

**Writing for AI voices** [PUBLISHED]:
- Punctuation is the pause control: commas create natural micro-pauses; ellipses (`...`) create dramatic 1-second breath pauses.
- Keep sentences under 20 words — long run-ons make the voice sound breathless; short lines give the best emotional inflection.
- Phonetic spelling for names: spell a mispronounced brand or foreign word phonetically in parentheses, e.g. `Veh-lora`.
- Write numbers as words for strict oral consistency: `twenty-five dollars`, not `$25`.

## WHAT IT MEANS FOR MAKING

- The script format — one paragraph per scene, a bracketed visual cue opening each paragraph — is a plain-text storyboard format that transfers to any script-to-video workflow, including hand-run ones: the writer controls the cuts by controlling the paragraph breaks, and each scene carries its own visual instruction separate from the spoken text.
- The voice-writing rules are the portable part. Punctuation as the only pause control, a 20-word sentence ceiling, phonetic respelling for names, and numbers written out as words are TTS narration discipline that applies to any text-to-speech voice work, not just this platform.
- The cinematic formula is the standard keyword-stack style — shot type, angle, subject, setting, resolution, lens effect, frame rate, atmosphere in one bracketed block. It is a usable template shape even though the exact wording is tuned to Velora's engine [INFERRED].
- Mood-first music selection, with cuts auto-synced to beats, is a reminder that in these pipelines the soundtrack choice is a structural decision (it sets the cut rhythm), not a finishing touch.

## FLAGS

- This is a marketing/documentation landing page for a paid platform. Claims such as "100% Commercial Rights," "broadcast-ready," the model list, and the beat-sync behaviour are vendor claims, none of them tested or evidenced on the page [PUBLISHED claims, unverified].
- Only the landing page was distilled. The 18-chapter manual, the prompt-syntax page, and the tool pages behind its links were not fetched, so platform specifics (credit economics, avatar workflow, editor detail) are absent here, not summarised [MEASURED — scope of this fetch].
- Engine-specific numbers — ellipses as a 1-second pause, the 20-word sentence rule — are stated for Velora's engine and voices. They are reasonable working rules elsewhere but the exact timings may not transfer [INFERRED].
- Pricing is not stated on the page beyond the 20 free signup credits; nothing here establishes what the platform costs in real use.
