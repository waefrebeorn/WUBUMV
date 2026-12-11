# Lane E — Durable Execution & Why the Shackles Exist

Research date: 2026-11-27. Lane assignment: how the outside world builds agents and
long-running work that **survives its runtime being killed**, and why agent runtimes
bound ("shackle") their agents in the first place.

Our situation, for reference: a personal AI agent on a small VM. Backgrounded
processes are reaped after ~10–20 min. Deployments reset the config directory
(systemd units wiped from /etc). LLM access can be token-stopped for days. The
agent scheduler coalesces missed runs instead of catching them up. Current
countermeasures are hand-rolled: file-mtime heartbeats, a token-free stdlib
detector (`check_beats.py`), systemd timers/units, checkpoint disciplines,
resume-from-disk coordinator briefs. The user calls the kill mechanisms "the
blade" and the limits "shackles/collars".

**Method note:** everything below is from public sources, cited inline. Where a
claim rests on a single secondary source, it is flagged as such.

---

## 1. Durable execution systems

### 1.1 The core idea

Every durable-execution system is the same invention wearing different clothes:

1. **The program's progress is not allowed to live only in the process.**
   Every meaningful step's *result* is written to a durable store (a server-side
   event history, a journal, or database rows) before the program moves on.
2. **Execution is a logical thing that spans many physical processes.**
   When the worker dies, a new process *replays*: it re-runs the program from
   the top, but each already-recorded step returns its stored result instead of
   re-executing. Execution continues from the first unrecorded step.
3. **The price is a determinism contract.** Because the program is re-run,
   orchestration code must produce the same step sequence every time; all
   non-determinism (network calls, clocks, randomness, LLM calls) must be
   pushed inside named "steps/activities" whose results get journaled.
4. **Retries become safe by default**, because replay + journaled results mean
   a retry never repeats a completed side effect — provided each step is
   idempotent or its result is memoized (see §3.3).

Temporal's own summary, via the workshop write-up: durable execution "doesn't
prevent crashes — it makes them inconsequential" — the same logical execution
can start in one process and finish in another, on another machine.

Sources:
- https://www.techfabric.com/blog/the-imperative-of-durable-execution-in-app-dev-unveiling-temporals-framework
- https://community.hpe.com/t5/software-general/temporal-building-long-running-systems/td-p/7272273
- https://foojay.io/today/this-cant-possibly-work-what-i-learned-at-a-temporal-io-workshop-on-durable-execution/

### 1.2 The systems, one by one

#### Temporal (the reference design)
- **Mechanism:** Workflows (deterministic orchestration) + Activities
  (side-effecting steps). The Temporal Service stores a per-workflow **Event
  History**; workers poll task queues, execute code, and report results back.
  A worker never holds the only copy of progress. On recovery, a worker replays
  the history through the workflow function; completed activity calls return
  their recorded values and are skipped.
- **Guarantees:** a workflow runs to completion (or fails the way you chose)
  across crashes, deploys, and machine loss; durable timers let a workflow
  sleep 30 days and wake on a different machine; workflow ID doubles as the
  deduplication key (starting the same ID twice returns a handle to the
  existing run). Activities retry by default with exponential backoff,
  effectively forever unless capped.
- **Long activities heartbeat**, and heartbeat payloads can carry progress —
  a retried activity can resume mid-step instead of restarting.
- **Cost to adopt:** a separate service to run (self-hosted, MIT-licensed, needs
  Postgres/MySQL/Cassandra) or paid Temporal Cloud; SDK discipline
  (determinism rules) throughout workflow code; a real operational footprint
  for a one-VM personal agent. **Verdict for us: steal the patterns, not the
  platform.**
- Sources: the three Temporal links in §1.1.

#### Restate (journal + push model, built for serverless and agents)
- **Mechanism:** a single-binary Rust server sits in front of your services
  like a stateful proxy. Handlers are made durable by a **journal**: every
  step (service call, state update, timer, side effect) and its result is
  recorded; on failure the journal is replayed, completed steps are skipped,
  execution resumes at the failure point. Exactly-once per invocation ID,
  no external queue needed.
