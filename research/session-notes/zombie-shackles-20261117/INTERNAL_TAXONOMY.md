# ZOMBIE SHACKLES — Internal Taxonomy

**Study:** INTERNAL ARCHAEOLOGY wave, ZOMBIE SHACKLES study.
**Order:** user, Telegram msg 597, 2026-11-17 ~21:40 EST — "study how to solve your zombie shackles."
**Scope:** our own record only. Sources: `~/AGENTS.md` (read in full), `~/MEMORY.md`, daily logs `~/memory/2026-09-25.md` … `~/memory/2026-11-17.md` (incident greps), and the detector cron bodies under `~/workspace/goals/*/crons/`.
**Method note:** every class below carries at least one dated incident with a file citation. "Mitigation" names what exists today; "Worked?" judges it on evidence, not intent; "Gap" is what still loses work, loses time, or needs a parent/human rescue.

---

## The detector ladder as it stands (the immune system being audited)

| Layer | Job | Cadence | Watches | Acts or reports? |
|---|---|---|---|---|
| Kickstand ladder | mv-kickstand-1m/5m/10m/15m/25m | 1–25m | MV project stalls (progress/take mtimes) | Reports only |
| Volley/cannon watches | mv-volley-firing-watch, mv-cannon-firing-nag, mv-generation-step-tracker, mv-volley-completeness-nag | 1–10m | Live generation activity | Reports only |
| Delivery nags | mv-delivery-nag, mv-delivery-closing-nag | 1–10m | Finished-but-undelivered masters | Reports only |
| Coordinator revive detector | mv-coordinator-revive-detector | 5m | Dead MV coordinators (daemon-restart signature) | **Acts** — spawns recovery coordinators, cap 3/episode |
| Coordinator report watch | mv-coordinator-report-watch | 10m | COMPLETED-UNSEEN + DEAD-NON-MV agents | Reports only |
| Run revive detector | wubutv-run-revive-detector | 15m | Dead/zombie scheduled runs (station, posters, CDN) | **Acts** — cron.run, cap 3/24h, out_of_credits rule |
| Sprint heartbeat system | mv-sprint-heartbeat-watch, mv-sprint-revive-detector, heartbeat whitelist registry | 5m | C-sprint coordinators via `.beat` files | Acts (revive) |
| Encode size watch | mv-encode-size-watch | 5m | Runaway masters >250 MB without a delivered flag | Reports only |
| Bridge watchdogs | freeq-bridge-watchdog, telegram-watchdog | 5m | Freeq bridge (systemd + NAMES probe), Telegram poller | Acts (restart) |
| Meta-nag | mv-meta-nag | 1h | The 19 MV nags above, via daily-log traces | Reports only |

The ladder is real and it works — most classes below were *found* by it. The taxonomy is about where it still leaks.

---

## CLASS Z-1 — The exec reaper (runtime kills backgrounded processes at ~10–20 min)

**Mechanism:** any process backgrounded from an exec call is reaped within ~10–20 minutes regardless of nohup/setsid/supervisor wrappers.

**Incidents:**
- 2026-09-25/26: Freeq bridge bot + supervisor vanished together six times in two days, no traceback, no OOM (`AGENTS.md`, lessons 2026-09-25 ~17:48Z, ~19:42Z; 2026-09-26 ~09:10Z, ~12:35Z).
- 2026-09-26 ~13:30Z: root cause proven with canaries — `sleep 600` (PID 6378) and a python sleeper (PID 6474) died on the same schedule as the bridge (`AGENTS.md`).
- 2026-11-12 ~12:45 EST: delta_sync.sh killed ~13 min into a resumed HF leg after the GitHub leg completed (`AGENTS.md`).
- 2026-11-15 ~18:25 EST: delta_sync SIGTERM'd at ~580s mid-run on a 1,997-file backlog (`AGENTS.md`).

**Mitigation today:** anything that must live runs under systemd (bridge migrated 2026-09-26; CDN big-backlog runs relaunched as transient systemd units, 2026-11-15 recipe). systemd processes are immune to the reaper.

**Worked?** Yes — the bridge has not died of reaping since the migration; every later bridge outage is a different class (Z-2, Z-11, Z-15).

