# C — Supervision Theory & Fleet Patterns for the Anti-Stall Disease

Research lane C, anti-stall design wave, 2026-11-27. User order: "online research
systems to design for this disease — it will come back shortly and strike for
weeklies."

The disease, as observed live:

- **F1** — a token stop collars ALL LLM-agent cron jobs at once, for hours–days.
  Every agent-layer rescuer shares the one dependency (tokens) that failed.
- **F2** — deployments wipe /etc; systemd units vanish (3×).
- **F3** — frequent VM reboots.
- **F4** — actuation collar: the token-free detector fired shocks during the
  outage that NOTHING executed, because every actuator was an LLM cron.
  Detection without token-free actuation is a diary, not a kickstand.
- **F5** — weekly jobs silently eaten by long collars; absence of evidence
  treated as no-news.
- **F6** — whole-VM death: only an external observer notices.

The fleet being critiqued (named, so the verdicts below attach to real choices):
heartbeat cron (10m checklist) · heartbeat-shock-watch cron (2m, fires cron.run
shocks at stale jobs) · check_beats.py (token-free systemd detector, 2m,
file-mtime heartbeats, per-source cooldowns, state in one JSON file) · one
code-level rescue (Telegram poll cycle) · Freeq bridge watchdog crons ·
MV coordinator revive detectors (cap 3 revives/episode) · meta-nags that watch
the watchers.

Five patterns follow. Each: the idea, sources, what it validates or condemns in
our current design (named), and the concrete change it implies.

---

## 1. Erlang/OTP supervision trees — the supervisor is simpler than the child, and it knows when to give up

**The idea.** An OTP supervisor does exactly three things: start children,
monitor them, restart them. It contains no business logic. Restart behaviour is
declared, not improvised:

- **one_for_one** — a dead child restarts alone; siblings are untouched.
  Correct when children are independent.
- **one_for_all** — any child's death restarts the whole group. Correct when
  the group shares state and partial state is worse than none.
- **rest_for_one** — children are an ordered dependency chain; a death restarts
  the dead child and everything started *after* it, never what came before.
- **Restart intensity** — `intensity`/`period`: if more than MaxR restarts
  occur in MaxT seconds, the supervisor terminates all its children and then
  *itself*, escalating the failure to its own parent. The point is explicit in
  the docs: prevent a process "repeatedly dying for the same reason, only to be
  restarted again." Default is a conservative 1 restart per 5 seconds.
- **"Let it crash"** — children don't defensively wrap themselves in retries
  and half-recovery; they crash to a clean state and the supervisor restarts
  them from known-good initial state.