- **Agent-specific:** Restate explicitly markets durable execution *for AI
  agents*: LLM calls and tool calls are journaled steps, so a crashed agent
  recovers recorded results instead of re-paying/re-doing them. Human approval
  is a **durable promise**: the function suspends (consuming no compute while
  waiting, even on FaaS), the server persists its state, and approval —
  minutes or *weeks* later, across restarts and redeploys — re-invokes the
  function, which replays to the resolved promise and continues.
- **Cost to adopt:** open-source server (single binary — the lightest of the
  "real" engines), SDK wrapping of side effects (`ctx.run`), version-pinning
  care: a suspended execution must resume on a compatible code version.
  Still a new always-on service on our VM, and its durability doesn't help
  when the *LLM itself* is token-stopped — it would faithfully resume into
  the same wall. **Steal: the durable-promise pattern for approvals (§3.6).**
- Sources:
  - https://docs.restate.dev/foundations/key-concepts
  - https://restate.dev/blog/resilient-serverless-agents

#### DBOS (durable execution as a library + Postgres)
- **Mechanism:** no separate orchestrator at all. You annotate functions as
  `@workflow` / `@step`; the library checkpoints each step's output into
  Postgres (essentially two tables: workflow status + step outputs). On
  restart, workflows automatically resume from the last completed step.
  Queues are also Postgres (a `FOR UPDATE SKIP LOCKED` table-as-queue).
  Durable sleep stores its wake-up time in the DB, so a workflow sleeps
  *through* interruptions and still wakes on schedule. Workflows are rows,
  so you can query, pause, resume, or fork them from a chosen step with
  ordinary SQL/scripts.
- **Cost to adopt:** a Postgres dependency and a library import — by far the
  lowest infra cost of the group; open source. The conceptual transplant is
  even cheaper: **our SQLite/JSON state files are already a poor man's
  version of DBOS's two tables.** The lesson is that "workflow state as
  queryable rows, step outputs journaled" needs no platform — a disciplined
  table/file layout gets most of it.
- Source: https://pypi.org/project/dbos/2.16.0a8/

#### Inngest (step memoization, event-driven)
- **Mechanism:** your function is a stateless HTTP endpoint (or persistent
  `connect()` worker). The Inngest server invokes it once per step, shipping
  the memoized results of all finished steps in the request; `step.run()`
  returns the stored result instead of re-executing. Steps are matched by a
  hash of the developer-supplied step ID (not by position, as in Temporal).
  Primitives: `step.run`, `step.sleep`, `step.waitForEvent`, `step.invoke`,
  plus retries (default 4 retries / 5 attempts, exponential backoff),
  concurrency keys, rate limiting, debouncing.
- **Cost to adopt:** the server is open-source and self-hostable, but the
  product's centre of gravity is the paid cloud; self-hosting means running
  another stateful service. **Steal: named steps with memoized results —
  the step ID as the unit of "never do this twice."**
- Sources:
  - https://trigger.dev/vs/inngest
  - https://www.inngest.com/blog/inngest-python-sdk-durable-background-jobs-for-fastapi-flask-and-django

#### LangGraph persistence (checkpointing for agent graphs specifically)
- **Mechanism:** a **checkpointer** saves a snapshot of graph state at every
  super-step, keyed by `thread_id`. This one mechanism powers four features:
  conversational memory, human-in-the-loop (inspect/interrupt/approve),
  time-travel debugging/forking, and fault tolerance — if nodes fail, restart
  the graph from the last successful super-step; **pending writes** from
  sibling nodes that *did* succeed at that super-step are preserved, so they
  are not re-run. `interrupt()` pauses a node and persists state; a later
  `Command(resume=...)` continues the same thread — including after a full
  process replacement. Checkpointers: in-memory (dies with the process —
  explicitly a dev tool), SQLite, Postgres.
- **Why it matters to us:** LangGraph is proof that the agent world converged
  on the same answer as the workflow world, at agent granularity: **the
  thread/checkpoint is the unit of survival, and "resume" is a first-class
  operation, not a recovery procedure.** Our coordinator COMPLETION.json +
  resume-from-disk briefs are a manual, prose version of exactly this.
- Sources:
  - https://docs.langchain.com/oss/javascript/langgraph/checkpointers
  - https://docs.langchain.com/oss/python/langgraph/functional-api

### 1.3 Pattern extraction — what to steal without adopting anything