**Gap:** the mitigation is *conventional, not structural*. Any new long-running work started the obvious way (exec + nohup) silently re-enters this class, and nothing warns the spawner. The CDN recovery path (notice the kill → verify state → relaunch as a systemd unit) is still executed by hand/parent each time; the hourly cron body itself launches delta_sync the killable way and relies on the worker/unit dance around it.

---

## CLASS Z-2 — VM reboots and runtime deployments (the floor itself moves)

**Mechanism:** the VM reboots frequently and unpredictably; a runtime deployment can also reset the ephemeral `/etc` *mid-boot* with uptime unchanged.

**Incidents:**
- 2026-11-17 alone: boots at ~00:22, 02:24, 04:43, 06:23, 08:24, 10:24, 12:46, 14:55, 17:03, 19:03, ~21:13 EST — eleven in one day (`~/memory/2026-11-17.md`, kickstand/watchdog entries).
- 2026-10-22 ~02:2xZ: `/etc` reset mid-boot; the Freeq systemd unit vanished from `/etc/systemd/system/` while uptime showed no reboot (`AGENTS.md`).
- 2026-10-08 ~06:35Z and twice on 2026-10-09 (06:19Z, 08:41Z): unit enabled but did **not** auto-start at boot — `inactive`, no journal entries (`AGENTS.md`). Pattern is inconsistent (2026-10-09 23:26Z boot *did* auto-start), so it must be checked every run.
- 2026-11-17 14:55:39 EST reboot: mv-kickstand-1m run a0f546d5 (scheduled 14:54:59) was left **in the execute phase for 106+ minutes** — a zombie run *record*: not failed, not succeeded, just in flight forever, with a second run queued behind it (`~/memory/2026-11-17.md`, mv-meta-nag alerts 15:40 and 16:40 EST). It cleared on its own by ~18:25 EST; nothing reaped it.

**Mitigation today:** watchdogs check `uptime -s` first and treat post-boot `inactive` as a reboot gap, not a failure (install.sh → chained proxy refresh → `systemctl start` → NAMES probe). Back-online notice protocol bounds message loss.

**Worked?** Mostly — bridge recoveries after reboots are routine and self-verified (e.g. 2026-11-17 22:04–22:08Z, NAMES-verified, notice sent).

**Gap:** (1) In-flight cron runs are not checkpointed across reboots — a run mid-write at reboot time loses its work product silently unless the job body was written idempotently. (2) The stuck-"executing" run record (a0f546d5) has **no reaper**: cron.status showed it in flight for over an hour and a half; only the meta-nag's log-trace heuristic noticed anything was wrong, and it could only alert, not clear it. (3) Eleven reboots a day means every long task must assume interruption as the *normal* case — most job bodies still assume the opposite and treat reboot losses as exceptions.

---

## CLASS Z-3 — Daemon restarts kill subagent coordinators ("no live runtime handle")

**Mechanism:** a runtime daemon restart kills a running subagent outright. The record reads: *"subagent was active before daemon restart but has no live runtime handle or restart checkpoint."* Work done but not yet written to disk is gone; the agent does not resume.

**Incidents:**
- 2026-11-04 ~06:20 EST: MV-3 volley-7 agent died in a daemon restart **after firing all 6 takes but before writing QC/progress records** — takes safe, bookkeeping lost; parent dispatched a recovery QC agent (`~/memory/2026-11-04.md`).
- 2026-11-08 ~20:10 EST: MV-8 assembly coordinator a4967f48 died on a daemon restart with **zero disk footprint**; the kickstand ladder escalated through three alerts before the parent re-spawned (`~/memory/2026-11-08.md`, multiple rung entries).
- 2026-11-10 ~20:12 EST: **second daemon restart of that day** (first 18:12) killed volley-11 coordinator d7f8b9f4 after it wrote six stack stills but nothing to the record (`AGENTS.md`).

**Mitigation today:** mv-coordinator-revive-detector (5m) detects the death signature and spawns a recovery coordinator with a resume-from-disk brief; recovery briefs mandate checkpoint-after-every-step and idempotent steps ("DAEMON-RESTART HARDENING" block in the detector body). The 2026-11-10 recovery (0bbec4bd) read back all six orphaned stills, passed them, and resumed from the stack instead of redoing it (`AGENTS.md`, 2026-11-10 ~20:12 EST).

**Worked?** Yes when it fires — the resume-from-disk pattern is proven. Detection latency is bounded by the 5m cadence plus the two-consecutive-runs rule for no-dead-record cases.

