# Self-Tools Survey — what Muse can do that WuBu hasn't used yet

**Date:** 2026-11-12 ~02:10 EST
**Order:** Telegram msg 288 (2026-11-12 02:05 EST) — "learn your tools, find all avenues and access and lets probe logically all available workflows"
**Coordinator:** 450b3be4 (research only — no purchases, posts, messages, credentials, generation, commits, or Telegram writes)
**Scope:** Muse itself — skills, connectors, tool namespaces, docs — measured against the WuBuTV / MV pipeline, the CDN, the Telegram/Freeq bridges, the heartbeat system, and the detection-research sprints.

## Method

- Read `~/docs/` product docs in full where they matter (muse, media, browser, scheduling-and-watching, voice, feed, ideas, self_improvement, artifacts).
- Read `SKILL.md` in full for every skill that could touch the workflow, including the never-used ones (list in §6).
- Read connector docs for connected and unconnected services; ran live read-only `status` checks where a CLI exists.
- Checked "ever used here" against memory (`~/MEMORY.md`, `~/memory/2026-*.md`) and workspace files — a capability with no memory evidence counts as never used, and is marked as such rather than assumed.
- Coverage honesty: skills I read in full are marked **read**; skills judged from their catalog description only are marked **desc** — their verdicts are provisional.

## Headline findings

1. **The biggest unused avenue is performance analysis of the network's own posts.** 119 episodes + 79 ST pieces are posted across TikTok/IG/Threads and *zero* performance analysis has ever run. The `social-content-performance` skill exists, the IG/Threads/Facebook CLIs are connected, and the skill was never exercised. That is the single largest untapped capability.
2. **Muse Mail is definitively NOT available for this account.** `muse-mail mailbox get` returns `connector_manifest_account_not_eligible`: "Muse Mail is not available for this account under current product eligibility. Reconnecting or retrying will not make it available." The user's msg-199 decision (wait for the @muse.ai rollout) stands, and there is now a concrete status to report: not eligible yet, retrying won't help. Do NOT attempt setup again until the user reports the in-app card appeared.
3. **Meta Ads IS connected** (`meta-ads-cli status` → `auth_status: connected`, `authenticated: true`). Earlier notes saying it had no CLI were wrong. Ad Library research + campaign reads are available today, no connect step needed. No spend can happen without the user's explicit approval at four separate gates (strategy / creative / paused campaign / publishing).
4. **Nearly everything else is not connected.** Of ~20 connectors status-checked: runway-mcp, vidiq-mcp, canva, figma, replit, slack, dropbox, github, klaviyo, plaid (0 institutions), stripe, gumroad-mcp, printify, peloton, philips-hue, onepassword, tailscale, shopify, spotify-api — all `not_connected`.
5. **Media library is empty (0 photos).** The `media-library` CLI works but the uploaded library holds nothing, so photo-grounded work (try-on, reference photos) has no material until the user uploads.
6. **The workspace already uses the sharp end of the toolkit.** Slopcannon + video-api-mastery + visual-mv-forms (custom skills), cron/watcher/nag machinery, Telegram/Freeq bridges, artifact builds, git + CDN delta-sync, subagent delegation with disk recovery. The gaps are not in the core build loop — they are in *measurement, research breadth, and publishing surface*.

---

## 1. Inventory by category

### 1a. Media generation (image / video / audio)

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `media.generate_video` / `media.generate_image` (native) | Live, in daily use | Yes — the whole MV pipeline | **Core, keep** — measured behavior is documented in `video-api-mastery`: image ≤4/request, video ~10s clips, ≤6 per user message, no audio input, synthesized sound only, snapshot_id chaining. Hard limits: no lip-sync parameter, no audio file input, cannot watch/listen to playback (frames + transcription are the workarounds). |
| Runway MCP (`runway-mcp`) | **not_connected** | Named once in 2026-11-01 lip-sync research, never connected/used | **Ignore for now** — generate/edit video+images+audio, saved workflows, upscale, background removal; spends Runway credits; needs user connect. Only revisit if the native video API hits a wall Runway would solve (e.g. a true lip-sync or edit path). |
| `spoken-audio` skill + `/opt/hatch/bin/tts` | Live, no account needed | **Never** | **Test** — voice notes, narration for artifacts/scheduled tasks. The TTS ban is MV-soundtrack-only; a narrated delivery note or spoken sitrep to the user is allowed. First step: narrate one short delivery note and ask the user if spoken sitreps are wanted. |
| `generate_podcast` skill | Live (needs `remote-storage publishing-status` gate for RSS) | **Never** | **Test, low priority** — full pipeline (research, script, multi-voice TTS, cover art, RSS, Spotify save). A "WuBuTV behind-the-scenes" narrated briefing is a real format, but it is a new show, not pipeline help. Needs user go-ahead on format before any build. |
| `music-discovery` skill + Spotify (`spotify-api`) | Spotify **not_connected** | **Never** | **Test after connect** — search/playlists/playback, save to library. Value: reference-track research for MVs (find originals, similar songs, era playlists). Needs user to connect Spotify (one-tap connect flow). First step: ask user to connect; then one search for a reference track. |
| Descript / Jellypod / Speak AI MCPs | No CLI binaries found in `/opt/hatch/bin`; docs exist only via skill references | **Never** | **Ignore** — podcast/audio tooling with no live path from this VM; `generate_podcast` + `spoken-audio` cover the same ground natively. |
| `avatar_dance_videos` skill | Live | **Never** | **Ignore** — generates dances for Muse's own avatar, not the user's network. No pipeline use. |

