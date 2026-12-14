# MV-37 — full handoff for a ComfyUI-capable agent
You are drafting/finishing a WuBu parody MV. Read top to bottom. Everything below is measured fact unless marked UNVERIFIED.

## The film
- Master audio: track.mp3, 187.16s, 65 lyric lines, 4492 frames @24fps. Alignment: SONG_WORDS_fa.json (word onsets) + LYRIC_TIMELINE.json (line windows). Karaoke: work/qc_g1/karaoke37.ass (burn LAST in assembly).
- ERA LAW (user order, non-negotiable): BLUE shirt = PRESENT day. RED baroque coat + powdered wig = VERY OLD time. Same gentleman, likeness followed across eras; era flips on hook rhythm per PANEL_PLAN.md (48 panels, measured: 1/line, short lines paired, 2.6-5.5s shots).
- Status: 9+ PASS plates, 12 takes gated, rough assembly v1 built from banked takes (disclosed reuses/holds — REPLACE them). Singing lip-sync does NOT exist yet (see ceiling) — that is your job.

## Websites + tools (what each is, how to use it)
### 1. LoreMotion — loremotion.com (free video lane, host-side)
- Free anonymously (1 clip), free account = unlimited LTX-Video 2.5 + MiniMax H3, own-GPU queue, ad per render, no watermark. API: https://loremotion-production.up.railway.app/api/jobs (POST create, GET poll), /api/config (flags), /api/me. Auth: Bearer JWT from localStorage key sb-fimkggchtjzudtarfqai-auth-token + X-Anon-Id novaframe_anon_id. Origin/Referer must be loremotion.com.
- Current lane state (measured 2026-12-13): load-shedding free tier — /api/config h3_short_only=true, h3_free_720p=false, ltx_load_shedding=true ("Due to High demand"). Submits return 503 "Service temporarily unavailable" (uncharged, retry with wide backoff only, never volley-hammer).
- Driver: mvfire.exe (host wubutv-network/musicvideo/c11/bin/) via fire_wrap37.py (per-job poster creds refresh; captcha_failed = expired bearer, refresh then retry once). Poster needs a loremotion.com tab alive in Edge CDP 9222 (~/lomo-edge profile) — keep that tab parked there; navigating it away breaks token reads (JSONDecodeError).
### 2. ai-image-to-image.io (plate lane, host-side)
- Free i2i, FLUX 3 Klein "1 free" tier. Face-lock: upload user plate, prompt "Change: <scene>. Stays: keep his exact face...". Chunked DataTransfer upload works post-load (full page load first; fill prompt via real keystrokes; button activates only with file+prompt; scroll Generate into view + verify hit before click). Result URL pattern /y4c/ai-*.png.
- Known rejects: tube pseudo-text ("HDK") = reject; true-wide (<15% height) unreachable via i2i scale anchoring (sb09 ~30%) — clean-plate/inpaint path only.
### 3. ComfyUI (YOUR lane — the lipsync + missing-takes fix)
Docs: docs.comfy.org. Install: official ComfyUI desktop/portable; custom nodes via ComfyUI-Manager or git clone into custom_nodes/.
Needs (in priority order):
 a. LIPSYNC (the whole point): ByteDance LatentSync 1.6 via ComfyUI-LatentSyncWrapper (github.com/ShmuelRonen/ComfyUI-LatentSyncWrapper) — clone into custom_nodes, pip install -r requirements.txt, checkpoints: latentsync_unet.pt (~5GB) + whisper/tiny.pt + vae/ (diffusion_pytorch_model.safetensors + config.json) from huggingface.co/ByteDance/LatentSync-1.6 into the node's checkpoints/ (or models/checkpoints/LatentSync-1.6/ with GuardSkill/ComfyUI-LatentSyncEnhanced). Inputs: video frames + audio file; output re-synced video. Enhanced fork adds chunking for long clips + no-face pass-through (use it if available).
 b. FALLBACK lipsync: Wav2Lip via ComfyUI_wav2lip (github.com/ShmuelRonen/ComfyUI_wav2lip) — wav2lip_gan.pth (sharper) from huggingface.co/Nekochu/Wav2Lip into custom_nodes/ComfyUI_wav2lip/Wav2Lip/checkpoints/. Note: Wav2Lip weights are research-licensed upstream — local draft use only, get user ruling before publishing renders.
 c. MISSING TAKES (native i2v): Wan 2.2 in ComfyUI — docs.comfy.org/tutorials/video/wan/wan2_2. Models from huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged (split_files/diffusion_models/wan2.2_ti2v_5B_fp16.safetensors + vae/wan2.2_vae.safetensors + text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors); 14B I2V for quality, GGUF via City96/ComfyUI-GGUF (QuantStack/Wan2_2-I2V-A14B-GGUF) for low VRAM. Template Library search "Wan2.2 5B" / "Wan2.2 14B I2V". Workflow: LoadImage (sb plate) -> WanVideo loader/sampler -> decode -> VideoCombine, 1280x720, 24fps, 5s.
 d. MISSING TAKES (alt): MuseTalk (github.com/TMElyralab/MuseTalk) standalone python 3.10 + torch 2.0.1 cu118, weights via download_weights.sh/.bat (musetalk pytorch_model.bin + sd-vae + whisper + dwpose + face-parse-bisent + resnet18 + latentsync_syncnet.pt). Use only if ComfyUI nodes fail.