**Gap:** (1) The cap is 3 revives per episode; two daemon restarts in one day are *observed*, so a bad day can exhaust the cap and strand an episode on the parent. (2) Revive quality depends entirely on how much the dead coordinator checkpointed — a coordinator that dies before its first disk write (a4967f48) leaves the recovery nothing to resume from; the full step is re-done. (3) The detector only covers MV assembly/volley coordinators. Other coordinator classes (research, writing, adoption) are covered only by the report-watch's DEAD-NON-MV *alert* — no auto-revive (see Z-5).

---

## CLASS Z-4 — sqlx pool timeouts: the worker dies, the work survives (or doesn't)

**Mechanism:** scheduled-job workers die on database transport (`sqlx pool timed out while waiting for an open connection`) mid-task. Two sub-shapes: (a) the worker dies but its shell script, running under a systemd unit, completes anyway; (b) the worker dies and nothing was ever started.

**Incidents:**
- CDN sync, repeatedly: run dbf0be53 (2026-11-09 02:05 EST) "FAILED on transport (sqlx pool timeout) — worker never executed" while other runs' delta_sync.sh completed under its unit despite the worker's failure (`~/memory/2026-11-09.md`; pattern re-confirmed 2026-11-17 20:05 EST run — worker failed, delta_sync still running on disk, detector held).
- Frequency: `sqlx` mentions in daily logs climb through November — 31 on 2026-11-09, 73 on 2026-11-16, 20 on 2026-11-17 (grep counts, `~/memory/2026-11-*.md`).
- 2026-11-17 20:09 EST: even the report-watch's own `subagent.list` calls failed twice with sqlx statement timeout before a third succeeded (worker report, run e12897c0).

