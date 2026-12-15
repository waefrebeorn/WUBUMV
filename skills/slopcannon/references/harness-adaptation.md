# Local harness adaptation (this machine, not upstream)

Upstream truth lives in `waefrebeorn/WUBUMV` (`skills/slopcannon/`). Local clone:
`C:\Users\eman5\wubu\repos\WUBUMV` (read-only mirror; do not edit the clone and
call it upstream). This file only records which real tools back each stage
*here*, so no build ever claims a tool that does not exist on this box.

## Stage-by-stage mapping

- `media.generate_video` (Muse, upstream) → **Higgsfield MCP connector**
  `connectors__higgsfield_mcp__GENERATE_VIDEO`. If a call returns
  CONNECTION_REQUIRED, the connector simply is not authorized yet: run
  `manage_connections(action='status')`, then `connect` with
  `higgsfield_mcp`, and have the user finish the authorization before any
  volley is planned. `image_generate` is the other live render tool.
  Model picks: `seedance_2_5` default; `kling3_0` for multi-shot / native
  audio / motion transfer; `minimax_h3` for 2K keyframes with mixed refs. Image refs are passed as uploaded media ids
  (`media_upload_widget` first, one tool per turn), never as https URLs.
  Supports `duration` (seconds), `aspect_ratio` 16:9, `count` 1–4 variants of
  the same prompt. `get_cost:true` preflights credits — use it before spend.
  The 6-videos-per-volley cap is WuBu's own budget unit and still applies.
- `media.generate_image` (Muse) → `image_generate` (plugin). Same rules: refs
  are conditioners, not frame sources; variant = new bank row, old row retired.
- `muse.exec` → `terminal` (bash/MSYS). ffmpeg n9.0.1 at the Hermes payload
  path is on PATH; also a copy in `scratch/clipfarm/bin/ffmpeg.exe` for Python
  subprocess use (the WindowsApps build cannot be spawned from Python).
- `muse.read/write/edit` → read_file / write_file / patch.
- `subagent.*` → `delegate_task` (children cannot fire connectors, so all
  generation stays in the parent; delegated work is research/QC only).
- `muse.create_options` → `clarify` (tappable choices).
- Kickstand cron jobs → `cronjob_manage`.

## Measurement toolchain

- faster-whisper is installed (house config: large-v3-turbo int8,
  cpu_threads=2, NO VAD) — G7 wrong-lyric gate and take ASR run here.
- ffprobe/ffmpeg for md5, frame counts, PCM agreement, frame-diff motion gates.
- **No C compiler in PATH** (no gcc/make): `tools/c11_*` (c11_mir beat grid,
  c11_sep, c11_tsm, c11_flow) do not build on this box as-is. Until a toolchain
  is installed, measure tempo/beat grid with Python (librosa-free where
  possible) or build the C tools on a machine with gcc and copy binaries.
  Do not claim a c11 binary ran here.

## Capacity realities on this box

- CPU-only (8 cores, no CUDA). ASR of a 3-minute track is minutes, not seconds;
  per-take ASR for a 16-slot build is ~30 min wall — run it in batches and
  checkpoint, exactly as loop 7 did.
- Generation latency is the connector's queue, not ours. Volleys are still
  capped at 6 and planned so each volley has a stated manifest.

## Browser-only fallback generator: loremotion.com

Free tier: LTX 2.5 / MiniMax H3, 720p, 3 / 5 / 8 s, 16:9, no watermark,
commercial use allowed, t2v + i2v + "continue a clip" (last-frame chaining) +
storyboard/timeline. No API — driving it means browser automation with a
signed-in account. Limits vs our standard: 8 s max (house slot is 10 s),
720p only (house master is 1280x720 — fine), ad pre-roll per render. Usable as
a fallback/continuity backend; not a drop-in for a 10 s volley plan.

## Picking up the room cold

One pass, in this order, before writing any plan row:

1. Refresh the canon: `terminal("git -C <clone> pull --ff-only")`. Upstream
   (`waefrebeorn/WUBUMV`) is the authority; the clone is a mirror — never edit
   the mirror and call it canon, and re-apply local adaptation notes after a
   pull.
2. Read `skills/slopcannon/SKILL.md`, then only the references the next stage
   needs (`toolset.md` before claiming a tool exists, `timeline.md` before a
   plan, `qc.md` before assembly).
3. Read the room's state from files, not memory: `projects/` for
   `MV-<n>_<slug>`, `*_DELIVERED.flag` for what actually shipped, and the
   newest `MV<n>_PROGRESS.md` for where the last build stopped.
4. Read the last two MVs' blocks in `studio/event-library/USED_EVENTS.md`: the
   event and motion-motif distinctness gates are checked against that ledger,
   never against recollection.
5. Confirm a firing backend before planning spend (connector authorized, model
   chosen, one `get_cost:true` preflight). A plan with no backend is a
   document, not a volley.
6. Enumerate the account with no `gh` login: repo list via
   `curl -s "https://api.github.com/users/waefrebeorn/repos?per_page=100&sort=updated"`,
   READMEs via `raw.githubusercontent.com/waefrebeorn/<repo>/main/README.md`,
   file trees via `.../git/trees/main?recursive=1`, and the Hugging Face side
   via `curl -s "https://huggingface.co/api/{models,datasets,spaces}?author=WaefreBeorn&limit=100"`.
