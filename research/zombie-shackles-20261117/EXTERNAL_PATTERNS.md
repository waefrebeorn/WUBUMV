# Zombie Shackles — External Patterns Study

*External research wave, ZOMBIE SHACKLES study. User order: Telegram msg 597, 2026-11-17 ~21:40 EST ("study how to solve your zombie shackles"). This file: how the wider world solves durable, self-healing execution, judged against WuBu's actual environment. Companion wave covers the internal failure inventory; this file is the pattern catalogue + ranked adoption list.*

---

## 0. The environment every pattern is judged against

- One Linux VM, everything runs as root, no paid infra, no second machine.
- The VM reboots frequently and without warning.
- The agent runtime **reaps its own backgrounded children after ~10–20 min**. Anything the agent spawns directly is suspect by construction. **systemd and cron survive**; they are the only two supervisors that outlive the agent.
- Long tool calls time out at 180 s. Scheduled-job workers die mid-task on database pool timeouts. Some re-runs never execute at all (`out_of_credits`) yet look, from the outside, like they were dispatched.
- There is no Postgres/MySQL service guaranteed to be up independent of the agent runtime — the runtime's own database is one of the things that times out. **The filesystem is the only store that is always there.** This single fact decides most of the judging below: patterns whose journal lives in files transfer; patterns whose journal lives in a database the agent doesn't control do not, unless the DB is a local file (SQLite) owned by the job itself.

### Zombie classes (used throughout)

| ID | Class | Symptom |
|----|-------|---------|
| Z1 | **Reaped child** | Agent-spawned background process killed at ~10–20 min, mid-work, no error anywhere |
| Z2 | **Reboot amnesia** | VM reboot wipes all in-memory state; work restarts from zero or not at all |
| Z3 | **Mid-task worker death** | Scheduled worker dies on transport/pool timeout while its child script keeps running (or vice versa) |
| Z4 | **Timeout truncation** | 180 s tool-call ceiling cuts a long operation; caller can't tell how far it got |
| Z5 | **Lost report** | Work completed, deliverable on disk, but the completion report never reaches the parent |
| Z6 | **Phantom dispatch** | A revive/re-run is issued but never executes (`out_of_credits`); the system believes it retried |
| Z7 | **Hung-but-alive** | Process exists, PID alive, doing nothing useful forever (wedged loop, deadlocked call) |
| Z8 | **Double execution** | A revive fires while the original is still running → two writers, clobbered state, duplicate side effects |
| Z9 | **Torn state** | Crash mid-write leaves a half-written JSON/state file that the next reader trusts |

Current hand-rolled mitigations already in place (for reference when judging "cost to adopt"): systemd services for daemons, transient `systemd-run` units for long syncs, cron kickstand ladders that check disk artifacts, revive detectors with caps, dedupe state files, checkpoint/watermark files, temp+verify+atomic-rename JSON writes. Several patterns below turn out to be *names and sharpenings* of things WuBu already does — which is good news: adoption is often "tighten the existing shape," not "install a stack."

---

## 1. Durable execution systems

### 1.1 Temporal — event history + replay

**Mechanism.** A workflow is split into deterministic orchestration code and side-effecting *activities*. The server appends every command the workflow issues to an append-only, per-execution **Event History**. On worker crash, any worker re-runs the workflow function from the top; each re-issued command is matched against history, completed activity results are fed back from the journal instead of re-executed, and execution continues from the first unrecorded command. "Replay, not snapshot: workflow state is never serialized — the program is its own checkpoint." Activities are **at-least-once**: a worker can crash after the side effect but before recording completion, so activities must carry a business **idempotency key** derived from durable identity (`workflowId + operationName`), never from an attempt number. Long activities must **heartbeat** within a Heartbeat Timeout; heartbeat *details* are the only progress that survives into the retry, so they double as a mini-checkpoint. Default activity retry policy is effectively retry-forever with backoff (1 s initial, ×2.0, capped at 100 s, unlimited attempts) — retries are the default state of the world, not an exception path. (Sources: Temporal docs summaries via sparkles.petar-kirov.dev/research/algebraic-effects/durable-execution/temporal; techfabric.com, "What Is Durable Execution?"; systemdesigner.net/technology/temporal.)

**What transfers without the stack:**
- **The journal discipline**: an append-only per-job log where each completed step writes one line *before* the next step starts. WuBu's watermark/checkpoint files are a degenerate 1-entry version of this.
- **Idempotency keys derived from logical identity, not attempt count.** A step is named `job:step:logical-input-hash`; retries reuse the name; the step checks "did I already complete under this name?" before acting.
- **Heartbeat details as progress payload**: a heartbeat that carries *how far* the work got (e.g. last completed unit), not just "alive."
- **Retry-forever-with-cap-and-backoff as default posture** for idempotent steps, with a separate escalation when the cap trips.

**What does not transfer:** the server, the determinism requirement (agent work is LLM-driven and inherently non-deterministic — replay of the *decision* code is meaningless; only replay of the *step ledger* is), and the four-service cluster (Frontend/History/Matching/Worker) — absurd on one VM that reboots (dev.to, "Restate's Single Binary vs Temporal's Cluster").

- **Kills:** Z2, Z4, Z5 (journal = completion record), Z8 (idempotency keys).
- **Cost here:** zero infra; it's a file-format and discipline change in job scripts.
- **Sketch:** every long job gets `~/workspace/<job>/journal.jsonl` — one JSON line per step: `{step, key, started_utc, done_utc, result_ref}`. The job script, on start, reads the journal and skips any step whose `key` has a `done` line. Steps are written to be safely re-runnable under the same key. This is DBOS's model (§1.2) with the database replaced by an append-only file.