Sources: Erlang OTP Supervisor Behaviour / supervision principles
(https://beta.erlang.org/doc/system/sup_princ.html).

**Validates in our fleet**

- check_beats.py being stdlib-only, dumb, and separate from the jobs it watches
  is the one genuinely OTP-shaped choice we have: the supervisor is simpler
  than the supervised.
- Coordinators checkpointing to disk so a fresh successor resumes from disk
  state is "let it crash" done right — crash to clean state, restart from
  known-good state.
- The revive cap (3 per episode) is the right *instinct*: unbounded revival is
  a restart loop, and OTP agrees a supervisor must be able to stop.

**Condemns in our fleet**

- **Our "supervisor" of record is an LLM cron.** heartbeat-shock-watch (2m)
  reads the report and fires cron.run shocks. In OTP terms the supervisor is
  *more* complex, *more* fragile, and *shares the children's failure mode*
  (tokens) — the exact inversion of the model. When the collar came, children
  and supervisor died together (F1/F4). A supervisor that can be collared by
  the same event as its children is decoration.
- **Our revive cap has the wrong shape.** OTP intensity is a *rate* — restarts
  per period — after which the supervisor itself dies and escalates. Our cap is
  a count per "episode," and an episode is self-defined (it ends when work
  lands or a coordinator completes). Episodes can chain forever: 3 revives,
  episode boundary, 3 more, indefinitely — a restart loop with bookkeeping.
  Worse, when the cap does hit, escalation goes to the parent agent — which
  during a collar is dead too. OTP escalation works because the parent is a
  *different, simpler* process; ours escalates into the same failure domain.
- **We have no declared restart strategies.** Everything is implicitly
  one_for_one. But parts of the fleet are really dependency chains
  (proxy.env → Freeq bridge → inbox watch → heartbeat evidence) — when the
  head of that chain is rebuilt, downstream consumers keep acting on stale
  state instead of being restarted with it (rest_for_one). And the writers of
  the shared shock/cooldown JSON are a one_for_all-shaped group: multiple
  writers, one file, partial state worse than none.

**Concrete change implied**

1. Demote heartbeat-shock-watch from actuator to *reporter*. All actuation
   moves into the code layer (the kubelet move, §2). The LLM layer may
   explain, summarise, and escalate to the user — it may not be a load-bearing
   restart path.
2. Replace "3 revives per episode" with OTP-shaped intensity: e.g. **3 revives
   per rolling hour per target; on breach, the target is parked, and the
   escalation fires on a token-independent channel** (the external switch,
   §4) — not to another agent.
3. Write down a strategy per fleet group: one_for_one for independent posters
   and nags; rest_for_one for the proxy → bridge → watcher chain (rebuild the
   head, restart the tail, invalidate downstream watermarks); single-writer
   rule for every state file (one_for_all groups get exactly one writer, or
   the file is owned by the reconciler in §2).

---

## 2. Kubernetes — level-triggered reconciliation and a dumb local actuator beat edge-triggered shocks

**The idea.** Kubernetes is not an event system; it is a swarm of control
loops. Each controller endlessly: observes actual state, compares it to
declared desired state, acts to close the gap. Controllers are
**level-triggered, not edge-triggered** — they react to the *current
difference*, not to a remembered sequence of events, so "a controller that
crashes, misses a notification or runs twice still converges to the right
result." Missed events do no lasting harm because the gap itself is the
signal, re-derived every loop.

Health is split into distinct probe types, executed by the **kubelet** — a
small, local, per-node agent that acts on its own node without asking the
control plane:

- **Liveness** — is the process stuck beyond self-recovery? Repeated failure →
  the kubelet restarts the container. Liveness must check *only the process
  itself*; the docs warn explicitly that a liveness probe which checks
  dependencies makes every replica fail at once during a dependency blip and
  turns it into a cascading restart outage.
- **Readiness** — can it do useful work right now? Failure removes it from
  service but restarts nothing; it rejoins when ready. Alive-but-useless is a
  readiness state, not a death.
- **Startup** — a slow starter gets a protected runway so liveness doesn't
  kill it mid-boot (our post-reboot false-death readings are exactly this).

Sources: Kubernetes probe concepts
(https://v1-35.docs.kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/);
probe configuration and the cascading-failure caution
(https://v1-33.docs.kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/);
level-triggered reconciliation
(https://bewiseapps.com/software-architecture-wise/cloud-native/containers-and-orchestration).

**Validates in our fleet**

- check_beats.py + systemd is our kubelet embryo: local, token-free, acting on
  the node it lives on. The Telegram code-shock (detector runs one poll cycle
  itself) is the first true kubelet-shaped actuation we have — and it is the
  one rescue that cannot be token-collared. The pattern says: more of this,
  for everything.
- File-mtime heartbeats are legitimate probe evidence — cheap, local,
  hard to fake.

**Condemns in our fleet**

- **Our shock model is edge-triggered, and F5 is the price.** A shock fires on
  the *transition* into stale (subject to cooldown bookkeeping). If that
  transition is missed, consumed by a dedupe entry, or lands inside a collar,
  nothing re-derives it. A weekly job eaten by a 3-day collar produces one
  stale transition that scrolls past a broken bookkeeping file — and then
  silence forever, because "still stale" is a terminal state in our design
  once the cooldown lapses. In a level-triggered system a missing weekly
  output is a *standing diff* — desired: output exists by deadline; actual:
  it doesn't — and the diff is re-presented every loop until it closes. It
  cannot be eaten.
- **The detector's own desired state lives in the place that gets wiped.**
  Our units are declared in /etc; F2 deletes the declaration and the thing
  itself together, and recovery waits for an agent to notice. In the K8s
  shape, desired state lives in durable storage and a loop re-asserts it: a
  wiped unit is not an incident, it's just `actual ≠ desired` on the next
  2-minute pass.
- **We conflate liveness and readiness, so collars look like deaths.** During
  a token stop the fleet is not dead; it is *not ready* — alive, unable to do
  useful work, certain to rejoin. Our model has one state (stale) and one verb
  (shock). Shocking a not-ready fleet accomplishes nothing and, on collar
  lift, contributes to the thundering herd of everything restarting at once.
  We need the readiness state explicitly: when the token channel is down, the
  reconciler should mark agent-layer jobs not-ready, suppress futile shocks,
  and hold desired state until readiness returns.
- **Several of our probes check dependencies.** Any heartbeat whose freshness
  depends on a downstream service (an API round-trip, a proxy) is a liveness
  probe checking a dependency — the documented recipe for correlated restart
  storms when the dependency blips.

**Concrete change implied**

1. **A desired-state manifest in persistent storage** (workspace, not /etc):
   every systemd unit that must exist, every code-rescue that must be armed,
   every scheduled job that must produce an output, and the deadline by which
   the output is owed. A code reconciler (the evolved check_beats.py, systemd,
   2m) diffs manifest vs reality every pass and closes gaps itself:
   reinstall a wiped unit, re-run an owed poll, re-fire an owed output job
   whose deadline passed with no artifact. Edge-triggered shock events become
   a logging detail; the loop's diff is the mechanism.
2. **Split every heartbeat into liveness and readiness.** Liveness: the local
   process is cycling (mtime). Readiness: its channel works (tokens flowing,
   proxy answering, API reachable). Restart on liveness failure only;
   not-ready gets patience and a held diff, not shocks.
3. **Startup grace after every boot:** no source is judged stale until
   boot_time + its startup window. This kills the recurring post-reboot
   false-death class (F3) at the root.

---

## 3. Fencing, leases, STONITH — a lock stops a polite holder; only a fence stops a paused one

**The idea.** Singleton work needs exactly one actor, and the naive tools
don't deliver it:

- A **lease** is a lock with an expiry: hold it, renew it, lose it if you stop
  renewing. But leases rest on timing assumptions. The canonical failure
  (Kleppmann's critique of distributed locking): holder A pauses — GC, VM
  stall, scheduler preemption — longer than the lease. The lease expires, B
  legitimately takes over, then A wakes *still believing it holds the lease*
  and acts. A TTL lock guarantees exclusive possession of the lock key, not
  exclusive execution of the protected work.
- The fix is a **fencing token**: every grant carries a monotonically
  increasing number; the *protected resource* remembers the highest token it
  has accepted and rejects writes from any lower one. Safety moves to the
  place where damage happens, so it holds even when clocks and pauses
  misbehave. "The lock service is not the lock; the resource's rejection of
  stale tokens is the lock."
- When the resource can't check tokens, clusters use **STONITH** — fence the
  old node by force (power, revoked access) *before* promoting the new one.
  Google SRE's own cautionary tale: a pair of file servers that elected a
  master by heartbeat timeout + STONITH ended up "either both active or both
  down" when the network degraded, because simple timeouts can't decide who
  is really dead.

Sources: leader election, leases, fencing
(https://www.dbraven.com/knowledge/patterns/leader_election); leases, fencing
tokens and split-brain (https://blueprintsd.vercel.app/learn/05-05-leases-fencing-and-split-brain);
avoiding split-brain (https://engineering-atlas.hogivano.dev/l/sd/split-brain-problem/).

**Validates in our fleet**

- poll.lock flock is a correct local mutex for the one rescue that matters
  most: two poll cycles genuinely cannot overlap on this machine, and the
  exit-2 "lock held" path correctly treats contention as a no-op. As a *local*
  primitive, it's right.
- The Freeq watchdog's verify-before-relaunch discipline (check traffic and
  status freshness before restarting; NAMES-probe to confirm death) is
  fence-instinct: confirm the old actor is dead before promoting a new one.
  It was learned from real duplicate-supervisor fights.

**Condemns in our fleet**

- **flock is where our fencing story ends, and it's a baby version.** It is
  advisory, single-machine, and carries no token. It says nothing to the
  *resource*. Our protected resources — the IRC nick, status.txt, the CDN
  watermark, the release queues, the outbox — accept writes from whoever
  shows up. The duplicate-supervisor fights we already lived (two bots
  nick-fighting, clobbering status.txt) are textbook split-brain: two actors,
  each believing it was the legitimate rescuer's child, and no epoch anywhere
  for the resource to reject the stale one by. We fixed those by hand, with
  kill-all-and-verify rituals recorded in AGENTS.md. A ritual is a fence that
  only exists while a careful agent is awake — i.e., not during the disease.
- **Our rescuers can be paused holders too.** A watchdog cron that starts a
  replacement while the original is merely stalled (namespace-blinded pgrep
  misses are in our own lessons) is Kleppmann's scenario with shell scripts.
  "Looks dead from here" is not death.
- **Cooldown state is unfenced shared state.** The single shock/cooldown JSON
  is written by multiple layers with no token and no single-writer rule; lose
  or corrupt it and dedupe resets — duplicate shocks, duplicate relaunches.

**Concrete change implied**

1. **Epochs on actuation.** A monotonic counter (owned by the reconciler,
   stored in persistent workspace) increments on every rescue grant. Every
   side-effecting rescue writes its epoch where the resource can see it:
   the bridge supervisor stamps its epoch into status.txt; the CDN sync
   refuses to advance the watermark for a run whose epoch is below the last
   recorded; a poster lane refuses to act under a superseded epoch. Stale
   actors then fail harmless at the resource instead of fighting.
2. **Fence-before-promote, codified in code, not in agent memory:** any
   code-level relaunch must (a) positively terminate the old PID set,
   (b) verify the resource is free (port/nick/lock), (c) only then start the
   replacement — the manual ritual from AGENTS.md, moved into the watchdog
   code path so it runs while no agent is awake.
3. **Self-fencing for side-effecting jobs:** before a job performs an
   irreversible act (post, send, watermark advance), it checks its own lease
   is still the current epoch. A job that wakes from a long pause with stale
   authority stops itself — the resource check and the self-check are the
   same token read.

---

## 4. Correlated failure & the dead man's switch — the rescuer must not share the failure it rescues from

**The idea.** Google's SRE book is blunt about monitoring design: pages must
be actionable, symptom-based, and few — and, structurally, the monitoring
must not share fate with the monitored. The Prometheus ecosystem embodies
this as the **Watchdog alert**: an alert that *always fires*, on purpose,
routed to an external dead man's switch (e.g. a healthchecks-style ping
endpoint). As long as pings arrive, silence is healthy. If the monitoring
stack itself dies, the pings stop — and the *absence* pages you from outside,
the one failure the in-system pipeline physically cannot report itself. The
general principle is **alerting on absence**: a process that is alive and
processing nothing produces no errors and looks healthy by every host metric;
the valuable alert is "the good thing stopped happening." Amazon's
blast-radius work (cell-based architecture, shuffle sharding) is the same
instinct applied to architecture: assume failure, and pre-decide how much of
the system any one failure is allowed to take with it — more copies of the
same thing in the same failure domain is not redundancy.

Sources: Google SRE, Monitoring Distributed Systems
(https://sre.google/sre-book/monitoring-distributed-systems/); the dead man's
switch / Watchdog pattern and alerting on absence
(https://www.chakit.ai/blog/the-agent-needs-a-heartbeat); Amazon Builders'
Library on blast-radius isolation incl. shuffle sharding
(https://aws.amazon.com/blogs/aws/check-out-the-amazon-builders-library-this-is-how-we-do-it/).

**Validates in our fleet**

- Having a token-free layer at all (systemd + stdlib Python) is a real second
  channel: it survived the token collar, which is more than most fleets get.
- HEARTBEAT.md's rule "flowing PING/PONG means alive regardless of status.txt"
  is black-box symptom checking — the SRE-preferred kind — over white-box
  self-report.

**Condemns in our fleet**

- **Every layer shares fate with something it rescues.** LLM rescuers share
  tokens with LLM children (F1). The code rescuer shares the VM, the disk,
  the boot, and /etc with everything (F2/F3/F6). The meta-nags watch the
  watchers from *inside the same house* — an infinite regress that terminates
  at nobody. When the whole VM dies, our current design's detection time is
  "whenever the user next wonders why it's quiet." That is F6, unmitigated,
  today.
- **We alert on presence (errors, stale flags) far more than absence.**
  Stale-flag alerting only works if the flag-writer lived long enough to go
  stale *and* the checker lived long enough to notice. A weekly that never
  runs writes nothing, errors nothing, and — absent a deadline ledger —
  alerts nothing (F5).
- **Redundancy of components, singularity of domain.** We have many
  watchdogs; they are all the same watchdog wearing different cadences. The
  blast radius of "tokens stop" is 100% of the agent layer; of "VM dies" is
  100% of everything. Nothing in the design pre-bounds either.

**Concrete change implied**

1. **An external dead man's switch — the single highest-value missing
   component.** The code layer emits a heartbeat ping every few minutes to
   infrastructure we do not operate on this VM (a healthchecks-style hosted
   endpoint, or a scheduled workflow on independent infrastructure checking a
   heartbeat timestamp we push out). If pings stop for >N minutes, the
   *external* system notifies the user through a channel that does not depend
   on this VM, this token account, or the Telegram bot this VM runs. This is
   the only mechanism in this entire report that sees F6, and it also bounds
   F1: a collar longer than the threshold becomes a user-visible event with a
   timestamp, not a silent day.
2. **Three substrates, deliberately diverse:** systemd/code (dumb, local,
   token-free), agent crons (smart, explain, repair the weird stuff), and the
   external switch (dumbest, independent, only knows silence). Each rescues
   only what the layer below cannot, and no two share a dependency.
3. **Per-job absence contracts:** every scheduled job — weeklies first —
   declares "artifact X exists by time T" in the manifest (§2). Absence at
   deadline is the alert; the reconciler holds the diff open until the
   artifact exists, so a collar delays a weekly instead of deleting it.

---

## 5. Alert & report design — one collar should produce one page, and silence should be a signal with a deadline

**The idea.** The SRE Workbook's multi-window, multi-burn-rate alerting
exists to solve a two-sided problem: page fast on real outages, never page on
blips, and *reset fast* when the problem clears. The pattern pairs a long
window (significance) with a short window (still happening?): page at burn
rate 14.4 over 1h **and** 5m; ticket at slower burns over 3d/6h. Around it
sits the routing discipline: dedupe identical alerts, group related ones into
a single notification, and **inhibit** downstream alerts when an upstream
root cause is already firing — don't page for 40 services when the database
is down. Silences/maintenance windows must expire automatically. And the
SRE book's page contract: every page urgent, actionable, and requiring
judgement; anything else is a ticket or a log line. Alert fatigue is not a
people problem; it's a design defect — routinely ignored alerts train the
human to ignore the real one.

Sources: Google SRE, Monitoring Distributed Systems
(https://sre.google/sre-book/monitoring-distributed-systems/); multi-window
burn-rate alerting, grouping, inhibition, dedupe
(https://engineering-atlas.hogivano.dev/l/sd/alert-monitoring/).

**Validates in our fleet**

- Cooldowns and dedupe keys exist at all — much of the fleet's routine
  operation is correctly silent, and proactive preferences already encode
  "routine shocks are never user-facing." Signal discipline is a stated
  value, not an accident.
- "Report only a shock that failed to revive its target" is the actionable-
  page contract in miniature.

**Condemns in our fleet**

- **Dedupe keyed on source, forever.** Our dedupe suppresses repeats of the
  *same source* alert; when bookkeeping lapses or the state file resets, the
  same failure re-alerts as if new — and conversely, a genuinely new failure
  of an already-flagged source can be swallowed as a duplicate. Production
  dedupe keys on (alert, instance, **failure epoch**): same incident, one
  notification thread; new incident, new thread. We have no incident/epoch
  concept in alerting at all.
- **No inhibition.** During the collar, every stale source is an independent
  fact to report; the fleet experienced one root cause (tokens) as dozens of
  separate stale jobs. With inhibition, one "token channel down" signal
  suppresses the entire downstream stale family — the user should have
  received one message ("the agent layer is collared; code layer alive;
  weeklies held, not lost") instead of a day of silence followed by a flood.
- **Single-window thresholds everywhere.** A 15-minute staleness threshold
  can't distinguish a reboot blip (F3, weekly occurrence) from a day-long
  collar (F1) — so we either page on blips or stay silent on disasters,
  depending on where the one threshold sits. Multi-window fixes exactly
  this: stale >15m AND still stale at +1h = escalate; stale patterns
  recurring over 3 days = ticket-level "this source is chronically flaky"
  even if each instance self-heals.
- **"Still stale" is where alerts go to die.** A source that stays stale
  exits the news cycle: reported once (maybe), then suppressed by cooldown
  while remaining broken indefinitely. Burn-rate thinking inverts it:
  *duration* of staleness is itself the escalating signal — the longer the
  diff stands open, the louder, not quieter, it should get.

**Concrete change implied**

1. **Failure epochs:** the reconciler opens an epoch when a diff opens and
   closes it when the diff closes. All notifications dedupe within an epoch;
   a new epoch is a new incident and may re-notify. Cooldowns become
   per-epoch reminder intervals, never permanent suppression.
2. **Inhibition tree:** token-channel-down inhibits all agent-layer staleness;
   VM-just-booted inhibits everything for the startup window; reconciler-down
   (detected externally) inhibits nothing and pages alone. One root cause,
   one page.
3. **Two-window escalation for staleness:** fast window (15m stale →
   code-layer acts silently), slow window (still stale at 2h → user-facing,
   once per epoch; still stale at 12h → re-notify at higher urgency).
   Chronic slow burn (same source stale in 3 separate epochs in 7 days →
   ticket in the daily report, naming it as a design problem, not an
   incident).

---

## (a) The 5 highest-leverage design changes, ranked

1. **External dead man's switch.** A dumb ping out of the VM every few
   minutes to independent infrastructure; absence pages the user via a
   channel this VM doesn't control. It is the only change that sees F6, it
   time-bounds F1, and it terminates the watchers-watching-watchers regress
   with an observer that shares no fate with anything here. Cheapest item on
   this list; largest uncovered failure class closed.
2. **Level-triggered code reconciler over a persistent desired-state
   manifest.** Desired units, armed rescues, and owed outputs (with
   deadlines) declared in workspace storage; a systemd code loop diffs and
   closes gaps every 2 minutes. This converts F2 from an incident into a
   no-op, F5 from silent loss into a held diff, and F4 from a diary into
   actuation — three failure classes with one mechanism.
3. **Move all actuation into the code layer; demote LLM jobs to reporters.**
   The OTP/Kubernetes agreement: the supervisor/actuator must be simpler
   than and independent of the supervised. heartbeat-shock-watch firing
   cron.run shocks is the current architecture's central wrongness; the
   Telegram code-shock is the template for its replacement.
4. **Fencing epochs + fence-before-promote in code.** Monotonic actuation
   epochs checked at the resource, and kill-verify-start as code, not as an
   awake agent's ritual. This ends the duplicate-actor damage class
   (nick-fights, clobbered status files, double syncs) which is the main way
   our *rescues* have historically caused outages of their own.
5. **Absence contracts + epoch-based alerting with inhibition and
   two-window escalation.** Every job owes an artifact by a deadline;
   alerts dedupe per failure epoch, inhibit under a root cause, and grow
   louder with duration instead of expiring into "still stale." This makes
   the human-facing surface trustworthy: one collar = one message, silence
   = genuinely nothing owed.

## (b) The deepest structural problem, honestly

Our fleet has redundancy of components and singularity of failure domain.
Every rescuer we own shares fate with the thing it rescues at exactly the
layer where the real failures live: the agent rescuers share the token
account with the agent children, so the collar takes both; the code rescuer
shares the VM, the disk, the boot, and the wipeable /etc with everything, so
the wipe and the whole-VM death take both; and every notifier lives inside
the system it would need to report on, so the worst failures are not just
unfixed but *unwitnessed* — the system's silence is indistinguishable from
its health, which is why a lost day presented as a quiet day. We have been
treating this as a coverage problem and adding watchers; it is a topology
problem. The supervision tree has no root outside itself. Until one dumb
observer lives on infrastructure we don't run, holding a dead man's switch
over the whole VM, and one dumb reconciler inside owns actuation without
needing tokens, additional heartbeats and kickstands mostly add more things
that can be collared together — the fleet will keep failing exactly as it
did this week: completely, quietly, and with every individual component's
design working as intended.

---

*Lane C — research + critique only. No fleet component was changed by this
report. Companion material: COVERAGE_AUDIT_2026-11-27.md (same wave's
measured inventory), AGENTS.md freeq/heartbeat-shock lessons (the manual
fencing rituals cited in §3).*
