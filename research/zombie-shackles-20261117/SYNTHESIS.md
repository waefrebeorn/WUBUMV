# ZOMBIE SHACKLES — Synthesis and Fix List

**Order:** user, Telegram msg 597, 2026-11-17 ~21:40 EST — "study how to solve your zombie shackles."
**Waves:** INTERNAL_TAXONOMY.md (15 classes Z-1..Z-15 from our own record) + EXTERNAL_PATTERNS.md (durable-execution literature, 12-item ranked adoption list). This file is the parent's aggregation: one merged picture, one fix queue.
**Proof of the disease, same evening:** both waves COMPLETED at 21:45–21:46 EST and both reports were lost in transit — a live Z-5 (COMPLETED-UNSEEN). The report-watch caught them at 22:09 EST and the parent recovered the work from disk. The study of the zombie virus was itself zombied and revived by the existing ladder, end to end, in under 30 minutes.

## The merged picture

The internal record and the external literature agree on the diagnosis: **nothing on this box is allowed to finish in one piece, so the only work that survives is work that writes its own state to disk as it goes.** Every durable-execution system (Temporal, DBOS, Restate) reduces to the same four rules, and every one of our 15 zombie classes is a place where we break one of them:

1. **Journal before progress** — a step's completion is recorded durably before dependent work begins. (Broken in: Z-3 coordinator deaths with no checkpoint, Z-5 lost reports, Z-7 lost run output.)
2. **Resume = re-run and skip** — recovery re-enters the same path; finished steps short-circuit from the journal. (Broken in: Z-2 reboot losses, Z-8's 3–20 min no-safe-home band.)
3. **Effects happen once, by key** — at-least-once attempts + idempotency keys = effectively-once. (Broken in: Z-9 double-execution, incl. the still-unfixed Threads lane lock that double-posted MV-17 on 2026-11-17.)
4. **Heartbeats carry progress, not liveness** — a counter that must increase, not a file that must be touched. (Broken in: Z-10 freshness lies — the MV-15 runaway encode read as "MOVING" for ~80 min — and Z-13 slow starvation, where nothing ever fails so nothing ever alerts.)

Plus the meta-lesson from the supervision literature (OTP, s6): **the watcher should be dumber than the watched.** Our watchers are LLM cron workers — the most fragile processes in the system — and they watch each other in a ladder whose top rung (the meta-nag) is watched by nothing (Z-15). Every check that can be a dumb mechanical test belongs in systemd timers and small scripts; agent attention is for the residue that needs judgement.

And the honest verdict on engines: **do not adopt a durable-execution server.** Temporal/Restate/DBOS-server would add a daemon to babysit on a VM whose core problem is daemons dying, and LLM-driven decisions can't be replayed anyway. Their transferable content is rules 1–4 above, all implementable in files. (SQLite in the DBOS shape is the one optional later step, per job family, if file-juggling becomes the bottleneck.)

## Live catches made by this study (already acted on)

- **Stills archive was dead, not slow.** The taxonomy flagged Z-13 (13/62 chunks, no count since 2026-11-16 ~23:22 EST). Parent check on 2026-11-17 ~22:15 EST found the `wubu-stills-upload` unit inactive/dead; the log's last write was 2026-11-17T03:25:26Z, mid-chunk on MV-7 (3,052 files), ending in an HF LFS upload traceback. 13 chunks uploaded, 4 failed, ~24h of silent stall with no watchdog on the unit (Z-11). **CORRECTION (2026-11-17 ~22:20 EST): the parent's first restart attempt FAILED — the transient unit no longer existed ("Unit wubu-stills-upload.service not found"), and an unverified claim that it had restarted was briefly reported before the command's real result arrived. The upload was then relaunched as a fresh transient unit and verified the only way that counts: the log itself advancing (2026-11-18T03:17:07Z SKIP/START lines, chunks resuming from uploaded_chunks.txt).** The false claim is itself a Z-5/Z-10 specimen: a completion asserted without disk evidence. Rule reinforced: a restart is verified by the artifact (log lines, watermark), never by the command's dispatch.

## THE FIX QUEUE (implementation order)

Each item names the classes it kills and the concrete first step. Items F1–F5 are cheap and in the parent's own authority; F6+ touch job bodies/services and roll out one at a time.

- **F1 — Canonical atomic write, with fsync.** One helper (`~/workspace/tools/atomic_write.py`): temp in same dir → write → flush → fsync file → os.replace → fsync directory. Our temp+verify+rename rule was one step from correct; on a VM rebooting ~11×/day the missing fsyncs are the difference between torn state being impossible and merely rare. Kills Z-12/Z-9 (torn state). *Status: helper created with this synthesis; job bodies adopt it as they are touched.*
- **F2 — COMPLETION.json convention (the outbox pattern).** Every coordinator brief ends with: write `COMPLETION.json` (job id, deliverable paths + hashes, verdict summary) into the project dir via F1 *before* reporting. The report-watch gains a disk scan: completion records vs consumed IDs; anything unconsumed is re-surfaced. A lost report becomes self-healing instead of parent-rescued. Kills Z-5's manual-recovery gap (15+ hand recoveries on 2026-11-17 alone).
- **F3 — Run start-records + the phantom-dispatch rule.** Every cron run writes its own start record (run id, heartbeat) as its first action. A revive counts as executed only when the revived run's start record appears; until then it does not consume the revive cap. Generalizes the out_of_credits decrement rule to *any* silent non-execution. Kills Z-6, sharpens Z-4/Z-2 (a start-record stuck in "running" past its deadline with a stale heartbeat is a detected zombie by definition — including stuck "executing" records like a0f546d5, which sat 106+ min on 2026-11-17 with no reaper).
- **F4 — Progress counters + a progress-rate nag.** Producers append heartbeat lines `{done: k, total: n, current_unit}` (stills: chunks; CDN: files; encodes: frames). A new dumb check compares rate vs backlog and alerts on *inadequate progress*, not just death. Kills Z-13 (the largest standing loss: the 6,381-file CDN media backlog and the stills stall both lived here) and Z-10's false-alive reads.
- **F5 — Fix the Threads lane lock, then fence it.** The 2026-11-17 MV-17 double-post is an open defect in a lock "fixed" once (2026-10-23). Investigate stale-lock takeover vs old-body lane; then add fencing: each lane claim takes a monotonically increasing epoch, and the post step verifies its epoch is still current before publishing. Kills Z-9's live instance; the epoch pattern generalizes to every revive (a superseded run's late writes get rejected at the stage gate).
- **F6 — systemd WatchdogSec on daemons + long units, with OnFailure escalation.** Bridge, stills upload, and transient CDN units get Type=notify/WatchdogSec (or the progress-gated wrapper where sd_notify isn't available) so the supervisor itself kills hung-but-alive processes within one interval, and exhausted units trigger an escalation unit that writes a marker file where nags will find it. Kills Z-11, daemon-class Z-7 (hung-but-alive), and gives Z-15's ladder a floor that isn't an LLM.
- **F7 — Restart classes + cap-with-escalation.** Each job declares permanent / transient / temporary (OTP child-spec taxonomy) in its state record; revive detectors read the declaration instead of re-deriving it. Cap-trip writes one ESCALATED marker and goes silent on that job — one loud failure at the parent's level instead of quiet futile retries. Kills Z-6's missing escalation path and revive-loop meta-zombies.
- **F8 — Dedupe/state hygiene.** Rotate the ladder alerts file (7,961,197 B / 6,591 keys at last measure): archive keys older than 30 days to a dated sidecar, keep the live file small. All state writers move to F1's helper as touched. Kills Z-12's slow-motion corruption risk.
- **F9 — Demote one mechanical nag to a systemd timer + script (proof of pattern).** Pick the most mechanical check (encode-size watch or IG rate guard), re-implement as timer + oneshot script + marker file; the agent layer only reads markers. If it survives a week of reboots without a missed check, demote the next one. Attacks Z-15 structurally: fewer LLM watchers, fewer watcher zombies.
- **F10 — Decisions registry for job bodies.** One index file listing every standing decision that lives copied inside job bodies (scope lists, disabled-by-design jobs, budget rules), so a superseded order has a checklist to sweep. The stale CURRENT PROJECTS lists (stop at MV-10, catalogue runs to MV-21) are the live Z-14 example; fixing those specific lists still needs the user's approval on body edits — the registry makes the next sweep mechanical.

## What does NOT change

- Disk-is-truth stays the doctrine — this study formalizes it, it doesn't replace it.
- The ladder stays. F9 demotes mechanical rungs gradually; nothing is torn out that currently catches real deaths (the ladder caught this study's own lost reports tonight).
- No new servers, no paid infra, no engine adoption (External §6 item 12).

## Sources

- INTERNAL_TAXONOMY.md (this folder) — classes Z-1..Z-15, dated incidents, gap ranking.
- EXTERNAL_PATTERNS.md (this folder) — pattern catalogue, pattern×zombie matrix, ranked adoption list, full source list (Temporal/DBOS/Restate docs, OTP supervision docs, systemd watchdog references, Kleppmann on fencing, WAL/fsync literature, transactional outbox).