### 1.2 DBOS — the journal is just rows in a database you already have

**Mechanism.** DBOS Transact is a *library, not a service*: workflow step outcomes are checkpointed row-by-row into a Postgres "system database" (`workflow_status`, `operation_outputs`). Recovery = re-run the function; before each step, check the table — if a checkpoint exists, return it instead of executing; the first step with no checkpoint is where the original died, and execution resumes there. "One database write per step (to checkpoint the step's outcome) plus two per workflow." Steps are tried at least once but **never re-executed after they complete**. Also provides durable queues and durable sleep (wakeup time stored in the DB, survives restart). (Sources: DBOS docs via sparkles.petar-kirov.dev/research/algebraic-effects/durable-execution/dbos; pypi.org/project/dbos; Skiadopoulos et al., *DBOS: A DBMS-oriented Operating System*, PVLDB 2022.)

**Why this is the closest fit conceptually:** DBOS's insight is that you don't need a workflow *server*, you need a durable *table* and a convention. WuBu's equivalent of "a database you already have" is the filesystem, and the equivalent of the table is a journal file or a per-job **SQLite file owned by the job**. SQLite matters here: it gives real transactions (atomic multi-field state transitions, §3) in a single file with no server, and it is not the runtime's pooled database that times out — it's opened by the job process itself, under systemd or cron, both of which survive.

- **Kills:** Z2, Z3, Z4, Z9 (transactional state transitions).
- **Cost here:** low. Python's stdlib `sqlite3` is already present everywhere WuBu's scripts run. No daemon.
- **Sketch:** for each recurring job family, one SQLite file, e.g. `~/workspace/goals/<goal>/hidden_files/jobstate.db`, with two tables in the DBOS shape: `runs(run_id, job, started, status, heartbeat_utc, progress)` and `steps(run_id, step_key, done_utc, result_ref)`. Kickstand/revive logic reads this instead of inferring state from mtimes. A run that never wrote its first row *did not execute* — which is exactly the Z6 test (see §4.3).

### 1.3 Restate — single binary, embedded log

**Mechanism.** Restate is one Rust binary with an embedded RocksDB journal; instead of workers polling, it *pushes* invocations to handlers over HTTP/gRPC, journals every step, and handles retries/recovery. Same journal-and-replay core as Temporal ("Both Restate and Temporal… journal every step and replay it after a crash"), radically smaller operational shape: "You download one binary, you run it, and you have durable execution." Licensed under the Business Source License. (Sources: dev.to/andriiboyko, "Restate's Single Binary vs Temporal's Cluster"; cloudrps.com, "Durable Execution: Restate, DBOS, Hatchet & Inngest Compared"; varcore.dev comparison.)

**Judgement:** the *shape* is the lesson — if WuBu ever adopts a real engine, a single self-contained binary under systemd is the only viable shape; a cluster is not. But adopting Restate itself means rewriting job logic as HTTP handlers against a BSL-licensed server whose journal lives in its own RocksDB — a new single point of failure on a VM that already loses processes, and it does nothing for work that lives in cron/agent land rather than in handlers. **Bank the shape, skip the adoption.**

- **Kills (if adopted):** Z2, Z5. **Cost:** high (rewrite + new daemon + licence). **Verdict: do not adopt; cite as proof the journal idea doesn't need a cluster.**

### 1.4 Inngest & Hatchet — step memoization, DAG queues

**Mechanism.** Both are variations on the same journaled-step core: Inngest memoizes step results for event-triggered functions (with an async/checkpointing mode that trades durability for speed — the bitsinfra benchmark explicitly excludes async-persistence modes from "matched durability" comparisons); Hatchet models work as DAGs of tasks with durable queues, aimed at structured multi-stage pipelines. The cross-vendor invariant, stated cleanly by bitsinfra's matched-durability benchmark: *"When a step finishes, the engine records its result somewhere durable before the code moves on. After a crash, it runs the code again from the top and hands back the recorded results instead of running those steps again"* — and the honest cost accounting: a durable step costs one durable write, from ~1 ms to a few hundred ms depending on the engine. (Sources: bitsinfra.com, "Durable execution at the speed of the disk"; cloudrps.com comparison.)

**What transfers:** Hatchet's DAG shape matches WuBu's multi-stage production pipelines (intake → volley → QC → assembly → delivery): each stage is a journaled step with named inputs/outputs, and a stage is re-entered only if its journal entry is missing. Inngest's warning transfers too: **async checkpointing is not durability** — a step result held in memory "until a batch fills" is exactly WuBu's Z5 failure wearing a nicer coat. If a step's completion isn't on disk before the next step starts, it isn't done.

- **Kills:** Z4, Z5. **Cost:** zero (discipline). **Sketch:** pipeline stage gates already exist (GATE_LOG, flags); the change is ordering — write the stage-completion record *before* starting the next stage, never after, and make the record carry the output's identity (path + hash), not just a boolean.

### 1.5 The transferable core of all durable execution

Every engine above reduces to four rules, all adoptable with files:

1. **Journal before progress.** A step's completion is recorded durably (append + fsync, §3.2) before dependent work begins.
2. **Resume = re-run and skip.** Recovery re-enters the same code path; completed steps short-circuit from the journal. No special "recovery mode" code.
3. **Steps are at-least-once; effects are made once by key.** Every side effect carries a stable idempotency key (§3.4).
4. **Heartbeats carry progress,** not just liveness (§2.2).

