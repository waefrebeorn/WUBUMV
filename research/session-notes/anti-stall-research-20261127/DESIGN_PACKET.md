# DESIGN PACKET — Beating the Dead-Day Disease

**Anti-stall design wave, 2026-11-27.** Built from five research lanes
(A: external watchdogs · B: local self-healing · C: supervision theory ·
D: shackles & blade forensics · E: durable execution) plus the pre-wave
coverage audit. Written for the user as final reader; this is the document
the parent builds from.

**Vocabulary.** *The collar* = a token stop that freezes every agent
(LLM) job at once. *The blade* = the runtime's kill mechanisms. A
*kickstand* = anything that props a dead thing back up. *Gloss for the one
technical term that matters most:* **level-triggered** means the system
re-checks "what should exist vs what does exist" on every pass, instead of
relying on having noticed the moment something broke — a missed moment
heals itself on the next pass.

**Failure modes (the disease), as named across all lanes:**

| ID | Failure mode |
|---|---|
| F1 | Token stop collars ALL agent cron jobs at once, hours–days. |
| F2 | Runtime deployments wipe /etc mid-boot — systemd units vanish (shock timer wiped 3×). |
| F3 | Frequent VM reboots (~11 on 2026-11-24 alone). |
| F4 | Actuation collar — the token-free detector can DETECT stalls, but most rescues still need an agent. |
| F5 | Weekly/long-interval jobs silently eaten by a long collar — no catch-up, and the skip is recorded as "succeeded." |
| F6 | Whole-VM death — nothing on the box can notice or report it. |

**Already built today (not re-proposed below):** the Telegram code-shock in
`check_beats.py` (polling stale >15 min → the detector runs one poll cycle
itself, no tokens); a generation-probe alert-only entry in the same
detector; a per-run trace for mv-coordinator-revive-detector.
**In flight in parallel (parent):** a converger step in `check_beats.py`
(diff installed systemd units vs the canonical copies in /home, reinstall
on drift) and wipe-scope canary files (test files planted in /etc,
/usr/local, /var, /run and /home to learn exactly how far a wipe reaches).

---

## 1. THE DESIGN — the target architecture

Lane C's verdict on the current fleet, verbatim: **"The supervision tree
has no root outside itself."** Every watcher we own lives inside the
system it watches, so the worst failures are not just unfixed but
*unwitnessed* — a lost day presents as a quiet day. **The root fix is to
plant the root of the tree outside the tree**: one dumb observer, on
infrastructure we don't run, whose only job is to notice silence and say
so through a channel this VM doesn't control. Everything else in this
design hangs off that sentence.

### The five layers

**Layer 0 — OUTSIDE the box: the dead man's switch.**
An external expectation service holds a list of "things that must check
in, and by when" — the detector every few minutes, and every load-bearing
job (weeklies first) on its own schedule. Our side only ever reaches
*out* (a small HTTPS ping at the end of a successful run); nothing
connects in, which fits the standing topology rule. If a check-in stops,
the *external* service pages the user. This is the only layer that can
see F6, and it time-bounds F1: a collar longer than the threshold becomes
a user-visible event with a timestamp instead of a silent day.

**Layer 1 — PID 1 (systemd): the anchor that needs no permission.**
A tiny *generator* (a program systemd itself runs at every boot and
reload, from a directory outside /etc) emits one bootstrap service; the
bootstrap runs the /home converger once the filesystems are up. Add
catch-up calendar timers (`Persistent=true`: a timer that missed its slot
while the box was down fires once when the box returns) for must-not-miss
code jobs, and restart policies whose limits always name who gets told
when the limit trips. PID 1 is the one supervisor a deployment cannot
uninstall without killing the platform itself — the recursion "who
reinstalls the reinstaller" bottoms out here.

**Layer 2 — the code reconciler (token-free, in /home).**
`check_beats.py` grows from a shock-firer into a *reconciler*: a
desired-state manifest lives in /home (the only proven-durable storage —
everything else sits on one resettable overlay) declaring every unit that
must exist, every rescue that must be armed, and every output that is
owed, with its deadline. Every 2 minutes the reconciler diffs manifest
vs reality and closes gaps itself: reinstall a wiped unit, re-run an owed
poll cycle, record an owed weekly as debt (see §3), restart a
burst-tripped unit. It splits every heartbeat into **liveness** (is the
process cycling?) and **readiness** (can it actually work — e.g. are
tokens flowing?), restarts only on liveness failure, and gives every
source a startup grace window after a boot so reboots stop producing
false death verdicts.