### 1b. Browser (live vs text)

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `browser.search` / `browser.open` (text fetch) | Live | Yes — research, lilypads, page checks | **Core, keep** — general search does NOT establish live availability, prices, booking options, or account state. |
| `browser.browse` (live browser task, parent-delegated) | Live; shared default profile, Secure Vault passwords, CAPTCHA solving without asking, per-site permissions | Yes, via parent delegation | **Core, keep** — the only route for logged-in sites, clicking, forms, multi-step interactions. Generic subagents cannot run it; it belongs to the parent. Live browser is how platform verification happens (TikTok/IG/Threads Studio reads, post checks). |
| `live-page-checks` skill | Live, no account needed | Pattern partially in use (platform-verify standing rule) | **Adopt formally** — its browser.open-first + `max_age_minutes` pattern, with live-browser fallback conditions, is exactly the standing "verify a posted cell on the platform" rule. First step: write its fallback conditions into the kickstand/crosscheck job bodies so the next platform check follows the skill instead of improvising. |
| `image-search` skill (`/opt/hatch/bin/image-search`) | Live, no account needed | **Never** | **Test** — public image search with renderable URLs + provenance. Real uses: reference stills for MV scene planning, lilypad visual research, mood boards for vehicles. First step: one query for an MV-15-era reference image set and check whether the results are usable as vehicle references. |