A directly relevant existence proof from outside the workflow-engine world: a desktop AI companion ("Ankita AI") built exactly this for agent work — one `task.json` per task holding the goal and a receipt for every tool call, written atomically (temp file, fsync, rename), each step moving through `requested → started → settled / uncertain / not_run`, with a **hash of tool name + arguments** as the replay guard: before any mutation runs, if the same action-hash already settled, it is blocked rather than repeated. Steps still `started` at crash time become `uncertain` and the task lands in `needs_review` instead of silently "completed." Recovery only touches tasks whose owning PID is actually dead — "a live process keeps its lease; a second process cannot steal a running task by declaring it interrupted." (Source: dev.to/krish_verma_77e28d3fd63ca, "How I built resume for my desktop AI companion.") This is, nearly line for line, the shape WuBu's coordinators need — and it validates the file-based approach for agent workloads specifically.

---

## 2. Supervision classics

### 2.1 Erlang/OTP — supervision trees, let-it-crash, restart intensity

**Mechanism.** A supervisor's only job is starting, stopping, and monitoring children; it contains no business logic. Children are declared in child specs with a restart type — **permanent** (always restart), **transient** (restart only on abnormal exit), **temporary** (never restart) — and the supervisor has a restart *strategy* for coupled failures: **one_for_one** (restart only the dead child), **one_for_all** (restart all siblings), **rest_for_one** (restart the dead child and everything started after it). Crucially, supervisors enforce a **maximum restart intensity**: if more than MaxR restarts occur within MaxT seconds, the supervisor gives up, terminates all children, and escalates by dying itself — turning an infinite crash loop into one loud failure at the level above. The philosophy is "let it crash": write the happy path, let unexpected state kill the process, and let the supervisor restore a known-good fresh instance. Trees are hierarchical — the stable "error kernel" sits at the top, risky I/O work at the leaves. (Sources: erlang.org supervisor documentation, www2.erlang.org/documentation/doc-12.0/lib/stdlib-3.15/doc/html/supervisor.html; vectree.io, "Design patterns of Erlang OTP Supervision Trees and GenServers"; cosmiclearn.com/elixir/supervisor.php.)

**What transfers:**
- **The child-spec taxonomy as a per-job declaration.** Every WuBu job should declare, in one line, which kind it is: *permanent* (bridges, daemons → systemd `Restart=always`), *transient* (batch jobs → restart only on abnormal exit, i.e. a clean "nothing to do" exit must NOT trigger a revive), *temporary* (one-shot deliveries → never auto-revive; a human/agent decision re-fires them). WuBu's revive detectors currently re-derive this judgement every pass; OTP says write it down once, declaratively.
- **Restart intensity = the revive cap, with escalation semantics.** WuBu already caps revives; OTP adds the missing half: when the cap trips, the failure *escalates* (one clear "this job is crash-looping, parent decide") instead of the detector silently going quiet or looping forever. A capped job should produce exactly one escalation artifact on disk and then stop being retried.
- **rest_for_one for pipelines:** if stage 2 of a pipeline dies, stages started after it hold stale assumptions — restart the suffix, not the world and not just the one stage.

- **Kills:** Z1, Z3, Z7 (via supervision), and the meta-zombie: infinite silent revive loops.
- **Cost here:** zero infra — systemd already implements permanent/transient (`Restart=on-failure` ≈ transient; `Restart=always` ≈ permanent) and intensity (`StartLimitBurst`/`StartLimitIntervalSec`). For cron jobs, the taxonomy is a field in the job's state file that the revive detector reads instead of guessing.
- **Sketch:** add `restart_class: permanent|transient|temporary` and `max_revives_per_hour` to each job's state record; revive detector refuses to revive `temporary`, revives `transient` only on non-zero/abnormal termination evidence, and on cap-trip writes one `ESCALATED` marker file and goes silent on that job.

### 2.2 systemd — WatchdogSec, Type=notify, OnFailure

**Mechanism.** Beyond `Restart=`, systemd has a real watchdog: with `Type=notify` + `WatchdogSec=N`, the service must send `WATCHDOG=1` via `sd_notify` at least every N seconds (convention: ping at N/2, from a thread that isn't the one that can block). Miss the deadline and systemd kills and (with `Restart=on-watchdog`/`on-failure`/`always`) restarts it. This is the specific cure for the *hung-but-alive* class: "WatchdogSec adds active liveness monitoring — the service must send periodic heartbeats or systemd kills and restarts it, catching stuck processes that standard exit-based restart cannot detect" — deadlocks, infinite hangs on an external dependency, loss of progress inside the service. Supporting cast: `StartLimitBurst`/`StartLimitIntervalSec` as the brake on restart loops (OTP's intensity, §2.1), `RestartSec` backoff, and `OnFailure=` to trigger a separate unit (alarm/escalation) when a unit enters failed state. (Sources: oneuptime.com, "How to Configure systemd RestartSec and WatchdogSec"; mustafaerbay.com.tr, "Self-Healing Services with systemd Watchdog"; n0jcg.com, "Self-Healing ROC Services"; perlegeek.de, "Writing a Systemd Supervised Service.")