**Layer 3 — supervised daemons, rooted in /home (phase 2).**
One systemd service runs a small supervision program (the Erlang shape:
a supervisor that only starts/monitors/restarts, holds no business
logic) over service definitions stored in /home. Daemons like the Freeq
bridge live under it. Three layers then watch three different failure
modes — systemd watches the supervisor, the supervisor watches the
daemons, the reconciler watches systemd's own units — and no layer
watches itself.

**Layer 4 — agent crons: demoted to reporters.**
The agent layer keeps what only it can do — explain, summarise, repair
the weird stuff, escalate to the user — but it stops being a load-bearing
restart path. Its one hard rule under this design: **on any wake, drain
the owed-work markers first** (§3). The heartbeat-shock-watch cron stops
firing shocks and becomes a reporter of what the code layer already did.

### What lives where

| Thing | Home | Why |
|---|---|---|
| Canonical units, converger, desired-state manifest | /home (`~/workspace/…`) | Only proven-durable volume; /etc is treated as a *cache* of this |
| Stamps, owed markers, epochs, ledgers | /home | A wipe must never erase the memory of what's owed |
| Installed units | /etc (+ /usr/local shadow copies) | Rebuilt from canonical on any drift |
| Expectations + last-seen times | The external service (Layer 0) | Must survive the whole VM |
| Finished work / miss ledger | GitHub (existing house pattern) | Off-box, durable, already our habit |

### What answers each failure mode

| Mode | Answer in this design |
|---|---|
| F1 collar | Code layers (1–3) never touch tokens; owed work is *recorded* token-free and drained first on wake; Layer 0 pages the user if the collar outlasts the threshold |
| F2 /etc wipe | Desired state lives in /home; generator + converger rebuild /etc automatically; a wipe becomes a non-event, not an incident |
| F3 reboots | Catch-up timers + durable stamps; startup grace kills false-death verdicts; bootstrap re-converges at every boot |
| F4 actuation collar | All actuation that is a pure command moves into the code layer (the Telegram shock is the template); agents report, code acts |
| F5 eaten weeklies | Absence contracts + due-table (§3): a missed job becomes standing, visible debt — never a silent skip |
| F6 VM death | Layer 0: silence itself is the alarm, delivered from outside |


---

## 2. BUILD ORDER — ranked by (damage killed) ÷ (effort)

### (a) Buildable now — zero new accounts, zero new credentials

**A1. Extend the converger beyond its own units — Freeq next.**
The in-flight converger covers only the shock system's own two units.
Extend the desired-state set to the Freeq bridge unit, so a wipe that
kills the bridge's unit is repaired by the same 2-minute diff.
*Lanes: B §4.2, E transplant 4, C change 2.*
Touches: `~/workspace/heartbeat-shock/check_beats.py` (unit list +
per-system install scripts); canonical copies already in
`~/workspace/freeq/systemd/`.
Depends on: the in-flight converger landing.
Verify: delete the installed bridge unit copy → within one detector tick
a `CONVERGE` line lands in `shock.log` and the unit is back.

**A2. The weeklies due-table (anacron-pattern in code, stamps in /home).**
The full mechanism is specified in §3 — this is the build item that
executes it: a due-jobs table + stamp/artifact checks + owed markers in
the detector's existing 2-minute loop.
*Lanes: B §1.4 (primary), A §2/§5 (expectation-first, watermark rule),
C change 5 (absence contracts), E §4 (owed-work ledger).*
Touches: new `~/workspace/heartbeat-shock/due_jobs.json`;
`~/workspace/heartbeat-shock/stamps/` and `~/workspace/heartbeat-shock/owed/`;
a DUE_JOBS section in `check_beats.py`.
Depends on: nothing external. The agent-layer half (A3) completes it.
Verify: backdate one job's completion evidence → next tick writes an
owed marker naming the job and its first-overdue time.

**A3. The wake-drain rule (agent-layer half of the weeklies fix).**
Any agent session or heartbeat run that wakes first checks the owed
markers and fires the owed jobs before anything else; a marker clears
only when the detector sees the job's artifact actually appear — never
on the agent's say-so.
*Lanes: C change 5, B §1.4, E §4.*
Touches: heartbeat checklist (`~/HEARTBEAT.md`) + the heartbeat /
heartbeat-shock-watch cron bodies (cron-body edits are the parent's
call, flagged here as the dependency).
Depends on: A2.
Verify: with a marker planted, the next heartbeat run's first action is
the owed job, and the marker disappears only after its artifact lands.