| Pattern (origin) | What it buys | Hand-rolled version for stdlib + systemd |
|---|---|---|
| **Journal of step results** (Temporal, Restate) | Resume skips finished work; nothing is paid for or sent twice | An append-only per-run JSONL/step-ledger: `step_id → {input_hash, result, ts}` written *before* advancing. Resume = read ledger, skip recorded steps. (Our take ledgers already do this for video takes; generalise the shape.) |
| **Named steps with memoized results** (Inngest) | Retries are safe by construction | Give every side-effecting step a stable name/ID derived from its inputs; check the ledger for that ID before executing. |
| **Checkpoint at every transition** (LangGraph, DBOS) | Crash loses at most one step | Checkpoint after each *meaningful transition*, not on a timer and not mid-step (see §3.1). |
| **Durable sleep / durable timer** (Temporal, DBOS) | Waiting survives death; no process held hostage by a sleep | Never `sleep` in-process for anything that matters: write `wake_at` to the state file and let the systemd timer / next scheduled run notice it is due. (Our 30-min generation probe already approximates this.) |
| **Durable promise for approvals** (Restate) | Human waits of hours–days cost no process and survive restarts | An `awaiting_approval` record in the run's state file (what, asked-when, approval ID); any later session/run resolves it and continues. Approval state must live on disk, never in a live process's memory. |
| **Workflow ID as dedupe key** (Temporal) | Double-starts collapse into one run | One canonical run-ID per logical job; launchers check "is this ID already live/done?" before starting (our one-writer rule, generalised). |
| **Heartbeat-with-progress** (Temporal activities) | A supervisor can tell *stuck* from *slow*, and a retry resumes mid-step | Long steps periodically update `progress` inside their heartbeat file (e.g. items done/total), not just a bare timestamp. `check_beats.py` can then flag "alive but not progressing" — the failure our mtime-only beats can't see (the 2026-11-13 runaway-encode lesson: a growing file proved writing, not progress). |
| **Saga / compensation** (see §3.4) | Partial work can be *undone* cleanly, not just abandoned | For each outward step, record its compensating action at the moment the step commits. |
| **Determinism at the seams** (all) | Replay/resume is predictable | Keep the *plan* (ordered step list) fixed at run start and journal deviations; a resumer follows the recorded plan, not a freshly re-derived one. |


---

## 2. Why agent runtimes shackle agents

The shackles are not malice and not (mostly) incompetence. Surveying the
published reasoning across Anthropic, OpenAI's SDK design, and practitioner
write-ups, five distinct motives recur — and it helps to know which motive a
given collar serves, because each has a different legitimate workaround:
route around cost shackles with cheaper paths, around safety shackles with
approval, and around bug-containment shackles by not being the bug.

### 2.1 The five motives

1. **Runaway cost.** An agent is a `while` loop that calls a model; every turn
   re-sends a growing context, so cost grows roughly with the *square* of the
   step count, and a loop that never terminates spends without bound. Hence
   step ceilings, per-run budgets, and — critically — a spend limit enforced
   *outside* the agent (at the API key/gateway), because every in-process
   guard shares the agent's own bugs. Practitioner consensus: "the last two
   layers are enforced by something the agent cannot edit, which is why they
   have to exist even when the others are well built." Our token stop is this
   motive, applied at fleet level.
2. **Blast radius of irreversible actions.** Agents "can act continuously and
   can be confidently wrong." Anthropic's production write-up (the CI-agent
   case study) is blunt: a cleanup agent hit a pipeline stage that evaluated
   to empty, a filter dropped out, a selector matched *everything* — correct
   intent, valid credential, near-disaster. Their answer is **budgeted
   permissions**: distinguish operations by how costly their failure is to
   correct; rate-limit every write per resource kind/namespace with budgets
   that replenish over time; put hard-to-reverse or easy-to-miss actions
   behind human approval; give the agent its identity and audit trail from a
   proxy it doesn't control. "The system needs controls outside the model's
   own reasoning: the agent cannot be the sole source of its identity, audit
   history, or enforcement decisions."