**Judgement for WuBu:** this is the single highest-value *unused* systemd feature in the current setup. WuBu's daemons run under systemd with restart policies, but a daemon that wedges (alive PID, dead loop — the bridge's historical silent-death pattern is a cousin) is invisible to exit-based restart. A watchdog converts Z7 from "discovered by a cron nag minutes-to-hours later" into "killed and restarted by the supervisor within one watchdog interval." Two adoption shapes:
- **Native:** services that can call sd_notify (a tiny `systemd-notify WATCHDOG=1` from the main loop, or the language's sd_notify binding) get `Type=notify` + `WatchdogSec=`.
- **Wrapper (for services that can't):** a shell wrapper as `ExecStart` that runs the real program as a child and pings the watchdog only while a *progress file* the program maintains keeps advancing — i.e. the heartbeat is gated on actual progress, not on the wrapper being alive. This fuses §2.2 with §1.5 rule 4: the ping means "progress happened recently," which is precisely the semantics WuBu's kickstands try to infer from outside.

Also: `OnFailure=` gives the escalation artifact of §2.1 for free — a unit that exhausts its start limits can trigger an `escalate@.service` that writes a marker file where the parent's nags will find it, instead of the failure living only in `systemctl status` output nobody reads.

- **Kills:** Z7 primarily; Z1/Z3 for anything moved under systemd.
- **Cost here:** low. Unit-file edits + a ping call (or wrapper) per daemon. No new software.
- **Sketch (per daemon):** `[Service] Type=notify, WatchdogSec=120s, Restart=on-watchdog, RestartSec=10s, StartLimitBurst=5 in 10 min (in [Unit]), OnFailure=escalate@%n.service`. Long batch jobs launched via `systemd-run` get the same treatment with a watchdog matched to their longest legitimate stall (2–3× the longest blocking operation, per the watchdog tuning guidance), so a wedged sync is killed by its own supervisor instead of being discovered by the revive detector an hour later.

### 2.3 runit / s6 / daemontools — the minimal supervision suites

**Mechanism.** The daemontools lineage: a scanner (`svscan`/`s6-svscan`/`runsvdir`) watches a service directory; per service, a tiny supervisor process runs the service's `run` script and restarts it on any exit; a `down` file suppresses autostart. s6's design criteria are instructive: the supervisor should *not wake up unless notified* (event-driven, not polling), should be small enough to be bug-free (s6-supervise's main file is <500 lines and allocates no heap), and supervision (keeping processes alive) is a *separate function* from machine management (policy), which belongs in a layer on top. (Sources: skarnet.org/software/s6/why.html; supervision list comparison, mail-archive.com; deepwiki.com, "Service Supervision Loop.")

**Judgement:** do **not** adopt a second supervision suite — systemd is already PID 1's supervisor here and layering s6 under it buys nothing ("It's insane to combine either of provided supervision suites with systemd," as one comparison bluntly puts it). What transfers is the *design ethic*, aimed squarely at WuBu's kickstand ladders: **the watcher should be dumber than the watched.** WuBu's cron nags are LLM-driven workers — the most complex, most failure-prone processes in the system are the ones doing the watching, which is why the watchers themselves die of pool timeouts (Z3) and need revive detectors watching them, recursively. The s6 lesson: push every check that can be a dumb mechanical test (process alive? progress file advanced? journal has a done-line?) down into systemd units, timers, and tiny shell scripts that cannot die of an LLM-runtime failure, and reserve agent attention for the residue that genuinely needs judgement. Every nag that can be demoted to a systemd timer + 20-line script is one less zombie class in the watcher layer itself.

- **Kills:** the meta-zombie — watchers dying unwatched (Z3/Z6 in the nag layer).
- **Cost here:** medium, incremental: demote one nag at a time; each demotion is a unit + timer + script replacing a cron-agent job.
- **Sketch:** `wubu-check-<job>.timer` (OnUnitActiveSec=) → `wubu-check-<job>.service` (oneshot shell script: test journal/progress, exit 0 healthy, exit 1 + write marker file unhealthy) → `OnFailure=escalate@…` handles the unhealthy path. The agent-layer nag then only reads marker files.

### 2.4 Leases, heartbeats, and fencing tokens

**Mechanism.** A lock that never expires deadlocks behind a crashed holder, so real locks are **leases**: ownership with a TTL that the holder must renew. But a lease alone is unsafe: the holder can pause (GC, scheduling, a long tool call) past expiry, another worker takes over, and then the paused holder wakes and writes anyway — split-brain. Martin Kleppmann's fix is the **fencing token**: every lease grant also issues a strictly increasing number; the holder presents its token with every write; the *storage* remembers the highest token it has accepted and **rejects any write carrying a lower one**. "The mechanism works only if tokens increase across acquisitions and the target resource checks them on every relevant operation" — a token the resource never checks is decoration. In consensus stores the token is free (etcd's `mod_revision`, ZooKeeper's zxid); in a SQL store it's an epoch column bumped on takeover, never on renewal, enforced by a conditional update (`… WHERE fence_token < :mine` — 0 rows updated means a newer holder already wrote). (Sources: Kleppmann's distributed-locking critique as presented in gyanbyte.com, "Distributed Locks, Leases and Fencing Tokens"; umatechnology.org, "Distributed Locks: Leases, Fencing Tokens, Redis, and Safer Alternatives"; matthewswong.com, "Leader Election in Distributed Systems: Leases and Fencing.")

**Judgement for WuBu:** this is the precise formal answer to **Z8 (double execution)** — the failure where a revive detector fires a replacement while the original (whose worker died, Z3) is still running underneath, and both write. WuBu's current defence is procedural care ("check if it's still running before reviving"), which fails exactly when the check itself is racing a pause. Fencing makes it structural:
- Each run of a job takes a **run epoch**: an integer incremented atomically in the job's state file/DB at acquisition (temp+rename or a SQLite `UPDATE … RETURNING`).
- The run stamps its epoch into everything it produces: journal lines, checkpoint files, output filenames or a sidecar `.epoch` per artifact.
- **Consumers enforce**: the assembler/next stage/detector accepts only artifacts whose epoch equals the job's current epoch; a late write from a superseded run carries a stale epoch and is rejected/quarantined instead of clobbering.
- The lease half: a run's claim is a heartbeat file (or `runs.heartbeat_utc` row) it must refresh; a run whose heartbeat is older than the TTL is *presumed* dead — but presumption only authorizes a takeover with a **higher epoch**, and fencing is what makes the takeover safe even if the presumption was wrong.

Note the honest limit: fencing protects resources that check the token. For WuBu that means the *next stage* and the *state files* must check — side effects already pushed to the outside world (an upload, a post) can't be fenced after the fact, which is why those need idempotency keys instead (§3.4).

- **Kills:** Z8; hardens every revive against Z3's ambiguity.
- **Cost here:** low-medium. An epoch integer in the state record + a comparison at consumption points. No consensus store needed on one VM — a file or SQLite row *is* the serialization point, which is exactly the Postgres-row lease pattern from matthewswong.com shrunk to one machine.
- **Sketch:** `jobstate` record per job: `{current_epoch, holder_run_id, heartbeat_utc}`. Detector revive = increment epoch, mint new run_id, launch. Old run, if it wakes, writes artifacts stamped with the old epoch; the stage-gate checks `artifact.epoch == jobstate.current_epoch` and refuses stale work.

---

## 3. Checkpoint / resume discipline for long batch jobs

### 3.1 Write-ahead progress logs (WAL thinking)

**Mechanism.** The WAL rule: *"Before you change the real data, write what you are about to do to an append-only log, and make sure that log is safely on disk."* The log becomes the source of truth; the data files are a rebuildable cache of it. Appends have a crash property in-place edits lack: a crash can only tear the **last** record, everything before it is intact, and a per-record checksum identifies the torn tail so recovery can truncate exactly there. Checkpoints bound recovery: periodically record "everything before position X is fully applied," so resume replays only from X. (Sources: dev.to/hajirufai, "I Built a Write-Ahead Log in Pure Python…"; depends.fyi, *Storage engines*, ch. 3.)

**Transfer:** WuBu's progress tracking leans on mtimes and summary state files — an mtime says "something changed recently" but not *what* or *how much*, and a rewritten state file is an in-place edit (Z9's natural habitat). The WAL shape for a batch job is: an append-only `progress.jsonl` where each completed unit appends `{unit_id, done, result_hash}` — never edited, only appended; the "current position" is *derived* by reading it, so there is no separate state file to tear or to disagree with the log. Resume = read the log, skip done units. A torn final line (bad JSON/checksum) is truncated, costing at most the last unit — which is then redone under its idempotency key.

- **Kills:** Z9, Z2, Z4. **Cost:** trivial — a file-format choice. **Sketch:** replace per-job "progress = newest mtime" inference with "progress = last valid line of progress.jsonl"; kickstands read the log's tail, not the directory's mtimes.

### 3.2 fsync and the atomic-rename contract — what "on disk" actually means

**Mechanism.** A successful `write()` is not durable: bytes sit in the process buffer, then the OS page cache, and survive a power cut/reboot only after `fsync`/`fdatasync`. And rename-atomicity has a fine print most implementations miss: the durable sequence for replacing a file is *write temp → fsync temp → rename → **fsync the containing directory***; skipping the directory fsync means the rename itself can be lost in a crash even though the file's bytes were synced. (Sources: dev.to/hajirufai WAL article — "fsync is the whole point… that `os.fsync` line is the single most important line in this entire article"; depends.fyi ch. 3.3, including the 2018 "fsyncgate" lesson that durability claims deserve paranoia.)

**Judgement:** WuBu already does temp+verify+atomic-rename for load-bearing JSON — this study confirms the shape and names the two likely gaps: (1) no fsync before rename (the temp file's bytes may be page-cache-only when the rename lands, so a reboot can leave a renamed-but-empty/partial file that *passes* a naive existence check), and (2) no directory fsync after rename. On a VM that reboots *frequently*, these are not pedantic gaps; they are the difference between Z9 being impossible and merely rare. Cost of closing them: three lines in the shared write helper. This is the cheapest correctness upgrade in the entire report.

- **Kills:** Z9 (properly, not approximately), Z2's state-loss tail.
- **Cost:** negligible. **Sketch:** one canonical `atomic_write(path, bytes)` helper — temp in same directory, write, flush, `os.fsync`, `os.replace`, open dir + `os.fsync` — used by every state/journal/watermark writer; ban hand-rolled variants.

### 3.3 Monotonic progress counters vs mtime proxies

**Mechanism (synthesis of §1 + §3.1):** every durable-execution engine measures progress as a **position in a journal** — a count of completed steps — never as a timestamp. Timestamps lie in both directions: clock skew and touch-without-progress make mtimes overstate progress; a fast batch of completions inside one mtime tick understates it; and "file changed 3 minutes ago" cannot distinguish "90% done" from "10% done." A monotonic counter (units completed / total units, last unit id) is unambiguous, comparable across reboots, and directly yields the two numbers every watcher actually wants: *how far* and *is the counter still increasing*.

**Judgement:** WuBu's kickstands are built substantially on mtime inference because that's what the current artifacts expose. The fix is on the producer side: every long job maintains, in its journal (§3.1), a heartbeat line of the form `{beat_utc, done: k, total: n, current_unit}` appended at each unit completion (and at least every ~60 s during long units). Watchers then test `done` increasing between checks — a true progress signal — instead of "some file changed." This also fixes a subtle Z7 blind spot: a wedged process that keeps touching a file (log rotation, retry loop rewriting the same state) looks alive to mtime checks and dead to counter checks. Counters are the truth; mtimes are a rumour.

- **Kills:** Z7 detection, Z4 ambiguity, false-alive and false-dead watcher verdicts.
- **Cost:** low — producer-side discipline in job scripts; watchers get simpler.

### 3.4 Two-phase side effects and idempotency keys — exactly-once *effect* from at-least-once *attempts*

**Mechanism.** Exactly-once delivery over an unreliable channel is impossible (Two Generals / FLP): a sender that hears no ack cannot distinguish "lost message" from "lost ack," so it must risk duplicates or risk loss. What production systems build instead: **at-least-once delivery + idempotent processing = effectively-once.** The canonical form is Stripe's **idempotency key**: the client generates one key per *logical operation* (not per attempt) and sends it with every retry; the server stores `(key, request fingerprint, response)` and replays the stored response on a retry instead of re-executing; a retry arriving with the same key but a *different* payload is an error, not a new operation. Keys are retained (Stripe: ≥24 h). Brandur Leach's Stripe write-up adds the mid-operation half: group local writes into transactions with a marker after each phase, and treat every call to another system as a boundary that must carry its own idempotency key — so a crash *between* phases resumes from the last marker without repeating the un-undoable step. (Sources: hld.handbook.academy, "Idempotency and Exactly-Once: The Honest Truth"; dev.to/devopsdaily, "How Stripe Avoids Double-Charging Anyone" — combining Stripe's docs with Leach's Rocket Rides design; liziu.com/microservices/idempotency.)

**Transfer to WuBu:** any step whose side effect leaves the VM or is expensive/irreversible — uploads to HF/GitHub, platform posts, video generation calls — should be invoked under a key of the form `job:unit:content-hash`, recorded in the journal *before* the call (`intent` line: two-phase — phase 1 write intent+key, phase 2 do the call, phase 3 write outcome). On resume, an intent with no outcome is the dangerous residue: the job reconciles by *asking the target* (does this object/post already exist under this key/name?) rather than blindly re-firing. Where the target supports idempotency natively, pass the key through; where it doesn't, the deterministic naming *is* the key (an upload to a content-addressed path is naturally idempotent; a post to a platform is not, and needs the reconcile-by-lookup step). This is also the formal version of WuBu's existing dedupe state files — the upgrade is moving the key from the *watcher's* dedupe file (checked after the fact) into the *operation itself* (checked before the effect).

- **Kills:** Z8's external half, Z4's "did it happen?" ambiguity, duplicate posts/uploads on any retry.
- **Cost:** low-medium per integration point; the journal intent/outcome lines are the same write as §3.1.

---

## 4. Lost-report / lost-wakeup patterns

### 4.1 The transactional outbox — the report is written with the work, not after it

**Mechanism.** The dual-write problem: a service updates its data and then sends a message; a crash between the two loses the message (or, reversed, sends a message for a change that rolled back). The outbox pattern makes them atomic: the outgoing event is written into an **outbox table in the same transaction as the business change**; a separate relay process later reads committed outbox rows and publishes them, retrying until acknowledged. Guarantees: **at-least-once** delivery of everything committed — "never zero, but potentially more than one," because a relay can crash after publishing but before marking the row sent, and will republish on restart. The complement is the **inbox** on the consumer side: the consumer records the event's unique ID in the same transaction as its own side effect (`INSERT … ON CONFLICT DO NOTHING` — 0 rows inserted = duplicate, skip), which converts at-least-once delivery into effectively-once processing. The event's ID is minted by the producer at write time and travels with the message for its whole life. (Sources: Chris Richardson's pattern as documented at university.kurz.fyi, "The Transactional Outbox Pattern"; alekseialeinikov.com, "Outbox Pattern: How the Transactional Outbox Works"; zylos.ai research, "Transactional Outbox Pattern.")

**Transfer — this is the direct cure for Z5 (lost report), WuBu's most characteristic zombie.** The current shape is: coordinator does work → coordinator sends report → report rides a channel that can lose it. The outbox shape inverts the responsibility: **the completion record is a file written as part of the work itself** (in the same breath as the deliverable — ideally the deliverable's own directory), and delivery of the *news* becomes a separate, retryable, idempotent relay problem:
- Producer side: when a coordinator finishes, it writes `COMPLETION.json` (job id, run epoch §2.4, deliverable paths+hashes, verdict summary) into the project directory, via the §3.2 atomic write, *before* attempting any report. The report message, if sent at all, is just a pointer: "completion record exists at X."
- Relay side: a dumb periodic scanner (systemd timer or cron, §2.3) diffs "completion records on disk" against "completion records the parent has consumed" (the parent's own inbox file of consumed record IDs). Anything unconsumed is (re-)surfaced. A lost report now self-heals on the next scan instead of being discovered by accident — this is exactly WuBu's coordinator-report-watch, but with the record producer-guaranteed instead of inferred from an agent list.
- Consumer side (inbox): the parent records consumed completion IDs durably; a re-surfaced record whose ID is already consumed is dropped silently. Duplicates become harmless by construction, so the relay can be aggressive.

- **Kills:** Z5 outright; also Z6's reporting half (a dispatch that produced no completion record and no run record is visibly *absent*, not ambiguously silent).
- **Cost:** low. One file convention + one scanner + one consumed-IDs file. All pieces exist in embryo (report-watch, dedupe files); this makes them a protocol instead of a patrol.

### 4.2 Disk-first completion records — "the disk is the truth," formalized

WuBu's standing doctrine is already this pattern; the literature gives it its precise form and its two rules:
1. **The record is written by the worker, at the work site, before any notification.** (Outbox, §4.1; DBOS's workflow-outcome row, §1.2; the Ankita task record, §1.5 — "The record is the source of truth about what happened, not the conversation transcript, which can be trimmed, compacted, or lost." That sentence should be stencilled on every coordinator brief: the *transcript/report channel* is a cache; the disk record is the truth.)
2. **Absence of a record is itself a signal with a deadline.** A run is a row/file created at *start* (status `running`, heartbeat §3.3), transitioned to `done`/`failed` at end. A run record stuck in `running` with a stale heartbeat past its deadline is a detected zombie by definition — no inference from PIDs or mtimes required. This is Temporal's activity-heartbeat timeout and DBOS's `workflow_status` table, reduced to files.

### 4.3 The phantom-dispatch test (Z6)

Z6 — a revive that returns `out_of_credits` and never executes — survives because dispatch success is judged by the *dispatch call's* response. Every system above judges execution by **the journal**: a run that executed has a start record written by the run itself. Transfer rule: **a revive is not counted as executed until the revived run's own start record appears on disk** (within a short window); until then it remains "dispatched-unconfirmed," does not consume the revive cap, and is re-dispatched. This formalizes WuBu's existing out_of_credits decrement rule into a positive-evidence rule that also catches silent non-execution from *any* cause, not just the known error string.

### 4.4 Wakeup reliability

Lost wakeups (a timer/event that should have started work but didn't) are the mirror of lost reports, and the durable-execution answer is uniform: **wakeups are stored, not held** — DBOS stores a workflow's wakeup time in the database so it "sleeps through any interruption or restart, then always resumes on schedule." On this VM the stored-wakeup mechanisms that survive are systemd timers (persistent, `Persistent=true` catches up missed runs after downtime) and cron. Any scheduling state held only in an agent's memory or in the runtime's job store is a Z2/Z6 candidate; anything time-critical that currently depends on the agent remembering to re-fire should be re-expressed as a systemd timer with `Persistent=true` or a cron line plus a disk due-date the scanner (§4.1) checks.

---

## 5. Pattern × zombie matrix

| Pattern | Z1 | Z2 | Z3 | Z4 | Z5 | Z6 | Z7 | Z8 | Z9 | Infra cost |
|---|---|---|---|---|---|---|---|---|---|---|
| Journal + skip-on-resume (§1.1/1.2) | | ● | ● | ● | ◐ | | | ◐ | ◐ | none (files/SQLite) |
| fsync + dir-fsync atomic write (§3.2) | | ● | | | | | | | ● | none |
| Append-only progress log + counters (§3.1/3.3) | | ● | | ● | | | ● | | ● | none |
| Outbox completion records + relay/inbox (§4.1) | | | | | ● | ◐ | | | | none |
| Run start-records + phantom-dispatch test (§4.2/4.3) | | | ● | | ● | ● | | | | none |
| systemd WatchdogSec + OnFailure (§2.2) | ● | | ● | | | | ● | | | none |
| OTP taxonomy + intensity/escalation (§2.1) | ● | | ● | | | ◐ | ● | | | none |
| Fencing epochs (§2.4) | | | ● | | | | | ● | | low |
| Idempotency keys + intent/outcome (§3.4) | | | | ● | | | | ● | | low |
| Demote watchers to systemd timers/scripts (§2.3) | ● | ● | ● | | | ● | | | | medium, incremental |
| Full engine adoption (Temporal/Restate/DBOS-server) | ◐ | ● | | ● | ● | | | ◐ | | **high — not recommended** |

● = kills/prevents · ◐ = mitigates

---

## 6. RANKED ADOPTION LIST

*For the parent agent turning this into fixes. Ordered by leverage: zombie classes killed × breadth of jobs covered ÷ cost. Items 1–5 are pure discipline/file-format changes requiring no new software; do them first.*

1. **Outbox completion records for every coordinator job.** On completion, the worker writes `COMPLETION.json` (job id, run epoch, deliverable paths + hashes, summary) into the project directory via atomic write, *before* reporting. A dumb scanner diffs completion records vs the parent's consumed-IDs file and re-surfaces anything unconsumed. Kills **Z5**, the signature zombie. (§4.1)
2. **Run start-records + the phantom-dispatch rule.** Every run writes its own start record (run id, epoch, heartbeat) as its first action; a revive counts as executed only when the revived run's start record appears, and doesn't consume the revive cap until then. Kills **Z6** for all causes, not just `out_of_credits`; gives **Z3** a clean test. (§4.2/4.3)
3. **Fix the atomic-write helper: fsync the temp file before rename, fsync the directory after.** WuBu's temp+verify+rename is one step from correct; on a frequently-rebooting VM the missing fsyncs are the whole ballgame for state files. Kills **Z9**, hardens everything that stores state. (§3.2)
4. **Append-only per-job journal with step keys; resume = re-run and skip.** `journal.jsonl`: one line per completed step, keyed by logical step identity; job entry checks the journal and skips done steps. Replaces restart-from-zero and mtime archaeology. Kills **Z2/Z4**, feeds 1–3. (§1.1/1.2/3.1)
5. **Progress counters in heartbeats, not mtimes.** Producers append `{done: k, total: n, current_unit}` beats; watchers test "counter increasing," not "file touched." Kills false-alive **Z7** verdicts and most watcher ambiguity. (§3.3)
6. **systemd WatchdogSec on every daemon + long `systemd-run` job, with `OnFailure=` escalation units.** The supervisor kills hung-but-alive processes itself within one watchdog interval, and exhausted units write an escalation marker instead of failing in silence. Kills **Z7**, most daemon-class **Z1/Z3**. (§2.2)
7. **Declare a restart class per job (permanent / transient / temporary) + cap-with-escalation.** OTP's child-spec taxonomy written into each job's state record; revive detectors read the declaration instead of re-deriving it; cap-trip writes one `ESCALATED` marker and stops. Kills revive-loop meta-zombies, sharpens **Z1/Z3** handling. (§2.1)
8. **Fencing epochs on revive.** Each takeover increments the job's epoch in its state record; artifacts are stamped with their run's epoch; consumers/stage-gates reject stale-epoch work. Makes revives safe even when the "is it dead?" check races a paused original. Kills **Z8**. (§2.4)
9. **Idempotency keys + intent/outcome lines for external side effects.** Uploads, posts, and generation calls run under `job:unit:content-hash` keys, with intent written to the journal before the call and reconcile-by-lookup on resume. Kills the external half of **Z8** and **Z4**'s ambiguity. (§3.4)
10. **Demote mechanical nags from cron-agent jobs to systemd timers + tiny scripts.** Every check that is a dumb mechanical test leaves the LLM layer; agent nags only read marker files and judge the residue. Kills the watcher-layer zombies (**Z3/Z6** in the nag ladder itself). Incremental, one nag at a time. (§2.3)
11. **(Optional, later) Per-job-family SQLite state DB in the DBOS shape** — `runs` + `steps` tables in one file per goal, replacing scattered state JSON once items 1–4 have proven the conventions in files. Only if file-juggling becomes the bottleneck. (§1.2)
12. **Do NOT adopt a durable-execution server** (Temporal cluster, Restate, Inngest/Hatchet hosted). Their transferable content is items 1–9 above; the servers themselves add a daemon to babysit on a VM whose core problem is daemons dying, and LLM-driven work can't use replay-of-decisions anyway. Restate's single-binary shape is the only one even *eligible* here, and it still fails the cost test. (§1.3/1.4)

---

## Sources consulted

- Temporal (event history, replay, activity heartbeats, idempotency): sparkles.petar-kirov.dev/research/algebraic-effects/durable-execution/temporal; techfabric.com/blog/the-imperative-of-durable-execution-in-app-dev-unveiling-temporals-framework; systemdesigner.net/technology/temporal; thesystemround.com/learn/technologies/temporal
- DBOS (step checkpointing in Postgres, durable queues/sleep): sparkles.petar-kirov.dev/research/algebraic-effects/durable-execution/dbos; pypi.org/project/dbos; pydantic.dev/docs/ai/capabilities/durable_execution/dbos; Skiadopoulos et al., *DBOS: A DBMS-oriented Operating System*, PVLDB 2022 (as cited therein)
- Restate / Inngest / Hatchet comparisons: cloudrps.com/blog/durable-execution-restate-dbos-hatchet-beyond-temporal; dev.to/andriiboyko/restates-single-binary-vs-temporals-cluster-when-the-lighter-engine-wins-3635; varcore.dev, "Durable Execution in 2026: Temporal, Restate and DBOS Compared"; bitsinfra.com/blog/durable-execution-at-the-speed-of-the-disk (matched-durability journaling benchmark)
- Agent-workload checkpointing existence proof: dev.to/krish_verma_77e28d3fd63ca, "How I built resume for my desktop AI companion: 2 attempts, 1 blocked write, and 0 repeated effects"
- Erlang/OTP supervision (strategies, restart intensity, child restart types): erlang.org supervisor documentation (www2.erlang.org/documentation/doc-12.0/lib/stdlib-3.15/doc/html/supervisor.html); vectree.io, "Design patterns of Erlang OTP Supervision Trees and GenServers"; cosmiclearn.com/elixir/supervisor.php
- systemd watchdog (WatchdogSec, sd_notify, StartLimit, OnFailure): oneuptime.com/blog/post/2026-03-02-configure-systemd-restartsec-watchdogsec-ubuntu/view; mustafaerbay.com.tr/en/blog/tutorials/systemd-watchdog-ile-servis-kendini-iyilestirme; n0jcg.com/blog/self-healing-roc-services-watchdogs-health-checks-safe-recovery; perlegeek.de/blog-en/perl-tips/2017-systemd-supervised-daemon-perl.html
- Supervision suites (daemontools/runit/s6 design criteria): skarnet.org/software/s6/why.html; mail-archive.com/supervision@list.skarnet.org/msg00761.html; deepwiki.com/meta-layer/meta-sysinit (Service Supervision Loop; Supervision Backends)
- Leases & fencing tokens (Kleppmann): gyanbyte.com/crash-courses/distributed-systems-in-practice/08-distributed-locks-fencing; umatechnology.org/distributed-locking-in-practice-guarantees-failure-scenarios-and-better-alternatives; matthewswong.com/en/blog/leader-election-distributed-systems
- WAL, fsync, checkpoints: dev.to/hajirufai/i-built-a-write-ahead-log-in-pure-python-and-finally-understood-how-databases-survive-crashes-3mp8; depends.fyi/chapters/3 (Storage engines: WAL, fsync, fsyncgate)
- Transactional outbox & inbox dedupe (Richardson): university.kurz.fyi/system-design/system-design-concepts/outbox-pattern; alekseialeinikov.com/en/blog/topics/architecture/transactional-outbox-pattern; zylos.ai/research/2026-06-05-transactional-outbox-pattern-microservices
- Idempotency keys (Stripe pattern; effectively-once): hld.handbook.academy/curriculum/distributed-systems-theory/idempotency-exactly-once; dev.to/devopsdaily/how-stripe-avoids-double-charging-anyone-2me1 (Stripe docs + Brandur Leach's Rocket Rides design); liziu.com/microservices/idempotency