### 4. Assembly/QC tools (scrubbed copies in work/export_clean/, also on GitHub WUBUMV)
- assemble37.py — conform+concat+karaoke+master mux (house law; generated audio NEVER used).
- gate37c.py + asr37.py — ASR gate (asr37 patches PyAV metadata_errors crash). mouth_audit37.py — 6-frame mouth sheet vs FA onsets.
- measure_panels.py — panel sizing from master+timeline. fire_wrap37.py — LoreMotion driver. local9222_panel.mjs — local-Edge plate driver.
- Stack: ffmpeg/ffprobe, Node >=22, Python 3.14 + faster-whisper + PyAV + Pillow, Edge CDP 9222.

## Prompt method (H3 house law — from slopcannon skill, verbatim bits)
Singing vehicles only: timed window "From X to Y seconds S1 sings ... <exact lyric>" + lyric repeated x2 + articulation clause "Clear open mouth shapes on every syllable, visible jaw drop, lips forming distinct shapes, no still mouth" + "after the final word the mouth closes and stays closed" + {END} footer + spelled-out "Exactly 5 seconds, in exactly 16:9 aspect ratio (landscape)" + no-text/no-captions/no-morphing line. Action ONLY before first/after last word. Banned: whisper/mumble/softly/attentive. One sentence/take; cuts at sentence ends only.
Video prompts describe MOTION only (plate carries identity/look). <=12 words per 5s clause for action beats. No stillness words.

## Lipsync ceiling + your fix
Host lane passes NO audio to the generator — mouths are prompt-plausible, never phoneme-true. Your job: LatentSync/MuseTalk each SINGING slot with the exact master-audio line slice (track.mp3 cut by LYRIC_TIMELINE windows). Targets: sb02 convertible (BLUE), sb06 mineportrait (RED), sb05 piano (RED, silent belt frames 1-3). NEVER lipsync cutaways (pickaxe/fries hold/tunnel wide/tube insert — mouths closed/turned by design).
Gate after repaint: ASR vs sheet line (sound-alike OK iff mouth shapes match — user rule) + mouth sheet (OPEN at each FA onset, CLOSED only at phrase end, jaw never leads audio >2 frames) + freeze scan 0s. >=3 rejects on one axis = change a variable, never reroll identical.

## Deliverable format
Silent 1280x720 24fps clips named mv37_gapXX_p<NN>.mp4 + manifest {panel, take, source_plate, window_t0_t1, era, asr_text, mouth_verdict, lipsync_tool}. Swap 1:1 into rough_segments.json via assemble37.py. Ship master = 4492 frames exact.

## Hard rules
- Stills before video. One hero face per wardrobe. i2v over t2v for identity. No prompt-invented frame text (blank labels only).
- No reused shots at ship. Cuts only at phrase ends. Keep-working/research-online at every blocker; sequester findings to disk; sweep zombie mvfire/ffmpeg processes.
- NEVER Hermes-side image/video APIs for WuBu media. Leads: this ComfyUI lane / LoreMotion free lane only.