### 1c. Social publishing + performance (the biggest gap)

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `social-content-performance` skill | Live; reads IG/FB/Threads owned-post insights, vidIQ YouTube, Upload-Post cross-network analytics, YouTube Studio/TikTok Studio via browser | **Never — no memory evidence** | **ADOPT — rank #1.** The network has 119 episodes + 79 ST pieces posted with zero performance analysis ever run. First step: run the skill's IG insights read for @waefrebeorn's recent episodes (read-only) and produce the first performance report. No connect step, no approval needed for reads. |
| `social-publishing` skill | Live; IG/Threads/Facebook connected | Yes — posting lanes (now shuttered except episodes-only TikTok kickstand) | **Keep, dormant** — lanes are disabled by the STATION shutter; the skill is the route if the user ever reopens a lane. |
| Instagram / Threads / Facebook CLIs | Connected per parent context; **no `status` subcommand** — verify via a read before relying on live data | Yes — posting + reads | **Keep** — threads-cli exposes `insights-overview`, `post-insights`, `top-posts`, `trends`, `activity-feed`, `followers` — the read surface the performance skill needs. |
| vidIQ MCP (`vidiq-mcp`) | **not_connected** | **Never** | **Test later** — YouTube analytics, keyword research, IG/TikTok outlier search, competitor scoring; cannot edit/upload/publish YouTube. The network has no YouTube lane, but its IG/TikTok outlier search would feed the lilypad rotation. Needs user connect; only after the owned-post analysis (#1) shows a need for competitor data. |
| Upload-Post MCP (`upload_post_mcp`) | No CLI binary found | **Never** | **Desc-level, ignore** — cross-network analytics/posting helper referenced by the performance skill; no live path probed. Revisit only if the performance work needs it. |
| Meta Ads (`meta_ads`, `meta-ads-cli`) | **CONNECTED** (`auth_status: connected`) | **Never used for ads** | **Test reads — rank #5.** Ad Library research (what other creators/networks run as ads) is a real lilypad-research avenue; campaign reads + paused creation available. No spend without four separate user approvals. First step: one Ad Library read on a known creator/competitor keyword. |
| `advertising-campaigns` skill | Live | **Never** | **Test alongside #5** — the approval-gate discipline (strategy/creative/paused/publish separate) is the safety story for any future paid push. No action until the user asks about ads. |

### 1d. Scheduling, crons, hooks, watchers

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `cron.*` (scheduled jobs) | Live, heavy use | Yes — the entire nag/watcher/heartbeat mesh | **Core, keep.** Known constraints from `scheduling-and-watching.md`: timing loose ±minutes; watches alert, don't stop things; jobs pause themselves on durable blocks; a cron run parked on an approval does not resume when the approval lands late (stop the parked run). |
| `hooks.*` (event-driven) | Live | **Never** — the workspace uses polling crons, not hooks | **Test, low priority** — hooks fire on an event arriving rather than on the clock. The Telegram poller (1m) + cron watchers already cover the event surface (inbox, Freeq, sprints). First step: identify one true event trigger (e.g. a new file landing in a watched dir) and trial a hook against it; do not convert working crons speculatively. |
| Heartbeat system (custom, msg 284) | Built + live 2026-11-12 | Yes | **Keep.** Note the 2026-11-12 AGENTS.md lesson: `.beat` line timestamps run ~12 min ahead of the container clock — judge staleness on the `.beat` FILE's mtime (append activity), not the timestamp inside the line. |
| `tracking.*` / `user_goal.*` | Live | Yes — tracked items + goals | **Keep.** |

### 1e. Device data (contacts / calendar / health / photos)

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `device.*` (paired iPhone; Hermes Fleet app) | Live; `device.list` / `describe` / `invoke` | Yes — device reads in narrow contexts | **Keep.** |
| `device-data` skill (cached contacts + calendar, no device contact needed) | Live, no account needed | **Never** | **Ignore unless asked** — cached contacts/calendar from the paired phone. The user has never asked for contact or calendar work; Google Calendar is the live calendar path. First use would be a scheduling question the user actually asks. |
| `media-library` skill (`/opt/hatch/bin/media-library`) | Live — **0 photos, library empty** | **Never** | **Ignore until the user uploads photos** — search/scan/get with descriptions, OCR, GPS. Nothing to ground until there is material. (Profile photo lives at `~/workspace/profile-images/`, not in the library.) |
| Apple Health (`apple_healthkit`) / Health Connect | No CLI binary found; connector docs exist | **Never** | **Ignore** — no health work in this workspace; `fitness-tracking` / `health-review` skills likewise unused with no user need. |
| `home-control` skill (Hue, Arlo, Ring) | Philips Hue **not_connected** (no token/key); Arlo/Ring connector docs exist | **Never** | **Ignore** — no evidence the user wants home automation from WuBu. |

### 1f. Wallet, payments, commerce

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| Shop Pay (`shop-pay`), Stripe Link (`stripe-link`), Stripe (`stripe`), Shopify (`shopify`) | Stripe **not_connected**; Shopify **not_connected**; Shop Pay / Stripe Link status not probed (wallet reads need setup) | **Never** | **Ignore** — no commerce in the network; no store, no products for sale. Revisit only if the user asks to sell something. |
| Plaid (`plaid`) | **not_connected**, 0 institutions linked | **Never** | **Ignore** — no finance work; `financial-planning` / `business-finance` skills likewise unused. |
| Gumroad / Printify / Klaviyo | All **not_connected** | **Never** | **Ignore** — creator-monetisation tools with no user ask. Printify/Gumroad would matter only if the user wants merch — he hasn't. |

### 1g. Email (decisive finding)

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| Muse Mail (`muse_mail`) | **NOT ELIGIBLE for this account — terminal.** `mailbox get` → `connector_manifest_account_not_eligible`: "Muse Mail is not available for this account under current product eligibility. Reconnecting or retrying will not make it available. No connector credentials were read and no provider request was sent." | Never (never set up) | **Blocked, do not retry.** The msg-199 decision (wait for Meta's @muse.ai rollout) stands. Re-check only if the user reports the in-app "Give your Muse its own email" card appeared. When it does, setup is `mail.setup_card` + `mailbox create --handle <handle> --name '<name>'` → `<handle>@muse.ai`. Do NOT create a mailbox without the user's yes on the exact handle + display name. |
| Gmail (`gmail` connector) | Connector doc exists; **no `gmail` CLI binary** in `/opt/hatch/bin`; connection state **not verified by this survey** | Not evidenced in memory | **Verify before relying** — the `email-management` skill routes "my inbox" to the user's preferred connected account. First step (when email work arises): confirm Gmail connection state via the connector doc's read path. |
| Outlook Mail / IMAP / Superhuman | Connector docs exist; state not probed | **Never** | **Ignore** — no evidence the user uses these. |
| `email-management` skill | Live | **Never exercised** (no email task in memory) | **Keep on standby** — draft/send/triage rules are sound; the skill matters the day the user asks for email work. |

### 1h. Voice, feed, ideas

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| Voice conversations / dictation | Live, user-initiated | Dictation transcribed; no voice-conversation work recorded | **Keep** — nothing to build; the user starts voice when he wants it. |
| Feed (`feed.*`, Feed brief) | Live, system-generated | Never tuned by the user in memory | **Ignore** — the Feed brief controls coverage; generation schedule belongs to the system; no off switch. Only relevant if the user asks what shows in his Feed. |
| Ideas (`idea.*`, Ideas tab) | Live | Never published | **Test on user ask only** — `share-ideas` skill: publish a reusable Idea ONLY when the user explicitly asks (never offer unprompted). The user is public-first ("we are always public"), so publishing the heartbeat system or the Slopcannon pipeline as a portable Idea fits his stance — but it is his call, not mine. First step when asked: `idea.share` with the heartbeat system as the candidate. |
| `muse-feedback` skill (`/opt/hatch/bin/feature-request`) | Live | **Never** | **Keep on standby** — file missing-integration / missing-capability / broken-behavior reports to the Muse team, only on user go-ahead, one report per gap. Real candidates if the user wants them filed: video daily-budget visibility, daemon-restart coordinator loss. Never promise a fix or timeline. |
| `subscription-status` skill | Live, native CLI | **Never probed** | **Test once, cheap** — `subscription-status status` shows usage + reset timing. Useful for planning heavy generation days against the allowance. First step: run it once and record the reset cadence. |
| `muse-early-access` skill | Live (desc-level) | **Never** | **Note only** — Muse Wonder announced 2026-10-12; current model is Muse Spark 1.3. Early-access admission is the user's decision if he wants it. |

### 1i. Knowledge, documents, files

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `documents` skill (artifact file builder: Word/PDF/sheets/decks/Markdown) | Live | Yes — reports, pages, the lyrics-extraction page | **Keep** — the delivery path for user-facing documents. |
| `knowledge-organization` skill (Notion / Evernote / Google Docs / Drive / Dropbox / Box / Readwise) | Notion, Dropbox **not_connected** (status-checked); others not probed | **Never** | **Ignore** — the user's notes live in `~/workspace` + memory. No migration without an ask. |
| `file-hosting` skill (built-in `remote-storage`, 48h links; Google Drive/Dropbox/Box) | Live | Partially — parent knows remote-storage; CDN is the durable path | **Keep** — built-in storage is the right answer for a quick public link; the CDN (HF + GitHub snapshot) is the durable path. No change. |
| Google Drive / Docs / Sheets / Slides | Connector docs exist; connection state not verified by this survey | Not evidenced | **Verify before relying** — same caveat as Gmail. |
| `goals` skill + `user_goal.*` | Live | Yes | **Keep.** |
| `task-management` skill (Todoist / Asana / Linear / Google Tasks / Notion) | Connectors exist; none connected per memory | **Never** | **Ignore** — the workspace tracks commitments with `tracking.*` + goals + cron nags. A task app adds nothing until the user wants one. |

### 1j. Travel, places, shopping, life-admin

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `place-discovery` / `places` connector, `map.*` | Live | Map tools used for geocoding in narrow contexts | **Keep on standby** — no travel or place work in the network. |
| `flight-booking` / `flight-tracking` / `hotel-booking` / `trip-planning` / `trip-transport` / `restaurant-reservations` (Duffel, FlightAware, Agoda, Expedia, OpenTable, Ticketmaster) | Duffel / FlightAware connector docs exist; connection states not probed (desc-level) | **Never** | **Ignore** — the network is remote and self-hosted; no travel in the user's work. Revisit only on a real trip ask. |
| `shopping` skill / `meta_catalog_search` / `marketplaces` / `groceries` / `event-tickets` | Live (desc-level) | **Never** | **Ignore** — no shopping work in this workspace. |
| `financial-planning`, `fitness-tracking`, `health-review`, `form-design`, `translation`, `forget`, `style-tryon`, `home-search`, `mortgage-comparison`, `customer-outreach`, `store-operations`, `smb-product-shots`, `business-finance`, `workout-planning`, `wearables-comms`, `meeting-follow-up` | Live (desc-level, SKILL.md not read in full) | **Never** | **Ignore** — no user need evidenced for any of them. `style-tryon` additionally needs the media library, which is empty. |

### 1k. Research breadth (the loop machinery)

| Capability | Status | Ever used here | Verdict |
|---|---|---|---|
| `wide-research` skill | Live | **Never — no memory evidence** | **ADOPT — rank #2.** One manager subagent fanning out parallel subtasks with a strict output contract. Loops 1–2 spawned single coordinators; the next loop (loop 3, queued behind sprint 8) is the natural first use — fan out the seed's three threads (voicing-gate calibration / CCA / meta-thread) as parallel subtasks instead of one coordinator. |
| `self-awareness` skill | Live | This survey is its job | **Keep** — answer self-referential questions from observed files, not guesses. |
| `custom-connector-setup` skill | Live | Yes (Telegram gateway, Freeq bridge built this way) | **Keep — the meta-avenue.** If a needed service has an API/MCP, WuBu can wire it as a custom connector. No new build is scoped by this survey. |
| `muse_db` skill | Live | Yes (parent-side diagnostics) | **Keep.** |
| `persistent_browser_session` / `delegated_work_recovery` (custom learned skills) | Live | Yes | **Keep.** |
| `social_publishing` | — | — | See §1c. |
| Tailscale (`tailscale`) | **not_connected**; login server controlplane.tailscale.com | **Never** | **Ignore — topology tension.** The agreed topology (2026-09-25) is WuBu reaches OUT to the user's gateway API and accepts no inbound connections; joining the VM to the user's Tailscale network cuts against that. Do not connect without revisiting the topology with the user. |
| GitHub connector (`github`) | **not_connected** (official MCP; OAuth + App install + repo selection) | **Never** — parent uses vault token + curl directly | **Ignore** — the vault-token path works; the connector is an alternative, not a gap. |
| Slack (`slack`) | **not_connected** | **Never** | **Ignore** — the user communicates via Telegram + main chat; no Slack workspace in play. |
| Figma / Canva / Replit / Lovable / Vercel / Zite / Wix (`app-creation` builders) | All **not_connected** | **Never** | **Ignore** — Muse artifacts already cover the user's page/app needs; hosted builders matter only for multi-user apps with saved data, which the user hasn't asked for. |
| Asana / Linear / Todoist / Calendly / Evernote / Readwise / Granola / GHL / QuickBooks / Function Health / Healthex / Tessie | Connector docs exist; states not probed (desc-level) | **Never** | **Ignore** — no user need evidenced. |

---

## 2. Ranked adoption list (top 5)

### #1 — Run the first performance analysis of the network's own posts
- **Capability:** `social-content-performance` skill + connected IG/Threads/Facebook CLIs.
- **Why first:** 119 episodes + 79 ST pieces posted, zero performance analysis ever run. It is the largest measurement gap in the whole operation, and it needs no connection, no approval, and no new build — reads only.
- **First step:** run the skill's IG insights read for @waefrebeorn's recent episodes (read-only), then Threads `insights-overview` / `top-posts`, and write the first performance report (what performed, what didn't, per-platform).
- **Blocker:** none.

### #2 — Use `wide-research` as the manager pattern for Loop 3
- **Capability:** `wide-research` skill (parallel subtasks, strict output contract).
- **Why:** loops 1–2 ran as single coordinators; loop 3's seed already has three threads (voicing-gate calibration / CCA on the voicing curve / meta-thread: wubu_synth survey + G7 formalization + break-the-sync probe). Fanning those out in parallel fits the skill exactly.
- **First step:** when sprint 8 lands and loop 3 spawns, brief it through the wide-research manager pattern instead of a single coordinator.
- **Blocker:** none — waits on sprint 8.

### #3 — Connect Spotify, then use `music-discovery` for reference-track research
- **Capability:** `music-discovery` skill + `spotify-api` (currently `not_connected`).
- **Why:** MV planning starts from Suno tracks, but reference research (originals, similar songs, era playlists) is currently manual. Spotify search/playlists would make it a query.
- **First step:** ask the user to connect Spotify (one-tap connect flow); then one test search for a reference track for the next MV.
- **Blocker:** needs the user's connect action.

### #4 — Test spoken delivery: narrate one delivery note
- **Capability:** `spoken-audio` skill + `/opt/hatch/bin/tts`.
- **Why:** the user gets long text sitreps on Telegram; a short spoken delivery note is a genuinely different channel for the same information, and the TTS ban covers MV soundtracks only — not voice notes to the user.
- **First step:** narrate one short delivery note with the next MV delivery and ask the user whether spoken sitreps are wanted.
- **Blocker:** none, but it is a format question — ask, don't assume.

### #5 — Test Meta Ads Ad Library reads for competitor/lilypad research
- **Capability:** `meta_ads` connector (verified connected) + `advertising-campaigns` skill.
- **Why:** Ad Library shows what other creators and networks actually run as ads — competitor creative intelligence the lilypad rotation currently lacks. Reads only; spend needs four separate user approvals.
- **First step:** one Ad Library read on a known creator/competitor keyword; bank anything useful as a lilypad.
- **Blocker:** none for reads.

## 3. The one biggest unused avenue

**Performance analysis of the network's own published work (rank #1 above).** Everything else on this list is a marginal gain or needs a connection. This one is different: the network has shipped 119 episodes and 79 ST pieces across three platforms and has never once measured which of them performed, on which platform, or why. The tooling is already connected and the skill already exists — the gap is purely that nobody has ever run it. The first report is a day's read-only work and it would change what gets made next more than any new generator or connector would.

## 4. Honest limits

- **Muse Mail is closed for this account** (terminal ineligibility, §1g). Do not retry setup; wait for the user to report the in-app card.
- **Video generation cannot take audio, word timings, or a lip-sync parameter** — the native tool synthesizes its own audio; the whole Slopcannon timing stack exists because of this limit, not despite it. Runway (not connected) is the only named alternative and it costs credits.
- **Muse cannot watch or listen to playback** — QC works on frames and transcription, which is why the full-res frame-read discipline exists.
- **Video daily budget (429) is a hard stop** — no tool, skill, or connector raises it; the probe chain is the only route and it runs on the user's standing authorization.
- **Subagents cannot run the live browser** — browser tasks belong to the parent; a survey finding that needs a logged-in check must be handed up, not worked around.
- **Connection-gated items need the user:** Spotify (#3), vidIQ (competitor outliers), any new connector. Nothing on the adopt list requires a purchase.
- **The media library is empty** — photo-grounded capabilities (try-on, reference grounding) have no material.
- **Tailscale conflicts with the agreed topology** — do not connect without revisiting the 2026-09-25 agreement.
- **Hooks are untested here** — the cron mesh works; convert nothing speculatively.
- **Description-level verdicts (§1j, parts of §1k) rest on catalog descriptions, not full SKILL.md reads** — they are marked desc-level and should be re-verified if any of them becomes live work.

## 5. Coverage log (what was actually probed)

- **Docs read in full:** `~/docs/` muse, media, browser, scheduling-and-watching, voice, feed, ideas, self_improvement, artifacts (this session + prior session work).
- **SKILL.md read in full:** social-content-performance, social-publishing, wide-research, generate_podcast, spoken-audio, music-discovery, self-awareness, media-library, device-data, home-control, app-creation, share-ideas, email-management, messaging, knowledge-organization, advertising-campaigns, image-search, task-management, file-hosting, live-page-checks, subscription-status, muse-feedback, documents, goals, place-discovery; plus connector docs muse_mail, runway_mcp, vidiq_mcp, github (prior session).
- **Live status checks run 2026-11-12 ~02:07–02:10 EST (read-only):** not_connected — runway-mcp, vidiq-mcp, canva, figma, replit, slack, dropbox, github, klaviyo, plaid, stripe, gumroad-mcp, printify, peloton, philips-hue, onepassword, tailscale, shopify, spotify-api. Connected — meta_ads (`auth_status: connected`). Terminal-ineligible — muse_mail (`mailbox get`). No `status` subcommand — instagram-cli, threads-cli, facebook-cli (connected per parent context; verify via a read). No CLI binary — gmail, spotify (has `spotify-api`), threads-messages, instagram-messages, descript, jellypod, speak_ai, upload_post, apple-healthkit. Media library — 0 photos. Custom skills: slopcannon, video-api-mastery, visual-mv-forms, persistent_browser_session, delegated_work_recovery (+ recovered-skill-notes). Custom connectors dir: EMPTY.
- **Not probed in full:** the desc-level skills in §1j and parts of §1k; connection states of Gmail, Google Calendar/Drive/Docs, Duffel, FlightAware, and the long tail of business connectors (Asana, Linear, Todoist, Notion, Evernote, Calendly, QuickBooks, etc.) — none evidenced as needed.