3. **Keeping humans in control (the stated principle).** Anthropic's
   trustworthy-agents framework names five principles — humans in control,
   value alignment, secure interactions, transparency, privacy — and
   operationalises them as: a *harness* (instructions + guardrails) around the
   model, read-only-by-default permissions, approval before state-changing
   actions, stop/redirect at any time, and a visible plan/audit trail.
4. **Loop pathologies short of infinity.** A step cap alone misses the agent
   that takes 12 steps and makes no progress: same tool, same arguments, same
   result. So frameworks add (or practitioners bolt on) repeated-action
   detection (hash `(tool, args)`, abort on repeats), error-streak circuit
   breakers, and wall-clock deadlines — three independent axes (steps,
   tokens/dollars, time), "whichever hits first wins."
5. **Containment of a manipulable worker.** The model reads untrusted content
   (web pages, messages, files) that can try to redirect it; sandboxing,
   scoped credentials the agent can use but never see, and egress approval
   exist so a hijacked loop still can't reach far. (This is exactly the
   architecture Meta publishes for Muse — §2.3.)

Sources:
- https://www.anthropic.com/research/trustworthy-agents
- https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents
- https://www.zenml.io/llmops-database/budgeted-permissions-and-guardrails-for-production-agents
- https://dev.to/gabrielanhaia/agent-guardrails-loop-limits-cost-caps-and-human-approval-gates-56fn
- https://aniron.ai/blog/ai-agent-runaway-costs/
- https://www.rightshold.com/answers/how-to-stop-an-ai-agent-from-looping-forever-and-burning-tokens

### 2.2 What the major frameworks actually ship (survey, Nov 2026 sources)

| Framework | Step/turn limit | Budget limit | Notes |
|---|---|---|---|
| OpenAI Agents SDK | `max_turns`, **default 10**, raises `MaxTurnsExceeded` | none built-in | The conservative default is deliberate: stop early rather than surprise the bill. |
| Claude Agent SDK | `max_turns` — **no default limit** | `max_budget_usd` — no default; checked *after* each response, so overshoot ≈ one response | Anthropic leaves the collar off unless the developer fits it; the run result reports token usage + cost. |
| LangGraph | `recursion_limit` (25 in early versions; recent versions raised substantially — sources disagree by version, so treat the number as version-dependent) | via middleware | Hitting the limit raises `GraphRecursionError`. |

The pattern across all three: **the ceiling is expected to be set per task
shape** (chat agent ~8–12 turns, research ~20–30, coding ~100 with time/token
caps biting first), and hitting a ceiling is supposed to be a *structured,
expected outcome*, not a crash. That last point is a design lesson for us:
a shackle-hit should leave a resumable checkpoint and a named reason, which
is precisely what our token-stop handling learned the hard way.

### 2.3 Muse (Meta's agent — the one this agent runs on): what is actually public

