# MV-37 tools (scrubbed export)
WuBu music-video pipeline tools for MV-37 (187s parody MV). All paths scrubbed to $WUBU_HOME; no tokens/creds included. Read `docs/MV37_HANDOFF_COMFYUI.md` (repo root docs/) for the full method + website/tool catalog.

**Operator-only firing:** `fire_wrap37.py` and `local9222_panel.mjs` spend generation and use browser-profile credentials. Never run them unless an assignment names them explicitly. The other tools here are measurement/assembly.

- asr37.py — ASR helper. Patches PyAV open() (metadata_errors kwarg breaks faster-whisper on PyAV 19), transcribes wav -> JSON words. Usage: python asr37.py <wav>
- gate37c.py — take gate: tile sheet + ASR word-match vs sheet line + freeze scan. Usage: python gate37c.py <take_name> "<sheet line>" [song_span_s]
- mouth_audit37.py — 6-frame mouth sheet + FA onset list from SONG_WORDS_fa.json. Usage: python mouth_audit37.py <take_name> <line_n>
- assemble37.py — house assembly: per-slot conform (1280x720 24fps CRF18) -> concat -> karaoke ASS burn (LAST) -> mux master loudnorm two-pass (-14 LUFS/TP-1.0). Usage: python assemble37.py <segments.json> <out_name>
- fire_wrap37.py — LoreMotion fire wrapper (poster creds refresh via CDP 9222 -> mvfire.exe i2v, per-job token refresh, captcha retry x1). Usage: python fire_wrap37.py <jobs.json> <log> <limit>
- measure_panels.py — measures master duration + lyric timeline -> panel count/plan (shot target 2.6-5.5s).
- local9222_panel.mjs — LOCAL Edge (CDP 9222) panel driver: prototype files-set upload -> prompt -> Generate -> poll result URL. Usage: node local9222_panel.mjs <chunks_json> <out_prefix> "<prompt>"

## Env needed
- ffmpeg/ffprobe, Node >=22 (global WebSocket), Python 3.14 + faster-whisper + PyAV + Pillow
- LoreMotion token: poster creds reads localStorage sb-...-auth-token from the 9222 Edge profile (loremotion.com origin). Keep a loremotion.com tab parked there.