**Mitigation today:** disk-is-truth rules per job (CDN: the watermark governs, never the run status — written into wubutv-run-revive-detector's body); the revive detector **holds** instead of reviving when the script is verifiably still running, avoiding a duplicate sync.

**Worked?** The hold logic works — no duplicate CDN sync has been fired into a live one since the rule was written (the 2026-11-10 disaster in Z-9 predates it).

**Gap:** (1) When the worker dies, the run's *report* dies with it even when the script succeeds — counts and results are unrecoverable (see Z-7). (2) sqlx deaths are indistinguishable at first glance from never-started runs; every detector pass burns effort re-deriving which sub-shape it's looking at from disk evidence. (3) The transport layer itself is unmitigated — it is the single most frequent killer in the November record and there is no retry/backoff at the worker level; the schedule (next hourly run) is the only backstop.

---

## CLASS Z-5 — COMPLETED-UNSEEN: finished work whose report never arrives

**Mechanism:** a coordinator completes successfully — deliverable on disk, final response written — but the parent never sees the report. Without an external eye, the work sits "done" forever while the parent believes it is still running or never checks.

**Incidents (the two that created the class):**
- 2026-11-09 01:57 EST: MV-8 assembly coordinator #3 (322b027e) completed with the verified v2 master on disk; report never reached the parent.
- 2026-11-09 00:01 EST: 5-shows writing coordinator (fdaf0f40) completed with all 5 treatments on disk; report never arrived.
- Both were found only because the parent happened to check subagent.list (mv-coordinator-report-watch body, `crons/minutely/mv-coordinator-report-watch__interval@10m.md`).
- The class kept recurring through 2026-11-17: the day's study/adoption agents (Higgsfield, blender adoption, taste aggregator, NIGHT LIST ear-test, etc.) repeatedly completed with reports lost in transit and were recovered from disk artifacts by the parent.

**Mitigation today:** mv-coordinator-report-watch (10m): flags done + `seen_at` null + completed >15 min ago, spot-checks the claimed deliverable on disk before alerting, dedupes per agent id, re-alerts every 6h.

**Worked?** Detection works — the parent consumed and retired keys for every 2026-11-17 case. But note the recovery half: **the watch only alerts; a human-attention parent must still recover the work by hand** (read the disk artifacts, synthesize the result, retire the key). On 2026-11-17 that loop ran 15+ times.

**Gap:** (1) No auto-recovery: if the parent is asleep or compacted, finished work waits indefinitely — the alert fires into a chat nobody is reading. (2) The dedupe file is load-bearing and fragile (see Z-12): a 2026-11-11 compaction that dropped CONSUMED keys nearly re-flagged sprint-4 agent fe5960dc; the file now holds ~500 keys and grows monotonically. (3) The watch's own data source (subagent.list) is subject to Z-4 sqlx timeouts.

---

## CLASS Z-6 — out_of_credits: the revive that never executes

**Mechanism:** a revive (or any queued run) returns result `out_of_credits` with `started_at` null — it never executed, produced nothing, and (before the rule) silently burned the job's revive budget.

**Incidents:**
- 2026-11-09: **seven consecutive** CDN revives returned out_of_credits (00:35, 00:52, 03:21, 03:36, 03:51, 04:20, 04:35 EST); the watermark stayed stale 3h30m with 5,085 files newer until a *scheduled* run — not a revive — finally cleared the backlog at 01:19:38 EST (`~/memory/2026-11-09.md`).
- 2026-11-16/17: the pattern recurred — revive chain e34b010c → 3f709450 → af1a3695 → b35e91b0 all never executed; revives_24h held at 0 after decrements; a later scheduled run executed instead.

**Mitigation today:** the OUT_OF_CREDITS RULE in wubutv-run-revive-detector's body (2026-11-09): a never-executed revive does not count toward the cap; the detector decrements and retries the same failed run_id uncounted.

**Worked?** The accounting works — the cap is no longer burned by phantom revives. But the *revive itself* does not work during a credit drought: the detector can retry indefinitely and every retry is equally inert.

**Gap:** there is **no escalation path** for a sustained credit drought. The detector retries quietly; nobody is told "revives have been futile for N hours, the credit pool is the blocker" until a parent happens to read the detector's log lines. During the 2026-11-09 drought the only thing that saved the CDN was the ordinary hourly schedule happening to land after credits returned.

---

## CLASS Z-7 — Output loss: the run happened, the evidence didn't survive

**Mechanism:** work completes but its *record* is destroyed by the delivery channel: interrupted exec sessions, pipes, or the worker's death (Z-4).

**Incidents:**
- 2026-11-10 ~15:25 EST: a delta_sync exec returned `interrupted_without_durable_result` but the script (PID 43308) kept running to completion (`AGENTS.md`).
- 2026-11-11 ~11:05 EST: delta_sync piped through `tail` lost **all** stdout when the runtime restart killed the pipe; the script finished fine but the SYNC count line was unrecoverable from durable state (`AGENTS.md`).
- 2026-11-17 evening: mv-encode-size-watch (20:09 EST) and mv-cannon-firing-nag (20:10 EST) runs ended interrupted with their checks undone; the parent ran the cheap checks directly to close the gap.

**Mitigation today:** run delta_sync un-piped or tee'd to `hidden_files/cdn_sync_run_<ts>.log`; nag checks are cheap/read-only so a parent can re-run them by hand.

**Worked?** Partially — the tee rule exists for CDN; the general pattern (any tool whose only output channel is the exec session) remains exposed.

**Gap:** `interrupted_without_durable_result` runs leave **no durable trace of what was checked before the interruption**. For hourly nags the next scheduled run is an hour of blindness; nothing re-runs just the interrupted check. The mitigation is "the parent notices and does it manually" — which is to say, no mitigation.

---

## CLASS Z-8 — The 180-second exec ceiling

**Mechanism:** a foreground exec call is killed at the 180s tool timeout regardless of the work's state.

**Incidents:**
- 2026-11-12 ~12:45 EST: delta_sync "cannot survive a full big-backlog run in one exec: 180s tool timeout kills the foreground call, and the runtime reaper kills exec-backgrounded processes at ~10-20 min" — the run is killed *twice over* by two different mechanisms (`AGENTS.md`).

**Mitigation today:** long work goes to background exec + `process.poll`, or to transient systemd units for anything over ~10 min.

**Worked?** Yes as a routing rule — but it routes directly into Z-1 (reaper) for the 3–20 min band, which is why the systemd-unit recipe became the real answer.

**Gap:** the 3–20 minute band has no safe *simple* home: foreground dies at 180s, background dies at ~10–20 min, systemd-run works but is a heavy, hand-built invocation (unit naming, env file, log redirect) that each new job author must rediscover from AGENTS.md.

---

## CLASS Z-9 — Double-execution: the zombie's mirror image (work runs twice)

**Mechanism:** a false-dead diagnosis or a failed lock causes the same work to run concurrently twice — the recovery causes the damage.

**Incidents:**
- 2026-09-25 ~23:18Z: a watchdog run failed mid-execution *after* launching a supervisor; an unconditional relaunch created a duplicate supervisor pair that nick-fought the originals (`AGENTS.md`). Same class: 2026-09-25 ~20:37Z pgrep false-negative → second supervisor+bot launched.
- 2026-10-23 ~05:08 EDT: Threads poster lanes A and B double-posted B-1293 — an approval stall held lane A ~11 min into lane B's window; both read the ledger before either's row landed (`AGENTS.md`). Fixed with an atomic `mkdir` claim-file guard, verified with parallel pickers.
- **2026-11-17: the lock failed again** — Threads lanes A+B posted MV-17 within one second of each other despite the shared lock (one copy later user-deleted; the surviving copy is live). No fix has been applied; the suspected causes are a stale-lock takeover or a lane running an old body.
- 2026-11-10 ~15:25 EST: a duplicate delta_sync (re-run after an interrupted exec, original still alive) destroyed the live run's snapshot worktree mid-leg; the live run then read an empty status, pushed nothing, yet the watermark advanced — 30 tracked MV-12 text files missed the mirror for a run (`AGENTS.md`).
- 2026-11-13 ~15:56 EST: two overlapping MV-17 assembly passes raced on `work/joined.mp4`; the first master probed 94.667s/2272f against a 162.816s track (`AGENTS.md`). Fixed by rule (one assembly pass owns joined.mp4) baked into MV-18+ briefs.

**Mitigation today:** per-case — atomic mkdir claims (Threads, 2026-10-23), gate-every-relaunch-on-pre-check (Freeq), ps-before-rerun (CDN), one-owner rule (assembly). The revive detectors' "never revive while a run is queued/running" checks.

**Worked?** Every fix worked for its original case. The class recurs anyway, because each new concurrency surface invents its own lock (or none).

**Gap:** the 2026-11-17 MV-17 double-post is an **open, unfixed defect** in a lock that was already "fixed" once. There is no network-wide single-writer primitive — claim files, locks, and ownership rules are per-job folklore. And the revive detectors themselves are double-execution risks: their pre-checks run inside exec shells that can be PID-namespace-blind (Z-10), so "no live coordinator" can be a false reading at the exact moment it matters most.

---

## CLASS Z-10 — Lying instruments: false-alive and false-dead signals

**Mechanism:** the health signals themselves lie, in both directions. Detectors built on them inherit the lie.

**False-alive incidents:**
- 2026-11-13 ~10:15 EST (MV-15 S05): a runaway ffmpeg (unbounded `-loop 1` input) wrote a 363 MB moov-less file for ~80 min while **every freshness-based nag read its growing mtime as "assembly MOVING"** — mtime freshness proves writing, not progress (`AGENTS.md`).
- 2026-10-02 ~12:00Z: ghost-bled `366` convinced the Freeq bot it was online in a channel it was never in — a fake-online state its reconnect loop could never self-heal; only the NAMES probe (an *external* check) proved it (`AGENTS.md`).
- 2026-09-25 ~19:37Z: supervisor PID alive, bot dead, supervisor wedged — no restart after 60s despite the alive loop; "a live supervise.sh PID is not proof of a restarting loop" (`AGENTS.md`).
- 2026-11-12 ~02:07 EST: sprint `.beat` timestamps run ~12 min *ahead* of the container clock — staleness math on the line timestamp would delay a stale alert by the skew (`AGENTS.md`).

**False-dead incidents:**
- 2026-09-26 ~10:15Z: exec shells can run in a **restricted PID namespace** — `ps` showed 9 processes, pgrep found nothing, while status.txt was 21s fresh and proto.log showed live traffic (`AGENTS.md`). A relaunch on that reading risks Z-9 duplicates.
- 2026-10-15 ~18:29 EDT: the TikTok kickstand nag's `browser.list_tasks` came back empty from a different root session; the nag concluded "session dead" and spawned a replacement window **every minute** — three orphans in ~6 min (`AGENTS.md`).
- 2026-10-01 ~17:13Z and 2026-10-08 ~12:51Z: watchdog restart misfires — healthy bridges restarted on stale status.txt readings, each restart *creating* the ghost-session outage it was trying to fix (`AGENTS.md`).
- 2026-10-16 ~12:03 EDT: heartbeat check greped `^S>` against bracketed-timestamp log lines and matched nothing — would have false-reported a dead bridge (`AGENTS.md`).

**Mitigation today:** hard-won per-signal rules — full-tree mtime scans instead of surface whitelists (2026-11-10 volley-watch trap), judge `.beat` staleness on file mtime not line timestamps, NAMES probe as the only proof of channel membership, grep proto.log for S> traffic before any bridge restart, encode-size watch as a second signal beside freshness.

**Worked?** Each rule works. Collectively they mean every detector's signal stack is a pile of exceptions that a new job body must be taught from scratch.

**Gap:** there is still **no progress signal that distinguishes "writing" from "progressing"** for the general case. The encode-size watch catches the specific >250 MB shape; a runaway that writes slowly, or a wedged process that touches a heartbeat file without advancing work, still reads as alive to every freshness check in the ladder. Conversely, PID-based liveness from inside exec remains unreliable by construction (namespace blindness) — the detectors know this and corroborate with disk, but the corroboration is per-body folklore, not a shared probe.

---

## CLASS Z-11 — systemd is not a guarantee either

**Mechanism:** the layer everything was migrated *to* has its own silent failure modes.

**Incidents:**
- 2026-10-19 ~03:34Z: the Freeq bot died on a ConnectionError and the service sat `inactive (dead)` with **NRestarts=0** — `Restart=always` never fired (`AGENTS.md`).
- 2026-10-08/09: enabled unit skipped auto-start at boot, repeatedly (Z-2).
- 2026-10-22: unit file itself deleted by a mid-boot `/etc` reset (Z-2).

**Mitigation today:** the 5m watchdog treats "inactive, whatever the reason" as a start command; install.sh is re-run every recovery so a missing unit is recreated.

**Worked?** Yes — the watchdog bounds every systemd-layer failure to ~5 min for the bridge.

**Gap:** the bridge is the *only* service with this treatment. The stills-upload unit (Z-13) and CDN transient units have no equivalent watchdog checking "unit exists, unit active, unit progressing" — a dead transient unit is discovered by a human noticing the watermark/chunk count, hours later.

---

## CLASS Z-12 — The detectors' own state corrupts

**Mechanism:** the ladder's memory lives in load-bearing JSON files (dedupe files, revive state, registries) that are written by many hands under interruption — exactly the conditions that corrupt files.

**Incidents:**
- 2026-11-12 ~05:19 EST: a muse.edit left a trailing comma in `heartbeat_whitelist.json`; the file became unparseable and **every JSON consumer (revive detector, heartbeat watch) would fail on it** until the heartbeat watch caught it one run later (`AGENTS.md`).
- 2026-11-13 ~06:30 EST: a `json.dump` that errored mid-write (circular reference) **truncated the report-alerts dedupe file** at the failure point; salvaged by hand (179 keys recovered) (`AGENTS.md`).
- 2026-11-11 ~22:20 EST: compacting the dedupe by dropping CONSUMED keys nearly broke report-watch dedupe — the consumed keys *are* the dedupe (`AGENTS.md`).
- 2026-11-17 16:40 EST: `mv_kickstand_ladder_alerts.json` measured at **7,961,197 bytes / 6,591 keys** — the ladder's shared dedupe file grows without bound (`~/memory/2026-11-17.md`, meta-nag entry).

**Mitigation today:** the standing JSON rule — write to temp, json.load-verify, atomic rename; header assertions for registry scripts (2026-10-19 off-by-one lesson, `AGENTS.md`); parse-verify after every edit.

**Worked?** The rule works when followed; both 2026-11-12/13 incidents predate or bypassed it. The meta-nag's second check (dedupe hygiene: valid JSON, no split keys) watches this class for exactly one file.

**Gap:** compliance is voluntary per writer. Nothing enforces the atomic-write rule, and the 8 MB ladder dedupe file is a standing invitation to a slow or partial read/write failure. The detectors' state has no backup/versioning beyond git commits that may or may not include hidden_files.

---

## CLASS Z-13 — Slow starvation: alive, running, and never finishing

**Mechanism:** a job is technically alive and even working, but its throughput is so far below its backlog that it never completes. No death signal fires because nothing died.

**Incidents:**
- Stills CDN archive: 59,892 stills in 62 chunks; **13/62 chunks done at ~23:22 EST 2026-11-16 and no newer chunk count observed since** — the upload unit's progress is checked only "when convenient" by the parent (`~/memory/2026-11-16.md`; todo state 2026-11-17).
- CDN media backlog: watermark stuck at 2026-11-17T00:22:21Z (~26h stale by 2026-11-17 evening) with 6,381 media files queued and a 5,838-entry failed list; the HF leg cycles through transport failures and, on 2026-11-17 ~16:05 EST, the cycle's **first genuine HF 429s** — the pipe is open but rate-limited against the backlog's size (`~/memory/2026-11-17.md`).
- The 2026-10-22 CDN outage: watermark frozen ~3 days (Oct 19 23:07) across hourly runs before a run's failure signature was read closely (`AGENTS.md`, 2026-10-22 ~11:16 EDT).

**Mitigation today:** watermark-staleness is the revive detector's CDN trigger (>2h stale + files newer → revive); failed files persist on a retry list and uploads are idempotent.

**Worked?** Detection of *total* stalls works. Detection of *inadequate progress* does not exist: the watermark rule fires on a binary stale/fresh reading, and a run that advances nothing but keeps "trying" looks identical to one making slow real progress.

**Gap:** **no detector measures rate-of-progress against backlog size.** The stills archive has no progress nag at all — its stall was noticed by the parent keeping a todo, not by any job. This is the class most likely to be silently losing the most work right now, precisely because nothing in it ever "fails."

---

## CLASS Z-14 — Stale-law zombies: jobs executing yesterday's orders

**Mechanism:** a job body, refusal, or scope list outlives the decision that superseded it; the worker faithfully executes stale law.

**Incidents:**
- 2026-10-15 ~19:52 EDT: the heartbeat's "re-enable if disabled" check **resurrected the retired tiktok-upload-loop**, which would have created a second uploader double-posting against the kickstand nag (`AGENTS.md`). Fixed by naming disabled-by-design jobs in the check.
- 2026-10-20 ~22:25 EDT: a commercial-factory run sat out citing a 14:52 budget refusal after the budget had reopened at 22:08 — "workers treat a stale refusal as standing law" (`AGENTS.md`).
- 2026-10-17 ~18:16 EDT: the TikTok nag body still called the retired `browser.steer_task` after a tooling migration (`AGENTS.md`).
- Standing: kickstand/cron-body CURRENT PROJECTS lists stop at MV-10 while the catalogue runs to MV-21 — detectors patrolling with an outdated map (noted repeatedly in November runs; fix proposed to the user, awaiting approval).

**Mitigation today:** per-incident body edits (BUDGET STATUS lines, disabled-by-design lists, tooling-migration sweeps).

**Worked?** Each fix holds for its job. There is no mechanism that sweeps *all* bodies when a decision changes.

**Gap:** no registry of "decisions that live in job bodies," so a superseded order persists wherever it was copied. The stale CURRENT PROJECTS lists are the live example: known, documented, and still unfixed because body edits need approval.

---

## CLASS Z-15 — Who watches the watchers (the meta-layer assessment)

**What exists:** mv-meta-nag (hourly) checks all 19 MV nags for a fresh per-run trace line in the daily log, with per-cadence thresholds (1m jobs 30m … hourly jobs 3h), plus dedupe-hygiene checks on the ladder file. It was expanded 2026-11-09 to include both revive detectors and the report-watch. It demonstrably works: on 2026-11-17 it caught the mv-kickstand-1m stuck-run incident (Z-2) at 46 minutes and tracked it correctly for hours (`~/memory/2026-11-17.md`).

**Its structural weaknesses:**

1. **The meta-nag itself is watched by nothing.** It is a cron worker subject to Z-2/Z-4 like every other; if a meta-nag run dies silently, the absence of its alert is indistinguishable from "all nags healthy." The ladder's top rung has no rung above it except the parent happening to notice.
2. **Its liveness signal is self-reported.** A nag proves life by appending a line to the daily log — the same file whose absence-of-line is the alarm. The 2026-11-09 TRACE RULE had to be invented because mv-kickstand-watch ran fine but left no trace (false silence). The inverse — a nag writing its line and then dying mid-check — is undetectable by construction.
3. **A standing, accepted blind spot:** mv-coordinator-revive-detector logs only on action, so it has had "no per-run trace in 24h" *continuously*; the meta-nag flags it, and the flag is permanently deduped as "superseded" by a 2026-11-09 parent ruling accepting state-file mtime as its liveness signal. That acceptance is reasonable — and it means the single most powerful job in the ladder (the one that *spawns coordinators*) is the one whose death would be hardest to distinguish from health. Its 2026-11-17 14:54-scheduled run was itself stuck in the reboot cluster; the meta-nag noted it and, per the dedupe, did not re-alert.
4. **Threshold looseness compounds:** an hourly nag gets 3h of silence before the meta-nag speaks, and the meta-nag itself runs hourly — worst case ~4h between a bottom-rung death and anyone knowing, for the hourly tier.
5. **The meta-nag reports; it cannot repair.** Every layer of the ladder except the two revive detectors and the bridge watchdogs is alert-only, and every alert terminates at the parent. The parent is the single point of failure the whole ladder routes around *to*.

---

## GAP LIST — ranked by work-lost-per-incident

Ranking weighs: work destroyed or stranded per occurrence × frequency in the record × whether recovery is automatic or waits on a parent.

1. **Z-3 + Z-2 — Coordinator death by daemon restart / VM reboot (no checkpoint = total step loss).** Highest per-incident loss: a full volley or assembly step (a4967f48: zero footprint; MV-3 volley 7: all bookkeeping). Recurs multiple times per week; two daemon restarts in one day observed (2026-11-10). Revive detector caps at 3/episode and can only resume what was checkpointed.
2. **Z-13 — Slow starvation with no progress-rate detector.** Largest *standing* loss: 6,381-file CDN media backlog behind a ~26h-stale watermark; stills archive stalled at 13/62 chunks with no nag watching chunk progress at all. Nothing "fails," so nothing alerts.
3. **Z-6 — out_of_credits makes the revive mechanism itself inert.** Seven consecutive phantom revives (2026-11-09) and a full repeat chain (2026-11-16/17); the accounting rule protects the cap but there is no escalation when revives are futile for hours — recovery waited on the ordinary schedule and luck.
4. **Z-9 — Double-execution from failed locks / false-dead revives.** The only class that *creates* damage instead of losing work: user-visible double-posts (B-1293 2026-10-23; **MV-17 2026-11-17 — defect still unfixed**), a watermark advanced over an unpushed sync (2026-11-10), a raced master (MV-17, 2026-11-13). No shared single-writer primitive exists.
5. **Z-5 — COMPLETED-UNSEEN recovery is manual.** Detection is solved; recovery is not. 15+ parent-hand recoveries on 2026-11-17 alone. Finished work waits whenever the parent is asleep, compacted, or busy — the alert terminates at a human-attention bottleneck.
6. **Z-15 — The meta-layer's blind spots.** Nobody watches the meta-nag; the coordinator revive detector (the ladder's most powerful job) sits in a permanently-deduped "no trace" state where death and health look alike; liveness is self-reported log lines throughout.
7. **Z-4 + Z-7 — sqlx worker deaths destroy run reports even when work survives.** Most frequent killer in November (73 mentions on 2026-11-16); counts/results unrecoverable, interrupted nag checks stay undone until the parent re-runs them by hand. No worker-level retry exists.
8. **Z-10 — Freshness signals can't tell writing from progressing.** The MV-15 runaway encode burned ~80 min read as "MOVING" by every nag; the encode-size watch covers one shape of it. PID-namespace blindness makes process-based checks unreliable in the other direction.
9. **Z-2 (residue) — Stuck "executing" run records have no reaper.** a0f546d5 sat in-flight 106+ min on 2026-11-17, blocking its own queue slot, noticed only indirectly by the meta-nag's trace heuristic.
10. **Z-12 — Detector state files corrupt under the conditions they're needed most.** Truncated dedupe (2026-11-13), unparseable whitelist (2026-11-12), an 8 MB / 6,591-key ladder dedupe still growing. The atomic-write rule is voluntary; nothing enforces or audits it beyond one file's hygiene check.
11. **Z-14 — Stale-law job bodies.** A retired uploader was resurrected by a repair check (2026-10-15); detector scope lists still end at MV-10. Low frequency, but each occurrence executes wrong orders faithfully and invisibly.
12. **Z-1/Z-8/Z-11 — The solved-but-conventional layer.** Reaper, 180s ceiling, and systemd non-guarantees are all handled — by recipes in AGENTS.md that each new job/service must be hand-taught. Any new long-running work started naively re-enters all three classes at once; only the Freeq bridge has a watchdog that treats its service this way.