**What reliable public sources establish** (Meta's launch post, 2026-09-08):

- Each Muse runs in its own **Muse Secure VM** — a dedicated cloud VM holding
  the agent, its browser, the user's data, and stored credentials, contained
  so no other agent can reach it.
- **A separate Sentinel agent runs on the same machine, kept apart from Muse
  at the system level. Nothing Muse does reaches the internet unless the
  Sentinel approves it, and it asks the person for permission when needed.**
  This is the published, product-level instance of motive 5 above — and of
  Anthropic's "controls outside the model's own reasoning."
- Muse **checks with the person before sensitive actions** like sending an
  email or making a purchase; users get a **complete audit trail** of
  everything it has done and plans to do; connections are per-app with
  user-chosen access levels (e.g. read mail vs. also send); credentials go
  into secure storage Muse can use but cannot see (including passwords typed
  into the browser).
- Muse "keeps working after people close the app, and comes back when
  something changes or when it needs approval" — i.e. long-running,
  approval-suspendable work is a designed product behaviour.
- A **Muse Confidential VM** (whole VM encrypted with a user-held key) was
  announced as coming later in 2026.
- Product-level usage bounding exists: a secondary wiki source reports the
  free tier carries a **weekly usage limit**, with paid tiers (Power,
  Maximum) adding capacity. (Single secondary source — treat as indicative,
  not as a spec.)

Source: https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/?trk=article-ssr-frontend-pulse_little-text-block
Secondary: https://primo.ai/w/index.php?title=Meta_AI&diff=next&oldid=51911

**What is NOT public — stated plainly:** I found **no reliable public source**
describing Muse's internal runtime limits: no published execution-time caps,
process-reaping policy, token-stop mechanics, scheduler/coalescing behaviour,
or supervisor design. Meta's public material is product- and
privacy-architecture-level (VM, Sentinel, approvals, audit). Anything more
specific about *this* runtime's shackles would be speculation about internals,
and this report does not speculate. The observable behaviour of our own VM
(reaper timings, /etc resets, token stops — all documented in our own
AGENTS.md from direct measurement) remains the only grounded evidence about
the blade as we experience it.

---

## 3. Long-running agent survival patterns (practitioner consensus)

### 3.1 Checkpoint at transitions, with atomic writes
The most-repeated rule in the practitioner literature: **persist state after
every meaningful transition** — after planning completes, after a worker's
result is accepted, after the next move is decided — and *not* mid-tool-call
(the inner loop's working state is not resumable; restart that step instead).
A checkpoint should contain: current phase, the plan + cursor, committed
results so far, the original request/context, and a monotonically increasing
version number to detect partial writes. Writes must be atomic
(write-temp-then-rename, or a single DB transaction) because "a half-written
checkpoint is worse than no checkpoint." Checkpoint granularity follows one
question: *how much work do you tolerate losing?* — for a 30-minute run,
per-step checkpointing is mandatory; for 30 seconds, overkill. Our
checkpoint-everything discipline and temp-verify-rename JSON rule are this
pattern already; the refinement worth stealing is **checkpoint at transitions
only, with a version counter in every checkpoint file**.
Source: https://www.build-agents.dev/tracks/orchestration-patterns/state-management/checkpointing

### 3.2 One owner per run: leases + fencing tokens
Production guidance for long-running agents adds the piece our system only
half has: each run has **a single owner via an expiring lease**; every
checkpoint write carries the lease's **fencing token** (a monotonic number),
and the store rejects writes from an older token. If the owner dies, the
lease expires, another process claims the run, loads the last checkpoint,
and continues — and a zombie owner that wakes up later *cannot* commit
progress over its successor. This is the formal version of our one-writer
rule + flock habits, and it names the exact failure we have actually hit
(duplicate supervisors/bots fighting over a nick and clobbering status.txt).
**Transplant:** any state file written by resumable workers gets an
`owner_epoch` field; a resumer increments the epoch in the checkpoint when
it claims the run; writers refuse to write with a stale epoch.
Source: https://controlplane.com/blog/post/run-long-running-ai-agents-production?utm_source=devto&utm_medium=syndication&utm_campaign=run-long-running-ai-agents-production

### 3.3 Idempotent side effects with stable keys
Exactly-once *delivery* is impossible; the industry's honest construction is
**at-least-once delivery + idempotent processing = effectively exactly-once
effects**. Stripe's canonical design: the client attaches a unique
idempotency key per logical operation; the server records the key with the
result; a retry with the same key replays the stored result instead of
re-executing. For effects that can't take a key (email, posts), record the
key *before* the call and check the provider for a prior effect on recovery,
or funnel sends through a single outbox writer. This is the difference
between "resume" and "resume and double-post": our pre-post platform checks
and ledger-first posting rules are this pattern in prose; the transplant is
to give **every outward action a recorded operation key checked before
firing**, the same way take fires already check the ledger.
Source: https://stripe.com/blog/idempotency

### 3.4 Sagas: when you can't undo a crash, undo the *effects*
A saga splits a multi-step operation into local steps that each commit for
real, each paired with a **compensating action** that semantically reverses
it (cancel the order, release the slot), run in reverse order when a later
step fails. AWS's framing is the useful decision rule: *platform* failure →
**forward recovery** (retry and continue); *application* failure (the world
said no) → **backward recovery** (compensate). Participants must be
idempotent; the orchestrator variant (a central coordinator that knows the
steps and the undos) fits us — our coordinators already are orchestrators.
**Transplant:** when a coordinator brief defines a multi-step outward
operation, each step records its compensation next to its checkpoint
("posted X → compensation: delete post X"), so a post-mortem cleanup is a
replay of recorded undos, not archaeology.
Source: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-patterns.html

### 3.5 The dumb supervisor / smart worker split (Erlang, 1986– )
The oldest and most battle-tested version of our kickstand architecture:
a **supervisor process whose only job is to start, monitor, and restart
children — it does no business logic and holds no application state.**
Workers are written to *fail fast* ("let it crash") rather than defensively
handle every error, because recovery is the supervisor's job. Three details
are directly transplantable:
- **Restart classes:** `permanent` (always restart), `transient` (restart
  only on abnormal exit), `temporary` (never restart). Not everything
  deserves a kickstand; classify each of our recurring jobs once.
- **Maximum restart intensity:** a supervisor allows at most *N restarts per
  period*; beyond that it **gives up and escalates** (dies itself, alerting
  *its* supervisor). This is the principled version of our revive caps
  (3/episode) and shock cooldowns — the point is that a restart loop is
  itself a failure state that must surface, not spin forever.
- **Supervision is a tree:** supervisors are supervised. Our detector →
  agent-layer shock-watch → heartbeat checklist → user is already a shallow
  tree; Erlang's lesson is to make the escalation path explicit at every
  level (who notices when *this* layer is the dead one — the question lane
  A/C address for the top of our tree).
Sources:
- https://www2.erlang.org/documentation/doc-10.0/doc/design_principles/sup_princ.html
- https://github.com/cloudstreet-dev/let-erlang-crash/blob/HEAD/chapters/17-supervisors.md

### 3.6 Design for the kill — and test the kill
Practitioner reports converge on treating death as a normal transition:
handle SIGTERM by finishing or checkpointing the current step inside the
termination grace period; **crash the agent on purpose during development**
(one author added a 20-line middleware that randomly breaks the next tool
call, purely to prove resume works); keep "stop" and "crash" on the same
code path — a stopped agent is just a clean crash with the same checkpoint.
Our daemon-restart hardening (checkpoint after every segment, idempotent
steps, resume-from-disk briefs) is this doctrine; the missing piece is
*deliberate* kill-testing of our own long runs (e.g. kill a coordinator
mid-assembly in a drill and time the revive-detector's recovery) instead of
learning from real deaths only.
Sources:
- https://aiwithghost.com/news/news-crash-stop-resume-how-i-made-my-ai-agent-survive-failure-with-code/
- https://controlplane.com/blog/post/run-long-running-ai-agents-production?utm_source=devto&utm_medium=syndication&utm_campaign=run-long-running-ai-agents-production

### 3.7 Presence in more than one place
The production guides are unanimous on the limit of single-host survival:
checkpointing survives *process* death, not *provider/host* death. The
standard answer is replicas/checkpoints in a store reachable from more than
one location, so an outage of the place (or the model provider) doesn't stop
the agent. Our version of this already exists in embryo: work pushed to
GitHub + media to the HF CDN under the persistence doctrine ("a Muse agent
can be zucced at any point — saving work out lets the projects live on").
The gap is that the *live run state* (not just finished work) has no
off-host copy; §4 prices that honestly.

---

## 4. Countermeasure catalogue — blade by blade

| Blade (as we experience it) | Industry's standard answer | Our current state | Gap / next step |
|---|---|---|---|
| **Process reaper** (backgrounded work killed ~10–20 min) | Don't fight for process longevity; make processes *disposable*: durable execution / per-step checkpointing, and run the long-lived parts under a real supervisor (systemd, supervision trees) that the reaper doesn't own | systemd services for the bridge + shock detector; checkpoint disciplines for coordinators; transient systemd units for long syncs | Mostly answered. Extend the step-ledger (§1.3) to all long jobs, not just MV assembly; add progress-bearing heartbeats so "alive but stuck" is detectable |
| **Config reset** (deployments wipe /etc, units vanish) | Desired-state reconciliation: a supervisor that *re-installs* missing units from a canonical copy held outside the blast radius, on a timer — configuration as code, drift corrected automatically (the GitOps/systemd-unit-from-repo pattern) | Canonical units live in ~/workspace; watchdog cron reinstalls when it notices; three manual recoveries so far | The reinstall trigger is still agent-noticed. A token-free drift check (detector compares installed units vs canonical, reinstalls on drift) closes it — same code-shock class as the Telegram fix |
| **Token stop** (LLM access cut for days) | Split the system by dependency: everything that must survive an LLM outage must not call an LLM. Durable *waiting* (durable sleep/promises): runs park in a persisted state and resume when the resource returns, instead of dying or spinning | Token-free detector + code shocks (Telegram); generation probe parks production correctly; runs resume from checkpoints after stops | Answered in architecture; keep auditing every new rescue path for hidden LLM dependency ("detection without token-free actuation is a diary") |
| **Scheduler coalescing** (missed runs silently dropped) | Never let the schedule be the only record of owed work: a **persistent owed-work ledger** (DBOS-style workflow rows / a queue table) that any later run drains; schedulers wake the drainer, the ledger is the truth. Catch-up semantics come from the ledger, not the cron | Partially: flags, watermarks and ledgers already carry most owed-work state (CDN watermark discipline is exactly this); some nags still infer owed work from schedules | Make it explicit per lane: every recurring job should be able to answer "what is owed?" from disk state alone, so a coalesced week is a backlog, not a loss. (This is the "strike for weeklies" defence.) |
| **Whole-host death** (VM gone; nothing local can notice) | An **external dead man's switch**: the host pings an outside monitor on a schedule; silence *is* the alarm (Healthchecks.io is the canonical tool; the pattern matters more than the tool, and it is buildable from any external scheduler + webhook). Plus off-host copies of state so a replacement host can resume | Finished work is pushed off-host (GitHub/HF); **no external observer watches the host itself** — a dead VM currently looks identical to a quiet day | The one genuinely uncovered blade. Cheapest honest fix: an outbound heartbeat ping to an external check (free tier) or a scheduled external job that alerts on absence. Any variant needs the user's say-so on the external service — flagged, not built |
| **LLM/provider outage** (model down ≠ token stop) | Multi-location / multi-provider presence; queue work durably and drain when the provider returns (§3.7) | Single provider by design; probe-and-park handles it | Accept: parking + durable owed-work is the proportionate answer at our scale |

---

## 5. Ranked top-5 pattern transplants

1. **The step-ledger everywhere** (Temporal/Restate/Inngest, §1.3).
   One standard append-only per-run ledger — `step_id → input hash, result,
   timestamp`, written before advancing — under every long job, not just MV
   assembly. This single shape is what makes resume mechanical instead of
   archaeological, and our take ledgers prove we can keep it. Highest leverage
   because every other pattern composes with it.
2. **Fencing tokens on resumable state** (§3.2). An `owner_epoch` in every
   checkpoint a worker can resume from; claiming a run increments it; stale
   writers are refused. Kills the duplicate-supervisor/zombie-writer failure
   class we have *already suffered*, in ~10 lines of stdlib.
3. **Idempotency keys for every outward action** (§3.3). A recorded operation
   key, checked before firing, for posts/messages/sends — generalising the
   ledger-first discipline our poster lanes already follow by hand, so a
   resumed run can never double-fire an effect whose acknowledgement it lost.
4. **Desired-state reconciliation for config** (§4, config-reset row).
   Extend the code-shock detector: canonical systemd units in ~/workspace are
   the desired state; the token-free detector diffs installed-vs-canonical
   every cycle and reinstalls on drift. Converts the thrice-suffered /etc
   wipe from an agent-noticed incident into a self-healing non-event.
5. **Progress-bearing heartbeats + restart-intensity escalation** (§1.3,
   §3.5). Heartbeats carry progress counters (done/total), so the detector
   can flag *stuck-but-alive* — the one failure our mtime beats structurally
   cannot see — and every shock/revive path gets an explicit Erlang-style
   intensity cap whose breach escalates to the user as a named failure state,
   instead of looping quietly forever.

**Explicitly not recommended:** adopting Temporal/Restate/Inngest as
platforms. Each is a fine system; each adds an always-on service (and, for
the clouds, a bill — NEVER PAYING rules the hosted tiers out regardless)
whose own survival on this VM would depend on the same systemd layer we
already run. The patterns above capture the guarantees that matter at our
scale in stdlib + files + systemd, which is the stack that has actually
survived the blade so far.

---

*End of Lane E. Companion lanes: A (external watchdogs), B (local
self-healing), C (supervision theory), D (fleet pattern research).*