**A4. Failed-unit escalation rule — every restart cap names its escalatee.**
Generous restart limits on wubu daemons, plus a detector rule: any
`wubu-*` unit in `failed` state gets `reset-failed` + `start`,
rate-limited and logged. Today a burst-tripped unit sits failed and
silent until a human notices — the exact silent-death shape this wave
exists to kill.
*Lanes: B §2.2, C §1 (OTP intensity + escalation), E §3.5.*
Touches: `check_beats.py` (new rule); canonical units in
`~/workspace/heartbeat-shock/systemd/` and `~/workspace/freeq/systemd/`
(restart tuning).
Depends on: A1 (so unit edits survive wipes via the converger).
Verify: force a wubu unit into `failed` → the detector's next ticks log
a recovery attempt and the unit leaves `failed`.

**A5. Generator-anchored bootstrap — PID 1 becomes the reinstaller.**
A small, fully self-contained generator program (it embeds one tiny
bootstrap unit's text; it never reads /home, which may not be mounted
when generators run) emits `wubu-bootstrap.service`; the bootstrap,
ordered after filesystems are up, runs the /home converger. This closes
the recursion hole: reinstalling no longer needs an awake agent.
*Lanes: B §3.3 + §4.2/§4.3.*
Touches: new generator in `/usr/local/lib/systemd/system-generators/`;
canonical bootstrap unit + generator source kept in
`~/workspace/heartbeat-shock/systemd/`.
Depends on: canary results (they say whether /usr/local survives a wipe;
if it doesn't, this item is depth, not guarantee — build it anyway, the
converger's other channels remain).
Verify: remove the shock timer unit, reload systemd → bootstrap
reinstalls it with no agent involved.

**A6. Startup grace + liveness/readiness split in the detector.**
No source is judged stale until boot-time + its startup window; agent
sources get a readiness flag (is the token channel flowing?) — during a
collar they are marked *not-ready* and their diffs are held quietly
instead of being shocked futilely every few minutes.
*Lanes: C §2 (probes + reconciliation).*
Touches: `check_beats.py` only.
Depends on: nothing.
Verify: a report generated just after a boot shows grace, not shocks; a
simulated collar shows `not_ready`, not a shock storm.

**A7. Watchdog heartbeat for the Freeq bridge (hang detection).**
`Restart=` only sees crashes; a wedged bridge looks "fine" forever — a
state we have actually observed (supervisor alive, bot gone). The bridge
already writes a 60-second heartbeat to status.txt; have it also send
systemd's watchdog ping from the same beat, with the unit set to kill
and restart it if pings stop.
*Lanes: B §2.1.*
Touches: `~/workspace/freeq/bot.py` (one notify call in the existing
heartbeat); `~/workspace/freeq/systemd/wubu-freeq-bridge.service`
(`Type=notify`, `WatchdogSec=60s`, `Restart=on-failure`).
Depends on: A1 (unit under converger coverage).
Verify: wedge drill — block the bridge's main loop → systemd restarts
it within ~a minute, logged.

**A8. Fencing epochs + fence-before-promote, in code.**
A monotonic epoch counter, owned by the reconciler in /home, increments
on every rescue grant; side-effecting rescues stamp their epoch where
the resource can see it (the bridge stamps it into status.txt; the CDN
sync refuses to advance its watermark for a below-epoch run). And the
manual relaunch ritual from our own lessons — positively kill the old
process set, verify the resource is free, only then start the
replacement — moves from agent memory into the watchdog code path, so
it runs while no agent is awake. This ends the duplicate-actor damage
class (two bots nick-fighting, clobbered status files) that our own
rescues have caused.
*Lanes: C §3, E §3.2.*
Touches: `check_beats.py` (epoch store); `~/workspace/freeq/bot.py`
(status stamp); the CDN sync's watermark step in
`~/workspace/cdn-staging/`; Freeq watchdog code path (reusing
`~/workspace/freeq/names_probe.py` for the verify step).
Depends on: A1.
Verify: replay a stale-epoch write against a protected resource → it is
refused and logged, not applied.

**A9. Failure epochs, inhibition, two-window escalation in alerting.**
Today dedupe is keyed on the source, forever — a stuck source exits the
news cycle ("still stale") and goes quiet while staying broken. Replace
with: an *epoch* opens when a gap opens and closes when it closes; all
notices dedupe within an epoch; a known root cause (token channel down)
inhibits its whole downstream family, so one collar produces one
message; staleness escalates by duration — 15 min: code acts silently;
still stale at 2 h: user hears once; at 12 h: again, louder; same source
stale in 3 separate epochs in 7 days: named in the daily report as a
design problem, not an incident.
*Lanes: C §5.*
Touches: `check_beats.py` (report schema); heartbeat-shock-watch cron
body (parent's call — dependency, as in A3).
Depends on: A6 helps (readiness feeds inhibition) but not required.
Verify: a planted long stale produces exactly the 2 h and 12 h notices,
once each, and nothing in between.

**A10. Demote heartbeat-shock-watch from actuator to reporter.**
Once code actuators cover the pure-command rescues (A1, A2, A4, A8), the
2-minute agent cron stops firing `cron.run` shocks — the architecture's
central wrongness per lane C (the supervisor was more fragile than its
children and shared their failure). It summarises and escalates only.
*Lanes: C §1 + change 3.*
Touches: heartbeat-shock-watch cron body (parent's call).
Depends on: A1, A4 landed and drill-verified.
Verify: during a planted stale, the rescue happens with the cron
disabled; the cron's report merely describes it afterwards.

**A11. Revive-intensity reshape: rate, park, escalate — not count-per-episode.**
Replace "3 revives per episode" (episodes are self-defined and can chain
forever — a restart loop with bookkeeping) with OTP's shape: 3 revives
per rolling hour per target; on breach the target is *parked* and the
escalation fires on a token-independent channel (Layer 0, once it
exists) — not to another agent, who may be in the same collar.
*Lanes: C §1, E §3.5.*
Touches: mv-coordinator-revive-detector + sprint revive state/bodies
(agent layer; parent's call on bodies).
Depends on: (b) for the external escalation leg; the rate+park half is
buildable now.
Verify: a target that dies 4 times in an hour is parked, with one
escalation record — not a 4th revive.

**A12. Step-ledgers + progress-bearing heartbeats for long jobs.**
Two cheap transplants from durable-execution practice: (i) every long
job keeps an append-only step ledger (`step → input hash, result,
time`, written *before* advancing) so a resume skips finished work
mechanically — our video take ledgers already prove the shape; (ii)
heartbeats carry progress (done/total), so the detector can flag
*alive but not progressing* — the one failure plain file-freshness
cannot see (a growing file once proved "writing" for 80 minutes on a
clip that was going nowhere).
*Lanes: E transplants 1 + 5, B §2.1 (poor-man's watchdog note).*
Touches: per-job state files (CDN sync legs first:
`~/workspace/cdn-staging/`); a progress check in `check_beats.py`
(phase 2 of this item).
Depends on: nothing for the ledger half.
Verify: kill a sync leg mid-run → the resumed leg's first actions skip
every ledgered step.

**A13. Idempotency keys for outward actions.**
Every post/send gets a recorded operation key, written *before* firing
and checked on resume — the formal version of the ledger-first rule our
poster lanes already follow by hand, so a resumed run can never
double-fire an effect whose acknowledgement it lost.
*Lanes: E §3.3.*
Touches: release lane scripts under `~/workspace/wubutv-network/`.
Depends on: nothing.
Verify: simulate a crash between "post fired" and "result recorded" →
the resume checks the key and does not post again.

**A14. Catch-up calendar timers for must-not-miss code jobs.**
Where a must-not-miss job is pure code, give it a systemd
`OnCalendar` + `Persistent=true` timer as a second trigger beside the
due-table — two independent catch-up mechanisms for the price of one
unit file. (Its stamp file lives on the overlay, so it is the backup,
never the primary — the due-table's /home stamps are primary.)
*Lanes: B §1.1.*
Touches: new canonical `.timer`/`.service` pairs in
`~/workspace/heartbeat-shock/systemd/` (registered with the converger).
Depends on: A1.
Verify: let a slot pass with the timer stopped, start it → one
immediate catch-up run fires.

**A15. Cheap depth: /usr/local shadow copies + tmpfiles symlinks.**
install.sh also copies units to `/usr/local/lib/systemd/system` (one
extra copy step — if a wipe stops at /etc, systemd still sees the
units), and a tmpfiles rule re-creates the enablement symlinks at boot
through a genuinely different code path. Defence in depth, explicitly
not a guarantee until the canaries report.
*Lanes: B §3.2 + §3.4.*
Touches: `~/workspace/heartbeat-shock/systemd/install.sh`;
`/usr/local/lib/tmpfiles.d/` config (canonical copy in /home).
Depends on: canary results to know what it's worth.
Verify: after install, units exist in both trees; symlinks reappear
after a tmpfiles run.

**A16. (Phase 2, big) Supervision tree rooted in /home.**
One systemd unit running a supervision program over service definitions
in /home — supervisord installed into a /home prefix is the fast route;
a minimal in-house supervisor is the house-style (SLERM) route and more
work. This is Layer 3 of §1. Ranked last in (a) despite killing much of
F4 because A1–A8 already convert the rescues that have actually hurt us,
at a fraction of the effort.
*Lanes: B §3.6.*
Touches: new `wubu-supervisor.service` (canonical in /home); scandir at
`~/workspace/supervision/scandir`.
Depends on: A5 (bootstrap) ideally first.
Verify: kill a supervised daemon → the supervisor restarts it with no
systemd or agent involvement, logged.

### (b) Needs the user's decision — the external home for the dead man's switch

Layer 0 is the only layer that doesn't exist yet in any form, and
choosing its home means creating an account / placing trust outside —
that's the user's call, not the parent's. The four candidates, honestly:

| Option | What it gives | The catch |
|---|---|---|
| **healthchecks.io (hosted, free tier)** | The reference expectation engine: 20 checks free, per-job schedules with grace periods, "started / failed / succeeded" pings, alerts out via email/Telegram/webhook, an API. Zero build — an afternoon of adding one ping line per job | Alert-only: it cannot *act*, only witness and page. 20-check cap means choosing the load-bearing set. A third-party SaaS holds the expectations (its code is open-source and self-hostable later if that ever matters) |
| **Cloudflare Workers cron (free tier)** | The only free option that *acts* from outside: holds last-seen state, decides, and can send the page itself via the Telegram Bot API during a total collar | It's a build, not a signup — a Worker + state store to write and maintain. Acting via *our* bot means our bot token would live as a secret in a third place. And its actuation still can't reach *into* the VM (no inbound, by your rule) — it can only page and record, same ceiling as everything external |
| **GitHub Actions (existing public repo)** | A scheduled workflow that reads the down-list, pages, and *commits a permanent miss-ledger* — the commit doubles as repo activity, defusing GitHub's silent 60-day auto-disable of scheduled workflows | Measured best-effort: only ~64% of 15-minute slots actually ran in a published 7-day study, median ~7 min late. **Never the only leg** — it's the ledger-keeper, not the alarm clock. No new account needed (the WUBUMV repo already exists) |
| **Uptime Kuma on your own Hermes boxes** | The same ping-expectation model, self-hosted, no third-party SaaS at all | **Baggage, stated plainly:** Hermes gateway talk was shelved by your order on 2026-09-25 and the agreed topology is "WuBu reaches OUT to the fleet, never the reverse." Standing a WuBu service up on a fleet machine reopens that conversation. The fleet machines are laptops — an observer that sleeps when its lid closes is a part-time root for the tree. And the Kuma host itself then needs watching (the recursion returns, one level up) |

**Recommendation: healthchecks.io free tier as the home of the switch,
with the GitHub Actions miss-ledger as a free second leg.**
Why: the disease's worst property is *silence*, and this pair kills
silence fastest for zero build and zero money — expectation-first checks
for the weeklies (a check is created when the weekly is created, so a
weekly that never fires even once still goes Down on schedule), grace
windows so reboots don't cry wolf, transition-only alerts so one collar
produces one page. It asks for no credential of ours to live anywhere
new: our jobs only ever send an outbound ping to a per-check URL.
Cloudflare is the upgrade path if you later want the outside leg to do
more than page — decide that when the paging exists and proves itself.
Kuma-on-Hermes stays on the shelf with the rest of the Hermes topic
until you reopen it.
*Small optional add-on, same decision:* a public ntfy topic
(unguessable name) as a *second alert channel*, so a Telegram-side
outage can't swallow the one page that matters. Lane A §7. (A paid
anything is not on this table — see (c).)

### (c) Explicitly rejected — and why

| Option | Why rejected |
|---|---|
| Cronitor / Better Stack / UptimeRobot heartbeats / Dead Man's Snitch beyond their tiny free tiers | Useful tiers are paid → **NEVER PAYING** rules them out. Healthchecks' free tier is larger than all of them |
| Temporal / Restate / Inngest / DBOS as platforms | Fine systems, wrong weight: each adds an always-on service whose own survival depends on the same systemd layer we already run (and the hosted tiers are paid). We steal their *patterns* (step-ledgers, durable waiting, idempotency keys — A12/A13) instead |
| systemd user units + linger | Verified blocked on this VM: no user bus exists ("No medium found"), no non-root user, and the linger marker would live on the wiped overlay anyway |
| Hardware watchdog (`/dev/watchdog`) | Verified: no watchdog device exists on this VM. Nothing to build on |
| anacron / fcron as installed packages | Not installed; their config and stamp files would live on the wiped overlay; fcron's upstream is dormant. We reimplement anacron's *algorithm* in code with stamps in /home instead (A2) |
| System cron / at | Not installed; cron has no catch-up semantics regardless — it cannot answer F5 even if present |
| Vercel Cron (free tier) | Fires at most once a day, landing anywhere in the hour — useless as a watchdog clock |
| Self-hosted monitor (Kuma/ntfy) **on this VM** | Same failure domain as everything it would watch — worthless against F2/F3/F6 by construction |
| GitHub Actions as the *sole* external watchdog | ~64% slot reliability measured — a watchdog that sleeps through a third of its checks is a ledger, not an alarm (it's in (b) as exactly that) |


---

## 3. THE WEEKLIES FIX — the concrete mechanism

**The problem, precisely.** The agent scheduler has no catch-up: a run
skipped during a collar is recorded as `status: succeeded,
started_at: null` and is *never made up*. For a 1-minute poller that's
nothing. For a weekly it's the whole week's work, gone, with the history
books saying "succeeded." The November collar already demonstrated the
daily version: five daily jobs each lost 2–3 consecutive occurrences and
nothing anywhere flagged it.

**The mechanism (anacron's algorithm, reimplemented in code).** Anacron
is the old Unix tool built for machines that aren't always on: instead
of clock times it keeps, per job, a *period* and a *last-run stamp*;
whenever it wakes, any job whose period has elapsed since its stamp is
simply **due**, and runs. We copy that shape into the detector we
already have:

1. **A due-table in /home** — `~/workspace/heartbeat-shock/due_jobs.json`
   declares each must-not-miss job: its period (7 days, 1 day), its
   deadline/grace, and its **absence contract**: the concrete artifact
   whose existence proves the job ran (a dated report file, a reset
   state file — evidence on disk, not a scheduler's promise).
2. **Completion is inferred from the artifact, not trusted.** The
   detector (already running every 2 minutes, token-free) checks each
   contract: artifact present and fresher than the period → job is
   square. Absent or stale → the job is **owed**. (This is exactly how
   the November damage was proven after the fact — the Threads daily
   count file still dated 2026-11-24 *was* the evidence the reset job
   never ran. The fix is checking that evidence *during*, not after.)
3. **An owed job becomes a standing marker, not a missed event.**
   `~/workspace/heartbeat-shock/owed/<job>.owed` records when the debt
   opened. The marker is re-presented every detector tick until the
   artifact appears — level-triggered, so it cannot scroll past, be
   deduped away, or be eaten by a second failure. Debt age is part of
   the detector's report, and once Layer 0 exists, part of what the
   outside switch can see.

**What "migrate" honestly means for an LLM job.** All six jobs below
need tokens to do their work. The code layer *cannot run them* — and
this design does not pretend otherwise. Migration means the job's
**obligation** moves out of the scheduler's memory into the due-table,
in three parts:

- **Detect (code, token-free):** the absence contract is checked every
  2 minutes through any collar, wipe, or reboot. The debt is recorded
  and timestamped no matter what else is dead.
- **Pay (agent, first-on-wake):** the wake-drain rule (build item A3) —
  the first thing any waking agent layer does is fire every owed job,
  before new work. The marker clears only when the detector sees the
  artifact, so "I ran it" is verified, never asserted.
- **Page (external, if the debt ages):** if an owed marker outlives its
  grace (e.g. a weekly still unpaid a day after tokens return, or total
  silence), Layer 0 pages the user. A debt that nobody can currently
  pay is exactly the thing a human should hear about — once.
- **Catch up, don't skip:** when a migrated job finally runs after a
  miss, it works from its last *recorded success*, not from the current
  slot — the missed window is processed, not abandoned (the watermark
  rule; our CDN sync already lives by it).

**The jobs that migrate** (from lane D's census — there is exactly one
true weekly user job in the whole fleet):

| Job | Cadence | Its absence contract (evidence) | Catch-up behaviour |
|---|---|---|---|
| `tiktok-trend-research` | **weekly**, Mon 09:43 | The week's trend-research output exists | On payment, covers the missed week(s)' window, not just the current one |
| `instagram-pause-reset` | daily 00:05 | Pause-flag cleared + daily count reset for today's date | Idempotent hygiene — an immediate on-wake run fully pays the debt |
| `threads-pause-reset` | daily 00:05 | Threads daily-count file carries today's date (its 2026-11-24 date was the proof of the November miss) | Same — run on wake |
| `wubutv-recycle-sweep` | daily 04:00 | The sweep's run record for the day | Sweeps the full backlog since last success |
| `wubu-lilypad-rotation` | daily 09:43 | That day's creator study exists in the lilypad notes | The study queue is inherently a watermark — it studies the next queued creator, so a missed day delays, never skips |
| `mv-detection-finders-daily` | daily 08:43 | That day's finders run is banked | Runs the missed day's pass on wake |

Two honest footnotes. (i) `profile-image` is a *system* weekly (168h) —
we can watch its evidence but it isn't ours to migrate. (ii)
`wubutv-cdn-delta-sync` (daily 03:00) is **not** a collar victim — it has
been disabled since October and the hourly sync covers its lane; it
stays out of the due-table until someone deliberately revives it.

**What this buys, stated plainly:** after A2+A3, a collar can still
*delay* a weekly — nothing can mint tokens — but it can never again
*delete* one silently. The debt is on disk, in /home, timestamped,
re-presented every 2 minutes, first in line when anything wakes, and
paged to the user if it ages. The strike the user predicted — "it will
come back and strike for weeklies" — lands on a ledger, not on a void.

---

## 4. RESIDUAL RISKS — what still kills us after all of it

Stated plainly, no varnish:

1. **The triple coincidence.** A full overlay-scope wipe (not just /etc)
   *plus* a token collar *plus* the phase-2 supervisor being down still
   leaves recovery where it is today: the first awake agent runs
   install.sh by hand. The design raises the requirement from one
   failure to three simultaneous independent ones — it does not make
   local recovery unconditional. There is no fourth local anchor; lane B
   looked, and PID 1's built-in paths are the bottom.
2. **Whole-VM death is detected, not survived.** Even with Layer 0, a
   dead VM pages the user — then a human (or a fresh VM: clone the repos,
   run install.sh) does the rebuilding. *Live* run state (stamps,
   markers, in-flight ledgers) has no continuous off-box copy; finished
   work is pushed to GitHub/HF by house habit, live state is not.
3. **/home is one disk.** Everything canonical lives on a single btrfs
   device because it's the only durable volume we have. If it dies, the
   manifest, stamps and canonical units die with it — mitigated by the
   GitHub/HF push pattern for content, not eliminated for state.
4. **External legs die too.** Every outside service has its own silent
   failure (GitHub's 60-day auto-disable, a free tier changed or closed,
   a community scheduler that disables jobs after repeated failures).
   The triad (switch + ledger + local layers) means one dead leg is
   visible to the others — but "who watches the watcher" recurses one
   level up forever; we stop at a depth where a human is the root.
5. **Silence is ambiguous from outside.** A dead egress proxy and a dead
   VM look identical to Layer 0: no pings. Some pages will mean "the
   proxy is down," not "the house is on fire." That's the price of
   alerting on absence, and it's worth it — but expect it.
6. **The collar still stops the actual work.** This entire design bounds
   the *silence* and the *loss*. It does not create tokens, un-429 a
   provider, or make an LLM job run without an LLM. After a week-long
   collar, weeklies run a week late — recorded, queued, and first in
   line, but late.
7. **Human-gated steps stay human-gated.** Approval/policy gates
   (shackle 8) are barely touched by this design: an unanswered approval
   still strands a send, and there's still no way to distinguish
   "unanswered" from "channel dead" until someone looks. The
   durable-promise pattern (approval state on disk, resumable by any
   later session) reduces the blast radius; it doesn't remove the gate.
8. **Provider weather is not supervision's problem.** HF's 429s (CDN
   watermark frozen since 2026-11-17, ~80k files backlogged) and
   generation budget stops are supply failures. This design makes them
   *visible and queued*, never *supplied*.
9. **The detector is one small Python file — keep it that way.** Both
   code channels (systemd timer and agent-cron) run the same
   `check_beats.py`; a bug in it is a correlated failure of the whole
   code layer. Its stdlib-only, no-business-logic discipline is a
   safety property, and every build item above must defend it.
10. **Resources that can't check a token stay fenceable only by
    ritual.** Fencing epochs protect what can refuse a stale write
    (files, watermarks). An IRC nick can't — server-side ghosting after
    a kill remains weather we endure, bounded by the watchdog, not
    eliminated by design.

---

## 5. THE BLADE, SUMMARISED — the 12 shackles in two minutes

From lane D's forensics catalogue. "Countermeasure" = after this design
is built; "residual" = what remains true anyway.

| # | Shackle | What it does | Measured parameter | Countermeasure after this design | Residual |
|---|---|---|---|---|---|
| 1 | **The Collar** (token stop) | Freezes every agent job at once; skips recorded as "succeeded," `started_at: null` — the fleet's history lies green | ≥52.8 h (2026-11-25 00:05 → 11-27 04:52 EST); Telegram frozen ~50.7 h, 95 messages held | Token-free code layer detects + actuates pure-code rescues; due-table records all owed work; Layer 0 pages on long silence | LLM work still waits for tokens — loss and silence are bounded, the wait isn't |
| 2 | **The Reaper** | Kills exec-backgrounded processes; long foreground execs time out | Backgrounded dead in ~10–20 min; 180 s foreground timeout (~580 s SIGTERM observed) | Anything that must live runs under systemd; long syncs use transient systemd units; step-ledgers make a kill cheap | New long work still starts life as an exec process; the reaper window was never precisely bounded |
| 3 | **The /etc Wipe** | Deployment resets erase systemd units mid-boot, uptime unchanged | Shock timer killed ≥3× (2026-11-26, twice 2026-11-27) | Canonical units in /home + converger diff/repair every 2 min + generator bootstrap at boot | Full overlay-scope wipe + collar together still wait for an awake agent (canaries will settle the wipe's true scope) |
| 4 | **VM Reboots** | Kill everything un-checkpointed, including systemd transient units; "enabled" units sometimes don't auto-start | ~11 reboots on 2026-11-24; boot-skip twice in one day (Oct); `Restart=always` once sat `inactive`, NRestarts=0 | Catch-up timers + /home stamps + startup grace + converger restarts what's enabled-but-inactive | Reboot frequency is unbounded in the records; un-checkpointed in-flight work still dies |
| 5 | **The Zombie Virus** (daemon restarts) | Kills coordinators/subagents mid-flight; work not yet on disk dies with them | Worst observed 2 restarts/day (2026-11-10) | Revive detectors with rate-shaped intensity (3/hour → park + escalate); disk-first resume briefs; step-ledgers | Revive detectors are agent jobs — collared exactly when most needed; no code layer can revive an LLM coordinator |
| 6 | **Coalescing** | The scheduler discards occurrences under load, keeping only the newest | 13 of 25 (52%) of 1-minute occurrences cancelled in the measured 2026-11-27 window | The owed-work ledger becomes the truth; the schedule is demoted to a wake-up hint — missed means backlog, not loss | 1-minute jobs still effectively run ~every 2 minutes under load (harmless by design) |
| 7 | **Provider 429s** | HF throttles uploads; generation budget stops halt production; stale "it's closed" news outlives the reopening | 3,753× HF 429 in one recovery run; CDN watermark frozen since 2026-11-17, ~80,210 files backlogged; stills archive at 16/62 chunks | Hard-stop discipline + 30-min reopening probe + failed lists re-queue by mtime; probe freshness now alert-covered in the detector | No HF-429 probe equivalent exists; supply is the provider's, not ours to fix |
| 8 | **Approval & Policy Gates** | Sends/posts wait on a human who may be asleep; some stages deny external writes outright — even a recovery poll got 403 `policy_denied` | Two sitreps on 2026-11-27 never provably delivered; one 11-min stall (Oct) misaligned two lanes into a double-post | Preapproval where supported; durable-promise pattern — approval state lives on disk so any later session can resolve and continue; claim-file guards on lanes | A gated step still waits for the human; "unanswered" vs "dead channel" stays indistinguishable until someone looks |
| 9 | **Blindness Blades** | Restricted process namespaces and cross-session invisibility make healthy things look dead; acting on it spawns duplicates and ghost fights | One exec shell saw 9 processes while the bridge was live (Sep 2026); a blind nag once spawned a replacement window every minute | Corroborate with file/log evidence + NAMES probe before any relaunch; fence-before-promote moved from agent memory into code | Every future watchdog author must still follow the rule; how often the blind namespace occurs is unbounded in the records |
| 10 | **Context Compaction** | The agent's own memory is lossy-compressed at uncontrollable times; tool namespaces unload; summaries omit | This very session runs on ≥2 checkpoint generations; cron + todo namespaces had to be reloaded mid-work | Disk-first everything: checkpoints, COMPLETION.json, ledgers, memory files — "the disk is the backup truth" | Anything not written down before it lands is gone, permanently |
| 11 | **Bridge Blades** (silent deaths, nick ghosts, proxy weather) | The Freeq bot+supervisor vanished silently 6×; a killed session's ghost holds the nick (433) minutes; the egress proxy password rotates per exec call | 6 silent deaths, Sep 2026; ghost hold ~2–4 min; ~20 h bridge outage on 2026-11-25 while the watchdog was collared | systemd service + watchdog (bounded ~5 min), NAMES-verified relaunch, watchdog-hang detection (A7), unit-level code repair (A1/A4) | The full recovery ritual (proxy refresh + verify) is still agent-run — under a collar a bridge death can still outlast the code layer's unit-level repair |
| 12 | **Telegram Send Timeouts** | The user's live ticker channel times out on send; delivery is permanently ambiguous — no receipt exists | ~41 s read timeouts; sitreps lost/unconfirmed 2026-11-24 and twice 2026-11-27 | Main chat is the record of truth; never blind-retry an unconfirmed send; Layer 0 gives the *critical* page an independent outside channel | Routine sitreps can still vanish silently; ambiguity is inherent to the channel |

---

*End of packet. Build order §2(a) is executable now; §2(b) is one user
decision (the recommendation: healthchecks.io free tier + the GitHub
Actions miss-ledger); §3 is the weeklies fix the user asked for by name.
Sources: lanes A–E and COVERAGE_AUDIT_2026-11-27.md in this folder and
~/workspace/heartbeat-shock/.*
