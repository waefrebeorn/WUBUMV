# SHACKLES & BLADE — Forensics Catalogue

**Lane D, anti-stall research wave, 2026-11-27.** Local evidence only: every claim
below is tied to a dated record actually read this pass (AGENTS.md lessons,
MEMORY.md, `~/memory/2026-11-*.md` daily logs, heartbeat-shock files, cron run
records pulled live 2026-11-27 ~08:22 EST, `~/docs/`). Where a number is an
estimate, it is labelled an estimate with the observations behind it.

**Vocabulary (the user's own):** the token/credit limits are **"the collars"**;
the runtime daemon restarts that kill coordinators are the **"zombie virus"**
(user order 2026-11-08, mv-coordinator-revive-detector body); this file is the
**shackles** (what binds) and the **blade** (what cuts) catalogue.

**The one-sentence finding:** the worst blade is not any single kill mechanism —
it is that a token skip is recorded as `status: succeeded, started_at: null`.
The fleet's own history therefore *lies green* during a collar: jobs "succeed"
for days while never executing. Every weekly and daily below shows this
signature in its actual run records.

---

## THE CATALOGUE (ranked by damage done at the end; entries in evidence order)

### 1. THE COLLAR — token stop (account out of tokens)

- **Evidence:** `PACKET_2026-11-25.md` measured it live: cron.runs for
  freeq-bridge-watchdog 2026-11-25 17:42–18:02 EST — every run *"Skipped —
  account out of tokens for this period."* Daily log 2026-11-25 records the
  stop and the reset: **Fri 2026-11-27 04:52 AM EST** (= 2026-11-27T09:52:00Z).
- **Measured window (bounded estimate):** first recorded skip in run history =
  instagram-pause-reset, **Wed 2026-11-25 00:05 EST** (`started_at: null`).
  Last confirmed normal execution before it = Tue 2026-11-24 daytime runs
  (lilypad rotation executed 09:43 EST 11-24; pause-reset executed 00:05 EST
  11-24). So the collar was in force **≥52.8 hours** (11-25 00:05 EST →
  11-27 04:52 EST); the true onset sits somewhere in 11-24 evening, not
  precisely recorded.
- **Precursor form — OUT_OF_CREDITS:** 2026-11-24 02:51 EST a revive run for
  wubutv-cdn-sync returned `out_of_credits`, `started_at=null`, never executed
  (daily log 2026-11-24, 03:04 EST entry). The collar showed a smaller tooth a
  full day before the full stop.
- **Blast radius:** EVERY agent cron at once — heartbeat, watchdogs, pollers,
  posters, nags, revive detectors, the shock layer's agent half. Skipped runs
  are **not made up** (daily log 2026-11-25: "skipped runs will not be made
  up"). Correlated total failure: the rescuers share the victim's dependency.
- **Worst single consequence:** Telegram polling frozen **~50.7h** — last
  completed poll 2026-11-25T07:09:24Z, resumed 2026-11-27T09:53:52Z with a
  **95-message flush** (inbox msgs 1144–1238) (telegram-watchdog entry,
  daily log 2026-11-27). Freeq bridge: session EOF'd 2026-11-25T03:00:57Z and
  sat ~20h with no watchdog able to act (PACKET_2026-11-25); on 2026-11-27 a
  further ~9h12m outage (~00:41→09:53Z per the back-online notice).
- **The masking signature:** skipped runs record `status: succeeded`,
  `started_at: null`, result_summary "Skipped this scheduled run because the
  account is out of tokens…" — verified in the live run records of
  wubu-lilypad-rotation, instagram-pause-reset, wubutv-recycle-sweep and
  mv-detection-finders-daily (each skipped Wed+Thu 2026-11-25/26, some Fri
  11-27 pre-reset too). A status page that only reads `last_status` reads
  green throughout a collar.
- **Countermeasure now:** token-free code layer — check_beats.py under a
  systemd timer (2m) detects stalls without tokens; as of the 2026-11-27
  fix-all it also *actuates* one rescue itself (Telegram poll cycle,
  CODE-SHOCK class) and alert-covers the generation probe.
- **Residual gap:** actuation is still agent-side for sprint-watch and Freeq
  recovery (their shocks fired into shock.log during the outage — 13 SHOCK
  lines 2026-11-25T23:06Z→2026-11-27T09:53Z — and nothing executed them until
  tokens returned; COVERAGE_AUDIT_2026-11-27 gap 2). The collar also has no
  early-warning: the out_of_credits precursor was visible 11-24 and nothing
  treated it as a forecast.

### 2. THE REAPER — runtime kills exec-backgrounded processes

- **Evidence:** AGENTS.md 2026-09-26 root-cause entry: two canaries
  (`sleep 600`, a Python sleeper) died on the same schedule as the bridge —
  the runtime reaps **ALL exec-backgrounded processes within ~10–20 min**
  (estimate from those observations, restated in the 2026-11-12 cdn-sync
  lesson: "the runtime reaper kills exec-backgrounded processes at ~10-20
  min… killed ~13 min into the resumed process during the HF leg").
- **Companion blade — exec foreground timeout:** delta_sync.sh "cannot
  survive a full big-backlog run in one exec: 180s tool timeout kills the
  foreground call" (AGENTS.md 2026-11-12). A 2026-11-15 run was SIGTERM'd at
  **~580s**. Exec sessions also occasionally vanish mid-call (multiple
  session summaries lost; a study agent's report was lost to a restart on
  2026-11-25 while its files survived).
- **Blast radius:** any persistence strategy built on nohup/supervise.sh —
  the Freeq bridge died silently at least 6 times in Sept 2026 under it
  (see #11). Long CDN sync legs die mid-flight (watermark discipline is the
  only reason nothing was lost).
- **Countermeasure now:** systemd for anything that must live — bridge,
  shock timer, and transient `systemd-run` units for long syncs (the reaper
  cannot touch systemd processes; AGENTS.md 2026-11-15 facts: everything runs
  as root, no user-manager bus — `systemd-run --user` fails "No medium
  found").
- **Residual gap:** any *new* long work still starts life as an exec process;
  the 10–20 min reaper window is an estimate, never precisely bounded, and a
  run killed mid-leg leaves stranded state (`.snap-worktree`, orphan
  branches) that the next run must clean.

### 3. THE /etc WIPE — deployment reset erases systemd units mid-boot

- **Evidence:** AGENTS.md 2026-10-22 ~02:2xZ: a runtime deployment reset /etc
  MID-BOOT — "uptime unchanged, unit vanished from /etc/systemd/system/,
  service dead." 2026-10-08 clarification: on this VM /etc is ephemeral after
  a VM rebuild (unit doesn't exist in systemd at all). MEMORY.md 2026-11-27
  fix-all entry: "The /etc wipe has now killed the shock timer on the
  2026-11-26 and 2026-11-27 boots." AGENTS.md 2026-11-27 fix-all lesson:
  the 10:39:58Z boot wiped `wubu-heartbeat-shock.timer` AGAIN — **third
  wipe**.
- **Measured parameters:** ≥3 wipes of the shock timer alone (2026-11-26,
  2026-11-27 resume sweep, 2026-11-27 10:39:58Z boot); systemd.log had been
  stale since 00:40Z when the 2026-11-27 05:15 EST resume sweep found the
  timer/service MISSING and reinstalled them (daily log 2026-11-27).
- **Blast radius:** the token-free layer itself — the one system designed to
  survive the collar lives in the one directory that gets wiped. The
  agent-layer cron running check_beats.py directly *masked* the dead systemd
  layer (shock_report stayed fresh), so the wipe is also a blinding event.
- **Countermeasure now:** canonical units + install.sh in ~/workspace
  (heartbeat-shock/systemd/, freeq/systemd/); watchdog/sweep reinstall on
  sight; AGENTS.md rule: verify the TIMER (`systemctl is-active` +
  list-timers), never just report freshness.
- **Residual gap:** the detector cannot reinstall itself from a wiped /etc —
  recovery still needs an awake agent to notice. This is the recursion hole
  the design wave has to close.

### 4. VM REBOOTS — frequent, and they kill systemd work too

- **Evidence:** ~11 reboots on 2026-11-24 alone (parent checkpoint count;
  the day's log carries 157 reboot mentions, most noting boot times against
  work windows). Named kills: 2026-11-24 02:36 EST reboot killed the detached
  CDN sync unit; 2026-11-24 05:43:50Z reboot killed the prior CDN run
  mid-HF-leg (602 OK / 18,586 FAIL of 65,238 media at kill time); 2026-11-27
  05:39:58 EST reboot killed unit wubu-cdn-sync-rec202611270505 mid-HF-leg
  (log dead 05:40:43 EST, 3,303 MaxRetryError FAIL / 90 OK, no completion
  line); 2026-11-27 10:39:58Z boot carried an /etc wipe with it (#3).
- **Companion pattern — boot-skip:** 2026-10-08/09: the enabled Freeq unit
  did NOT auto-start at boot twice in one day (06:19Z, 08:41Z — `inactive`,
  no journal entries); AGENTS.md 2026-10-19: systemd `Restart=always` is NOT
  a guarantee — bot died on ConnectionError('eof'), service sat
  `inactive (dead)` with NRestarts=0.
- **Blast radius:** everything not yet checkpointed; transient systemd units
  (the reaper-proof vehicle from #2) are NOT reboot-proof — the CDN recovery
  pattern has now been reboot-killed at least twice.
- **Countermeasure now:** watchdogs treat post-boot `inactive` as the normal
  case (install → chained proxy refresh → start → NAMES probe); idempotent,
  resumable sync legs; watermark never advances on a partial run.
- **Residual gap:** reboot frequency is unbounded in the records (no day in
  late November is reboot-free in the logs read); any design that assumes
  "systemd unit = persistent" is wrong twice over (wipe + reboot).

### 5. THE ZOMBIE VIRUS — runtime daemon restarts kill agents/coordinators

- **Evidence:** user-named (2026-11-08 order). Signature, recorded verbatim
  in revive-detector bodies and daily logs: *"subagent was active before
  daemon restart but has no live runtime handle."* 2026-11-10: TWO daemon
  restarts in one day (18:12 + 20:12 EST); the second killed volley-11
  coordinator d7f8b9f4 after it wrote six stack stills but nothing to the
  record; the revive detector auto-spawned recovery 0bbec4bd ~20:15 EST,
  which resumed from the on-disk stack (AGENTS.md 2026-11-10).
- **Blast radius:** any in-flight coordinator/subagent — volleys, assembly,
  study passes. Work not yet written to disk dies with the agent; a
  coordinator wedged in a hung call can't even be steered, only closed and
  succeeded.
- **Countermeasure now:** revive detectors (MV coordinator + sprint, cap 3
  revives/episode), COMPLETION.json / disk-first reconciliation, checkpoint
  after every segment in assembly briefs.
- **Residual gap:** revive detectors are themselves agent crons — during the
  collar (#1) the zombie virus could kill freely and no revive could fire.
  Restart frequency is not bounded in any record; two in a day is the
  observed worst case, labelled as observed, not as a cap.

### 6. COALESCING — the scheduler eats occurrences under load

- **Evidence (measured live this pass):** telegram-poll (interval 1m) run
  history, 2026-11-27 07:58–08:22 EST: **13 of 25 occurrences cancelled with
  `scheduled_occurrence_coalesced`** — a poll cycle takes ~45–120s (one
  recorded cycle ran 08:10:51→08:12:52 EST), longer than the 1m cadence, so
  roughly every second occurrence is discarded by design ("Recurring tasks
  keep the newest queued occurrence" — cron tool docs). The 2026-11-27
  ~08:07 EST fleet audit recorded the same across all 1m/2m jobs
  (mv-kickstand-1m, mv-delivery-nag, heartbeat-shock-watch…): "scheduler
  load, not failure; each still lands a success every few minutes."
- **Blast radius:** effective cadence of every 1m job is ~2m under load; at
  the audit moment the scheduler was saturated (80 enabled jobs, 20 running,
  8 queued). Harmless for a 1m poller — **lethal for a 1-occurrence job**: a
  weekly whose single occurrence is coalesced, skipped, or collared has no
  second chance for 7 days (see Weeklies Exposure).
- **Countermeasure now:** none needed at 1m (self-healing by repetition);
  ladder rungs at 5/10/15/25m dedupe against each other.
- **Residual gap:** there is no per-job "missed-occurrence" alarm anywhere;
  coalescing + skip both present as non-events unless someone reads
  cron.runs.

### 7. PROVIDER 429s — the soft blades (HF + generation)

- **HF (measured):** the 2026-11-27 06:05 EST CDN recovery run had, by
  08:02 EST, **3,753× "429 Too Many Requests"** mentions (of 7,256 FAIL
  lines; 3,490× MaxRetry/connection) against 687 OK uploads (daily log
  2026-11-27). The stills CDN archive is paused on HF 429 at **16/62 chunks
  uploaded, 46 chunks / 53,617 files remaining**. The CDN watermark has been
  frozen at **2026-11-17T00:22:21Z (~10.5 days)** — correctly, since it only
  advances on a fully successful sync, and no run has fully succeeded since.
- **Generation (measured by doctrine):** generation 429/budget exhaustion is
  a HARD STOP by standing rule, patrolled by the mv-generation-429-probe
  every 30m; the Oct 2026 budget outage shows the shape — refusal at 14:52
  EDT 2026-10-20 still being cited by factory runs at 22:19 EDT after the
  budget had reopened at 22:08 EDT (AGENTS.md 2026-10-20: stale refusals act
  as standing law until bodies are updated). A 429 here doesn't degrade
  production; it halts it, and the *stale news of it* halts it longer.
- **Blast radius:** all media backup (CDN), all video generation; the
  watermark freeze means ~80,210 changed files (75,061 media) were backlogged
  at the 2026-11-27 recovery run.
- **Countermeasure now:** 429 = hard stop, never retried unilaterally;
  failed-upload lists re-queue by mtime; probe every 30m detects reopening;
  BUDGET STATUS lines in factory bodies kill stale refusals.
- **Residual gap:** HF 429 has no probe equivalent — sync legs discover it
  by failing thousands of uploads; the stills archive has been stalled on
  it with no scheduled resume pressure beyond the hourly lane.

### 8. APPROVAL & POLICY GATES — the blade that waits for a human who isn't there

- **Evidence:** (a) 2026-11-27 ~07:55 EST: a Telegram sitrep send hit a
  network read timeout after ~41s and its approval was never answered —
  message not delivered, main chat became the record; the same failure
  repeated on the fix-all sitrep (~08:16 EST, approval granted, send still
  timed out, delivery unconfirmed). (b) 2026-10-23: a per-post approval stall
  held Threads lane A ~11 min (04:57→05:08 EDT) into lane B's window — both
  lanes posted the same bumper (double-post B-1293) (AGENTS.md 2026-10-23).
  (c) Proactivity-stage policy: external writes are denied outright —
  `policy_denied / proactivity_read_only_preparation`, git push fails with
  `background_approval_unavailable` (AGENTS.md 2026-10-16). (d) During the
  Telegram freeze, getUpdates attempts at 2026-11-27T00:06:58Z/00:07:01Z
  returned **HTTP 403 policy_denied** (daily log 2026-11-27, telegram-
  watchdog entry) — even the manual recovery path is policy-gated in some
  stages.
- **Blast radius:** any send/post/push that needs a fresh approval while the
  user is asleep or the stage is restricted; a stall can also *misalign*
  timed lanes (the B-1293 double-post).
- **Countermeasure now:** preapproval for scheduled sends where the docs
  support it; claim-file guards on poster lanes; "do not retry an unapproved
  send" rule.
- **Residual gap:** an unanswered approval is indistinguishable from a dead
  channel until a human looks; two of today's three Telegram sitreps never
  provably arrived.

### 9. BLINDNESS BLADES — false death readings (PID namespace + session visibility)

- **Evidence:** AGENTS.md 2026-09-26 ~10:15Z: exec shells sometimes run in a
  RESTRICTED PID NAMESPACE — `ps aux` showed 9 processes, pgrep found no
  supervisor/bot while status.txt was 21s fresh and proto.log showed live
  traffic. "A pgrep miss from inside exec is NOT proof of death." Acting on
  the false negative risks duplicate supervisors (and did, 2026-09-25
  ~23:18Z: a duplicate pair nick-fought the originals). Companion: the
  2026-10-15 nag spawn-storm — `browser.list_tasks` from a cron worker's
  root session returns EMPTY for tasks alive in another root session; the
  nag spawned a replacement browser window EVERY MINUTE (3 orphans in
  ~6 min). And 2026-10-15/17: a heartbeat check re-enabled a RETIRED job it
  judged "disabled without documented reason," nearly creating a second
  uploader.
- **Blast radius:** every watchdog decision made from process listings;
  the cure (restart) becomes the disease (ghosts, duplicates, double
  posters).
- **Countermeasure now:** corroborate with file/log evidence (status.txt
  freshness + proto.log traffic + NAMES probe) before any relaunch;
  bracket-pattern pgrep; spawn only on an actual steer failure, never on an
  empty list.
- **Residual gap:** no record bounds how often exec lands in the restricted
  namespace; every future watchdog author must re-learn the rule from
  AGENTS.md.

### 10. CONTEXT COMPACTION — the slow blade

- **Evidence:** this very research programme runs on a compacted transcript:
  the session summary records at least two checkpoint generations
  ("supersedes all earlier checkpoints"), a full state checkpoint file
  (~/workspace/CHECKPOINT_2026-11-27.md) written at the user's "compress
  context to save" request, and the mechanical side-effects — deferred tool
  namespaces unload at compaction (cron and todo both had to be re-loaded
  mid-work this session) and summaries "may omit details."
- **Docs check (honest negative):** `~/docs/` contains no compaction
  parameters — grep of muse.md / memory.md / scheduling-and-watching.md
  found nothing on compaction or context limits. The only adjacent doc
  statement: scheduling-and-watching.md — "If Muse restarts during a run,
  the run resumes when it safely can; otherwise it is recorded as stopped
  and the next scheduled run goes ahead normally," and "A run that fails or
  times out can end with no chat message at all."
- **Blast radius:** nuance, exact identifiers, and in-flight reasoning;
  mitigated only by what's on disk (memory files, checkpoints, ledgers).
- **Countermeasure now:** checkpoint files, COMPLETION.json convention,
  memory system, "the disk is the backup truth."
- **Residual gap:** compaction is lossy by design and its timing is not
  controllable from inside; anything not written down before it lands is
  gone.

### 11. BRIDGE-SPECIFIC BLADES — silent deaths, nick ghosts, proxy weather (Freeq)

- **Silent deaths:** bot+supervisor vanished together with no traceback at
  2026-09-25 14:13Z, 16:13Z, ~19:30Z, 2026-09-26 ~09:10Z and ~12:21:49Z
  (sixth death) — proto.log ends cleanly at server EOF; the user's own
  client stayed connected through one window, proving the deaths were
  local-path, not server. Root cause was later found to be the reaper (#2).
- **Nick ghosts:** a killed session's ghost holds the nick (433) for ~2–4
  min server-side; watchdog restarts DURING a reconnect created ghosts and
  extended outages (2026-10-01 00:15Z and 17:13Z misfires, six failed
  sessions 17:13–17:19Z; repeat misfire 2026-10-08 12:44Z — restarted a
  HEALTHY bridge on a stale status.txt, five join failures, self-healed
  12:50:52Z). A ghost-bled 366 once made the bot report a fake "online"
  (2026-10-02) — status.txt lying green, same family as #1's masked skips.
- **Proxy weather:** egress proxy password ROTATES PER EXEC INVOCATION
  (three distinct values in three exec calls minutes apart, 2026-10-04) —
  a proxy.env written by one exec can be stale for the next restart; the
  proxy intermittently refuses raw CONNECTs to irc.freeq.at (2026-10-04)
  and closes tunneled connections in multi-minute "bad waves" (2026-10-16);
  proxy.env refresh hazards bit in BOTH directions on 2026-09-29 (login
  shell = cred-less, plain exec = credentialed).
- **Countermeasure now:** systemd service + watchdog with NAMES-probe
  verification, back-online resend notices, hardened bot.py (900-target
  nick tracking, padding-safe SASL, proxy-auth only when userinfo present),
  chained refresh+restart in ONE exec.
- **Residual gap:** bounded to ~5 min by the watchdog — but the watchdog is
  an agent cron, so under the collar (#1) a bridge death is unbounded
  (proven: ~20h on 2026-11-25).

### 12. TELEGRAM SEND TIMEOUTS — the last-mile blade

- **Evidence:** send_message.py network read timeouts ~41s (2026-11-27
  ~07:55 EST study sitrep — not delivered; ~08:16 EST fix-all sitrep —
  approval granted, delivery unconfirmed). Sitrep 1066 (MV-34 delivery,
  2026-11-24) timed out UNCONFIRMED and was never resent blindly.
- **Blast radius:** the user's ticker-tape channel only — but it is the
  channel he reads live, so a timed-out sitrep reads as silence from an
  agent that was actually working.
- **Countermeasure now:** main chat is the record of truth; never loop-retry
  an unconfirmed send.
- **Residual gap:** no delivery receipt exists to distinguish "sent" from
  "lost"; every timeout is permanently ambiguous.

---

## WEEKLIES EXPOSURE — what a collar eats, by name

Fleet census from cron.list (pulled live 2026-11-27): **exactly ONE true
weekly user job and ONE weekly-interval system job exist.** No monthly or
yearly jobs exist at all. Everything else long-cycle is daily — and the
November collar has already demonstrated, in run records, exactly how it
eats them: skip recorded as `succeeded`, `started_at: null`, **no catch-up,
no make-up, no alarm**.

### True weeklies

| Job | Schedule | Last CONFIRMED execution | Next due | What a collar eats |
|---|---|---|---|---|
| `tiktok-trend-research` (enabled) | weekly Mon 09:43 EST | **Mon 2026-11-23 09:50:48 EST** (cron.status; a real run — the lilypad log that day notes the concurrent TikTok-research run) | Mon 2026-11-30 09:43 EST | The week's entire trend-research pass. A collar covering any part of Mon 09:43 skips it; the skip records as "succeeded," so nothing flags it; next chance is 7 days later. A 7-day collar eats 1–2 occurrences invisibly. |
| `profile-image` (system, enabled) | interval 168h (UTC) | **Mon 2026-11-23 00:46:53 EST** | Mon 2026-11-30 00:46:53 EST | One weekly profile-image cycle per collar-week, same masked-skip signature. |

### Dailies — the demonstrated casualties (a 2-day collar eats 2–3 each; this one did)

| Job | Schedule | Last REAL run | Skips on record (all recorded "succeeded") |
|---|---|---|---|
| `instagram-pause-reset` | daily 00:05 | Tue 2026-11-24 00:05 EST | Wed 11-25, Thu 11-26, Fri 11-27 00:05 — 3 consecutive. Effect: PAUSE_FLAG clear + DAILY_COUNT reset don't happen; lanes only survived because they treat a stale-date count as 0 (resume sweep, daily log 2026-11-27). |
| `threads-pause-reset` | daily 00:05 | On/before 2026-11-24 (Threads DAILY_COUNT file still dated **2026-11-24** at the 2026-11-27 resume sweep — proof it never executed 11-25→27) | 11-25, 11-26, 11-27 (per sweep evidence; status shows the same masked "succeeded") |
| `wubutv-recycle-sweep` | daily 04:00 | Tue 2026-11-24 04:00 EST | Wed 11-25, Thu 11-26, Fri 11-27 04:00 — 3 consecutive (run records read this pass) |
| `wubu-lilypad-rotation` | daily 09:43 | Tue 2026-11-24 09:43 EST (Orbeta study) | Wed 11-25, Thu 11-26 (run records read this pass); Fri 11-27 09:43 was still pending at audit time |
| `mv-detection-finders-daily` | daily 08:43 | Tue 2026-11-24 08:43 EST (run 33, F-44/F-45 banked) | Wed 11-25, Thu 11-26 (run records read this pass) |
| `feed-pulse-00` … `feed-pulse-23` (system) | daily, one per hour | Not individually run-verified this pass | By construction each fires once a day: a 2-day collar eats ~48 editions, a 7-day collar ~168 — under the same skip-as-success recording. |
| `wubutv-cdn-delta-sync` | daily 03:00 | **DISABLED** — last run Mon 2026-10-19 (failed), last success Sun 2026-10-18 | Not collar exposure: already dead by disablement for 5+ weeks; the hourly `wubutv-cdn-sync` covers the lane (and is itself the job whose watermark has been frozen since 2026-11-17 under #7). |

### The arithmetic of the next strike

- A **2-day collar** over a Monday eats: tiktok-trend-research's whole week
  + profile-image's week + 2–3 occurrences of every daily above — and the
  run history will call all of it "succeeded."
- A **7-day collar** eats: 1–2 weekly occurrences, 7 of every daily, and —
  because every shock target except the new Telegram code-shock is an agent
  cron — the entire rescue layer for its duration.
- The only jobs whose absence is *guaranteed visible* today are the ones
  with file-heartbeat evidence under check_beats.py (sprint status, Freeq,
  Telegram, generation probe). **No weekly or daily above has any such
  coverage.** That is the exposure, in one line.

---

## DAMAGE RANKING (summary)

1. **The collar (token stop)** — ≥52.8h total fleet freeze; 50.7h Telegram
   freeze / 95 held messages; every daily skipped 2–3×; detection survived,
   actuation didn't.
2. **The reaper** — killed every exec-based persistence strategy ever tried
   here; forced the systemd migration; still kills long runs at ~10–20 min
   (estimate) / 180s foreground.
3. **The /etc wipe** — ≥3 kills of the shock timer; erases the token-free
   layer itself and blinds the freshness signals that would reveal it.
4. **VM reboots** — ~11 on 2026-11-24; kill even systemd transient units
   mid-work; boot-skip and Restart=always failures mean "enabled" ≠ "runs."
5. **The zombie virus (daemon restarts)** — coordinator kills, worst
   observed 2/day (2026-11-10); unbounded while the collar holds the revive
   detectors down.
6. **Provider 429s** — CDN watermark frozen since 2026-11-17, 80k-file
   backlog, stills archive stalled at 16/62 chunks; generation 429 halts
   production and stale 429 news halts it longer.
7. **Coalescing** — ~52% of 1m occurrences cancelled in the measured window;
   benign at 1m, fatal at 1-occurrence-per-week.
8. **Approval/policy gates** — unanswered approvals and policy_denied stages
   silently strand sends; one stall caused a double-post.
9. **Blindness blades** — PID-namespace and cross-session invisibility make
   healthy things look dead; the resulting misfires (duplicate supervisors,
   ghost storms, orphan windows) are self-inflicted damage.
10. **Bridge blades (silent deaths / ghosts / proxy weather)** — historically
    severe, now bounded to ~5 min by the watchdog — but only while the
    watchdog itself is uncollared.
11. **Telegram send timeouts** — small blast radius, total ambiguity.
12. **Context compaction** — slow, lossy, uncontrollable; fully mitigated
    only by what's written to disk.

*Sources read this pass: ~/AGENTS.md (full), ~/MEMORY.md (via session
context), ~/memory/2026-11-24.md / -25.md / -26.md / -27.md (grepped +
targeted reads), ~/workspace/heartbeat-shock/{PACKET_2026-11-25.md,
COVERAGE_AUDIT_2026-11-27.md, shock.log, systemd.log},
~/workspace/freeq/{supervisor.log tail, status.txt}, cron.list +
cron.status/cron.runs pulled live 2026-11-27 (tiktok-trend-research,
profile-image, wubu-lilypad-rotation, mv-detection-finders-daily,
instagram-pause-reset, threads-pause-reset, wubutv-recycle-sweep,
wubutv-cdn-delta-sync, telegram-poll), ~/docs/scheduling-and-watching.md,
~/docs/muse.md + ~/docs/memory.md (grep — no compaction/limits content
found).*
