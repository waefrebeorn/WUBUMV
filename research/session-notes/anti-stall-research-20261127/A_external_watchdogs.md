# A — External Watchdogs: Dead-Man's-Switch Systems & Patterns

Research lane A of the anti-stall design wave, 2026-11-27.
User order: "online research systems to design for this disease — it will come back
shortly and strike for weeklies."

**Constraint honoured throughout: NEVER PAYING.** Only free tiers and self-hosted
options are recommended. Anything whose useful tier costs money is flagged
**OUT-OF-BOUNDS** and listed only so nobody rediscovers it later.

## The disease (failure modes this lane must answer)

| ID | Failure mode |
|---|---|
| F1 | Token stop collars ALL LLM-agent cron jobs at once, hours–days. Everything agent-run freezes together. |
| F2 | Runtime deployments wipe /etc mid-boot — systemd units vanish (heartbeat-shock timer wiped 3×). |
| F3 | Frequent VM reboots. |
| F4 | Actuation collar — the token-free detector can DETECT stalls, but most rescues still need an agent. |
| F5 | Weekly / long-interval jobs silently eaten by a long collar — no catch-up, no trace they were missed. |
| F6 | Whole-VM death — nothing on the box can notice or report it. Only an OUTSIDE observer can. |

Existing system (given, not re-researched): `check_beats.py` under a systemd timer
(2 min) watches file-mtime heartbeats and can run one token-free rescue itself
(a Telegram poll cycle). Everything in this note is about adding the layer that
lives **off the box**.

---

## 1. The pattern literature (why external, why silence-as-signal)

### 1.1 The dead man's switch / watchdog timer

The original pattern is hardware. A watchdog timer (WDT) is a counter driven by a
clock **independent of the thing it watches**; software must periodically "kick"
it, and if the kick doesn't arrive the watchdog forces a reset. Three design
lessons transfer directly to our fleet design:

- **Independent clock domain.** The STM32 IWDG runs off its own low-speed
  oscillator precisely so it keeps counting when the main clock fails — "the last
  thing standing when everything else has fallen." Once started it cannot be
  disabled by software. Translation: a watchdog that shares a power supply,
  scheduler, token budget, or filesystem with the watched system is decoration.
  Sources: https://www.embeddedsoft.net/watchdog-timer-design-for-reliable-embedded-systems/
  and https://blog.habsi.net/hardware-watchdog-timers-explained-how-kicking-windowed-timeouts-and-reset-reasons-recover-stuck-devices/
- **Windowed watchdogs catch the wrong kind of alive.** A plain timeout misses
  software that is stuck in a loop *that still kicks*. A windowed watchdog also
  faults a kick that arrives too early. Translation: a heartbeat that fires while
  the real work is dead (e.g. a shell loop pinging while the agent fleet is
  collared) must not count as health. The ping must be emitted by the work
  itself, at the end of a successful run — never by a wrapper that can't tell.
- **Question-and-answer watchdogs.** Some external supervisors send a challenge
  and require a computed answer, defeating a brain-dead kicker. Translation for
  us: the ping should carry proof of work (a run's exit status, a watermark
  value, a count) — Healthchecks supports exactly this via `/fail` and
  `/<exitcode>` ping suffixes (see §2).

### 1.2 Ping-based (passive) vs poll-based (active) monitoring

- **Poll-based** (UptimeRobot-style uptime checks, Uptime Kuma HTTP monitors):
  the watcher reaches in and probes. It can only see externally visible
  behaviour. A host can answer HTTP perfectly while its 2 AM backup cron has
  been silently dead for a week (crontab typo, wiped timer, full disk).
- **Ping-based / dead-man's-switch** (Healthchecks, Uptime Kuma Push monitors):
  the job reaches out and reports. Absence of the report is the alarm. This is
  the only model that catches *scheduled work that didn't happen*, which is
  exactly F1/F2/F5. The inversion is the point: "a monitoring system can't
  reliably monitor its own failure… the system responsible for detecting that
  your monitoring is down must not depend on the monitoring stack itself."
  Source: https://dev.to/irinobservability/a-dead-mans-switch-for-your-monitoring-stack-2335

**Our disease is overwhelmingly a ping-model disease.** Poll-based checks are a
complement (is the VM's network path alive at all), never the primary.

### 1.3 The Prometheus "Watchdog" pattern — an alert that always fires

Prometheus shops run an alert with an always-true expression (`vector(1)`)
named `Watchdog`. It fires constantly, on purpose, and is routed *away* from
humans to an **external heartbeat service**. While the whole monitoring pipeline
(Prometheus → Alertmanager → delivery) works, the external service keeps
receiving refreshes. Any break anywhere in the chain stops the refreshes, and
the external service alerts through a path that doesn't touch the dead stack.
This is the canonical production answer to "who watches the watcher," and it is
the shape our design should copy: one always-on signal whose only job is to
prove the pipeline is alive, watched from outside.
Sources: https://dev.to/irinobservability/a-dead-mans-switch-for-your-monitoring-stack-2335
and a worked homelab build (healthchecks.io + self-hosted ntfy + a Cloudflare
Worker probe as third leg): https://www.sirmysterion.com/posts/20261016-who-watches-the-watcher-alerting/

### 1.4 The independent failure domain principle, in real architectures

- **Fluncle's dead-man's-switch triad** (two production boxes, real README):
  each box pings its own external beacon; box A additionally cross-pings box B's
  public freshness endpoint and alerts *on transition only* (once when it flips
  stale, once on recovery — a state file suppresses repeats). Their own summary:
  the cross-ping and the beacon both catch a dead prober, but "the crucial gap
  only the external beacon service closes: if BOTH boxes are down, no on-box job
  can run." Three legs, three failure domains, no single point of failure.
  Source: https://github.com/mauricekleine/fluncle/blob/HEAD/apps/ssh/watchdog/README.md
- **The ntfy placement rule:** "if ntfy is your only way of getting alerts, it
  should not run only on the server it watches. A power cut, an ISP outage, a
  kernel panic… takes down the thing that failed and the thing that would tell
  you, in the same moment." Same-host alerting still earns its place for
  app-level failures; whole-host failures require something off-box that notices
  *silence*.
  Source: https://dev.to/john_182319291/should-ntfy-run-on-the-home-server-it-is-meant-to-warn-you-about-where-alerts-fail-and-how-to-2h86
- **Google SRE alerting philosophy** (the fatigue half of the design): pages
  must be urgent, important, actionable and real; alert on symptoms, not causes;
  a human can only react with urgency a few times a day before fatigue sets in,
  and noisy systems train operators to ignore the real page. Effective alerting
  = high signal, very low noise.
  Source: https://sre.google/sre-book/monitoring-distributed-systems/

### 1.5 Alert-fatigue controls that recur across every source

1. **Grace windows.** Never alert at the deadline; alert at deadline + grace
   sized to normal jitter (Healthchecks' Grace Time; Uptime Kuma's heartbeat
   interval set deliberately longer than the job cadence — e.g. daily job →
   26 h interval, weekly job → 8 days).
2. **Transition-only alerts.** Alert on the flip into down and on recovery, not
   on every check while down (Fluncle pattern; Healthchecks fires on the
   Down transition and on recovery).
3. **Start + success signals.** A `/start` ping separates "never started" from
   "started and hung" — two different diseases, two different responses.
4. **One always-firing signal, machine-routed.** The Watchdog heartbeat goes to
   a machine, never to a human channel; humans only hear its *absence*.

---

## 2. Healthchecks.io (hosted) — the reference dead-man's switch

**What it is.** A hosted ping-expectation service. Each monitored job gets a
unique ping URL (`https://hc-ping.com/<uuid>`); the job curls it on success
(optionally `/start` before, `/fail` or `/<exitcode>` on failure). Each check
has a schedule — Simple (period + grace), Cron expression (+ timezone), or
systemd OnCalendar — and a Grace Time. States: New → Up → Late (due, within
grace) → Down (grace elapsed → alerts fire via integrations: email, webhook,
Telegram, Slack, PagerDuty, SMS on paid tiers, etc.). Checks can be paused to
silence known-broken jobs. There is a REST API (per-project API keys) to list
checks, read ping history, and pause/resume — so an external actuator can also
*query* "which checks are down and since when."
Sources: https://healthchecks.io/docs/ (concepts, grace semantics, ping URL
formats) and pricing summaries at https://stacksfree.com/blog/healthchecks-free-tier-guide-2026/
and https://whichdevtool.com/tools/healthchecks-io/

**Cost.** Hobbyist tier is **$0: 20 checks, 100 log entries per check, full
integration set, no card.** That is the entire recommendation surface. (Business
$20/mo raises limits — **not needed, do not buy**.) Caveat on the free tier's
log cap: 100 entries cover ~2 years of a weekly job but only ~8 hours of a
5-minute job — fine for us: high-frequency checks don't need deep history, and
the Down *events* are what matter. The codebase is BSD-3 open source, so the
same system is self-hostable (see §3) if the hosted dependency is ever unwanted.

**Covers.** F1 (the collar stops pings → Down alerts fire from outside, through
channels that don't need our tokens — including a Telegram integration that
talks to the Telegram Bot API directly). F2 (a wiped systemd timer stops its
pings the same way). F3 (grace absorbs short reboots; a boot that never
completes goes Down). F5 — **this is its home turf**: a weekly job gets a cron-
schedule check; if the weeklies get eaten by a collar, the missed run becomes a
timestamped Down event in an external log. The silent miss becomes a recorded,
alerted miss — the trace F5 says we don't have. F6 (whole-VM death = total ping
silence = Down on every check, noticed entirely off-box).

**Cannot do.** It cannot *act* on the VM — it alerts, it doesn't rescue. It
can't distinguish "VM dead" from "VM's egress proxy dead" (both are silence;
arguably fine — both need a human/agent). Free tier caps at 20 checks, so the
fleet must choose its 20 most load-bearing schedules, or split by project.

**Transplant for us.**
- `check_beats.py`'s systemd run (token-free, every 2 min) ends with a success
  ping to a `wubu-detector-alive` check (period 5 min, grace 10 min). If the
  detector, its timer, systemd, or the whole VM dies, the user gets a Telegram
  alert from Healthchecks — a channel that has never touched this box.
- One check per load-bearing schedule: Telegram poller (already code-shocked
  locally; the external check is the second witness), Freeq bridge, CDN sync,
  and **one cron-expression check per weekly job** (the weekly wave the user
  says is coming). Each weekly check is created *when the weekly is created* —
  expectation-first: the check existing before the job ever runs means a weekly
  that never fires even once still goes Down on schedule.
- `/start` + `/fail` pings from the jobs themselves, so "never started"
  (collar/wipe) is distinguishable from "ran and failed" (a bug) in the alert.

---

## 3. Self-hosted Healthchecks / Uptime Kuma on a SECOND box

**What it is.** The same ping model, self-hosted on infrastructure in a
different failure domain. Uptime Kuma (MIT, free) has native **Push monitors**:
it issues a URL (`/api/push/<token>?status=up&msg=…`), waits, and flips the
monitor Down if the heartbeat doesn't arrive within the configured interval;
90+ notification providers including Telegram. Practical tuning from the field:
set the monitor interval *longer* than the job cadence (daily job → 26 h,
weekly → 8 days) and attach the notification to every monitor (a Kuma 1.x
gotcha: new monitors don't inherit notifications automatically — 15 silently
un-notified monitors in one real post-mortem).
Sources: https://www.marius.digital/uptime-kuma-push-monitors-cron-jobs/ and
https://brain.ckelley.dev/references/Uptime-Kuma and the Beszel+Kuma
dead-man's-switch wiring at
https://github.com/bitdoze/bitdoze.com/blob/HEAD/src/content/posts/beszel-uptime-kuma.mdx
Healthchecks itself is equally self-hostable (BSD-3, Django; the hosted service
runs the same code).

**Cost.** $0 (open source). The real cost is a second always-on box.

**Covers.** Everything §2 covers, minus dependence on a third-party SaaS —
**if and only if the host box fails independently of the VM.** The user runs a
fleet of self-hosted machines/laptops (the Hermes fleet) and already has
Tailscale joining this VM to that network: a Kuma or Healthchecks instance on
one of those machines is a genuinely independent failure domain for F1–F3 and
F5, and for F6 as long as that machine isn't down at the same time.

**Cannot do.** Still alert-only (no actuation into the VM). And the recursion
is real: who watches the second box? The field answer is a triad (§1.4) — the
second box also pings the hosted free service, so each leg watches another.
Self-hosting on the *same* VM would be worthless for F2/F3/F6 and is explicitly
not proposed.

**Transplant for us.** Uptime Kuma on a Hermes-fleet machine (reached over
Tailscale), one Push monitor per critical heartbeat, notifications → Telegram.
The VM's jobs ping it exactly as they'd ping hc-ping.com. Then the Kuma host
itself gets one free hosted Healthchecks check (its own heartbeat) — two
external legs, both $0, watching each other.

---

## 4. Cloudflare Workers Cron Triggers — the external ACTUATOR

**What it is.** A Worker (serverless function on Cloudflare's edge) whose
`scheduled()` handler runs on a cron expression. Free plan: **5 cron triggers
per account**, minimum interval 1 minute, 10 ms CPU per invocation, 15 min
wall time, 100k requests/day. That is tiny compute — but a watchdog decision
("fetch a status endpoint / read a KV value / compare a timestamp / send a
Telegram message") is a handful of fetches, well inside 10 ms of CPU. Crucially
the Worker can **act**, not just alert: it can call the Telegram Bot API
directly (`api.telegram.org/bot<token>/sendMessage` — no dependency on our VM,
our tokens, or our poller), write state to KV/D1, or call any webhook.
Secrets live in Worker secrets (encrypted env), never in the repo.
Source: https://developers.cloudflare.com/workers/platform/limits/ and
corroboration at https://crontap.com/blog/cloudflare-workers-cron-minute-limit

**Cost.** $0 on Workers Free for this shape (a 15-min watchdog uses ~2,900
invocations/month of the 100k/day budget). Paid plan exists; **not needed**.

**Covers.** F1 — the only mechanism in this note that can *do something*
during a total token collar: on detecting silence it can post "WuBu has been
dark for N minutes" to the user's Telegram **from outside**, using the bot API
directly. F4 — partial but real: its actuation surface is API-level (Telegram
messages, external records, webhooks to other external systems). It cannot
reach into the VM (by the user's own topology WuBu accepts no inbound
connections), so it cannot reinstall a wiped unit — nothing external can; what
it kills is the *silence*, not the stall. F5 — as the checker half of a weekly
expectation (it can hold the "last seen weekly X" timestamp in KV and alert on
staleness). F6 — runs on Cloudflare's edge; VM death is exactly what it sees.
F2/F3 — detects via the same silence.

**Cannot do.** No inbound rescue of the VM. 10 ms CPU on free forbids heavy
work in the handler (fine — decisions only). Cron changes take up to ~15 min
to propagate. If the VM's only sin is a dead egress proxy, the Worker's
*probes* of the VM fail while the VM is internally fine — so the Worker should
primarily consume **pushed** heartbeats (the VM's detector writes "last alive"
to the Worker via an authenticated fetch), not pull-probe, mirroring §1.2.

**Transplant for us (the strongest single design in this note — see §10).**
A Worker on a 15-min cron trigger + a KV namespace holding `last_seen` per
heartbeat name. `check_beats.py` (and each weekly job) already have token-free
code paths; add one authenticated HTTPS POST per cycle to the Worker's
`/beat/<name>` endpoint. The scheduled handler compares `now - last_seen`
against per-name thresholds; on breach it sends a Telegram message via the Bot
API (token stored as a Worker secret) — transition-only, with a KV
`alerted` flag cleared on the next beat, per §1.5. The alert path shares
**zero** failure domain with the VM: different provider, different scheduler,
different token, different network.

---

## 5. GitHub Actions scheduled workflows — external actor with an audit trail

**What it is.** A workflow with `on: schedule` in a GitHub repo. The runner can
do anything a shell can: curl a status endpoint, read Healthchecks' API, send
a Telegram message, and — uniquely valuable — **commit a record** ("watchdog
observed silence at T, alerted") into a repo, creating a durable, timestamped,
off-box ledger of every miss. Our WUBUMV repo is public, and Actions on public
repos run on standard runners without the private-repo minute budget biting.

**Reliability limits (documented and measured — design around them).**
- **Best-effort scheduling.** GitHub's docs: the schedule event "can be delayed
  during periods of high load… if the load is sufficiently high enough, some
  queued jobs may be dropped." Measured on four public 15-min workflows over 7
  days: only **64% of slots got a run**, median start delay **7.4 min**; an
  hourly workflow study found 17 of 336 runs never fired, median 11 min late,
  worst 47 min. Top-of-hour is the worst slot — schedule at an odd minute.
- **The 60-day rule.** In a public repo, scheduled workflows are **automatically
  disabled after 60 days without repository activity** — silently; the YAML
  still looks right. State is visible via the API (`disabled_inactivity`) and
  fixable with `gh workflow enable`. A watchdog repo that only ever receives
  watchdog commits must either keep committing (the watchdog's own ledger
  commits count as activity — a self-keeping-alive property worth exploiting
  deliberately) or be checked by another leg.
- Schedules run only from the default branch's latest commit.
Sources: https://dev.to/ji_ai/github-actions-cron-was-late-30-nights-straight-then-skipped-one-4751
and https://hyperping.com/blog/how-to-monitor-github-actions-scheduled-workflows
and https://dev.to/ji_ai/github-actions-cron-is-best-effort-17-of-336-hourly-runs-never-fired-4ole
and http://dev.to/kalemi/scheduled-workflow-disabled-after-60-days-of-inactivity-1j45

**Cost.** $0 for our public repos.

**Covers.** F5 best of all the actuators: a weekly-cadence workflow (or a daily
one checking weekly expectations) that reads the expectation ledger and, on a
miss, both alerts *and commits the miss record* — the catch-up trace. The
literature's companion pattern is the **watermark**: jobs compute their work
window from the last successful run rather than assuming the previous slot ran,
so a late/dropped run causes overlap, not a permanent gap. F1/F6: it runs
entirely outside the collar/VM and can send the Telegram alert. F4: same
API-level actuation ceiling as §4.

**Cannot do.** It cannot be a *timely* watchdog: with ~36% of 15-min slots
missing in measurement, it must never be the only leg for anything faster than
~hourly expectations, and its alerts need grace measured in tens of minutes.
It also cannot rescue the VM's internals.

**Transplant for us.** A `watchdog` workflow in WUBUMV (public) on an odd-minute
hourly schedule: read the Healthchecks API (or the Cloudflare KV) for down
checks; for any weekly job past due, append a line to
`watchdog/MISSED.md` and commit it, and send the Telegram alert. The commit
both creates the permanent miss-ledger and keeps the repo "active," defusing
the 60-day disablement for the watchdog itself. On the VM side, weekly jobs
adopt the watermark rule: each run processes everything since the last
*recorded success*, so a collar-eaten week is caught up, not skipped.

---

## 6. cron-job.org — a free external clock

**What it is.** A community-run, donation-funded service (since 2011) that
calls any URL on a cron schedule: unlimited jobs, intervals down to 1 minute,
custom method/headers/body, failure notifications by email, REST API. Hard
limits: 30-second execution timeout, 64 KB response read, history = last 50
runs / 2 days, and **jobs are auto-disabled after 25 consecutive failures**
(with only an email as the obituary). No SLA, no retries.
Sources: https://volksdroid.app/infrastructure/schedulers/cron-job-org/ and
https://www.watchcron.com/blog/free-cron-job-services-2026 and
https://merginit.com/blog/26062026-free-cron-job-scheduler-comparison

**Cost.** $0, no paid tier exists.

**Covers.** Nothing alone — it is a clock, not a brain. As a *redundant clock*
it covers the "my one external scheduler died" corner: it can poke the
Cloudflare Worker's HTTP endpoint on an offset schedule, and it can fire a
weekly unconditional "the external watch is still on duty" Telegram digest
via a direct Bot API POST. Its failure mode (silent auto-disable after 25
failures) is itself a lesson: **any external leg can die silently too** —
which is why §10 ranks *triads*, not single services.

**Cannot do.** No state, no decisions, no expectation logic; 30 s timeout
forbids driving real work directly.

**Transplant for us.** Optional fourth leg: a 15-min cron-job.org job hitting
the Worker's `/beat-watch` endpoint (proving the Worker endpoint is reachable
from a second network), offset by 7 minutes from the Worker's own cron, so
the two external clocks interleave and a single scheduler's bad day halves
the detection latency instead of doubling it.

---

## 7. ntfy (public ntfy.sh or self-hosted elsewhere) — the alert channel

**What it is.** An HTTP pub-sub push service: `curl -d "msg" ntfy.sh/<topic>`
puts a push notification on the user's phone. Public instance is free (rate
limits, topics are public unless protected — use an unguessable topic name or
the self-hosted instance with auth). It even supports a native dead-man trick:
publish with a delayed delivery (`In: 1h`) re-armed by every heartbeat; if the
heartbeat stops re-arming, the delayed alert fires. But ntfy is fundamentally
a **delivery channel, not an expectation engine** — pair it with §2/§4, don't
mistake it for one.
Sources: https://home.wonlab.top/en/blog/open-source-projects/201-ntfy and
https://openapps.pro/apps/ntfy and the placement analysis in §1.4.

**Cost.** $0 (public instance; self-hosted is a single free Go binary).

**Covers.** The last mile for F1/F6 alerts if Telegram is ever the thing
that's down — channel diversity for the alert itself. **Cannot do:**
expectations, state, actuation. And per §1.4, a self-hosted ntfy **on the VM**
covers none of F2/F3/F6 — if used, it must live on the second box (§3) or be
the public instance.

**Transplant for us.** Secondary alert channel only: Healthchecks and the
Cloudflare Worker get a webhook → ntfy.sh/<unguessable-topic> in addition to
Telegram, so a Telegram-side outage can't swallow the one alert that matters.

---

## 8. Vercel Cron / Schedules — mostly out for our cadence

**What it is.** Vercel Cron Jobs GET a project endpoint on a schedule. On the
free Hobby plan the legacy Cron Jobs run **at most once per day, landing
anywhere within the scheduled hour** — useless as a watchdog clock. The newer
Schedules (public beta, Nov 2026) run every 15 min on Hobby with a 15-min
jitter window and a 5,000-runs-per-billing-period budget, with real timezones.
Sources: https://encore.dev/articles/vercel-cron-jobs and
https://crontap.com/blog/vercel-cron-hourly-limit-and-how-to-beat-it

**Cost.** $0 on Hobby. **Covers:** a daily-granularity external check at best
today (Schedules could reach 15-min once out of beta). **Cannot do:** anything
the Cloudflare Worker can't do better, today, GA, with 1-min capability.
**Verdict: skip.** Noted so the option is on record; re-evaluate Schedules at GA.

---

## 9. The rest of the hosted field — free tiers too small, paid tiers OUT-OF-BOUNDS

| Service | Free tier | Why it's not the pick |
|---|---|---|
| Cronitor | 5 monitors | Fine product, deep telemetry — but 5 free monitors is below our load-bearing count; scaling is per-monitor paid → **paid path OUT-OF-BOUNDS** under NEVER PAYING. Sources: https://hyperping.com/blog/best-cron-job-monitoring-tools |
| Better Stack | 10 monitors/heartbeats | Heartbeats beyond 10 are sold in paid tens → same ruling. Source: https://realuptime.io/compare/cron-job-monitoring |
| UptimeRobot | 50 monitors | Free tier is **uptime-only; heartbeat monitors require a paid plan** → OUT-OF-BOUNDS for the ping model. Source: https://croncrew.io/blog/pillar-best-cron-monitoring-tools |
| Dead Man's Snitch | 1 snitch | The minimalist original; 1 free snitch can't cover the fleet; paid from $19/mo → OUT-OF-BOUNDS beyond a single token check. Source: https://dev.to/quietpulse-social/the-best-cron-monitoring-tools-in-2026-honest-comparison-4bfl |
| Hyperping / others | small free tiers | Bundled uptime products; nothing they do beats §2+§4 for $0. |

None of these are needed: Healthchecks' free tier (20 checks, full
integrations) is the most generous purpose-built free offer in the field, and
its self-hosted twin removes even that dependency.

---

## 10. Ranked top-5 for us

1. **Cloudflare Workers cron actuator (§4)** — the only free mechanism that
   *acts* from outside during a total collar: holds heartbeat state in KV,
   decides, and sends the Telegram alert via the Bot API with zero shared
   failure domain. Kills the silence in F1, F4 (API-level), F6; detects
   F2/F3/F5. **The single strongest transplant.**
2. **Healthchecks.io hosted free tier (§2)** — the reference expectation
   engine: 20 checks, cron/OnCalendar schedules + grace, /start//fail
   semantics, Telegram integration, API. Kills F5 outright (every weekly gets
   an expectation and a miss becomes a timestamped, alerted event) and
   witnesses F1/F2/F3/F6. Zero build — an afternoon of curl lines.
3. **GitHub Actions watchdog + miss-ledger (§5)** — hourly, odd-minute,
   best-effort-tolerant: alerts and *commits the record* of every miss into a
   public repo (the commit doubles as repo activity, defusing its own 60-day
   disablement). The durable catch-up ledger for F5 + the watermark rule on
   the VM side. Never the only leg — measured 64% slot reliability forbids it.
4. **Self-hosted Uptime Kuma on a Hermes-fleet box (§3)** — the same ping
   model with no third-party SaaS at all, on hardware the user already owns,
   over Tailscale. Covers F1/F2/F3/F5/F6 while that box lives; paired with one
   hosted Healthchecks check on *its* heartbeat, it completes the triad.
5. **Cross-machine mutual watch, Fluncle pattern (§1.4)** — not a product: a
   topology. VM ↔ fleet box cross-pings with transition-only alerts, plus the
   external legs above. This is the design rule that makes 1–4 a system
   instead of a pile: **every watcher is itself watched from a different
   failure domain, and no alert path shares a domain with the thing it
   reports on.**

### The composite design (one paragraph)

`check_beats.py` and every load-bearing job emit end-of-run success pings in
three directions: Healthchecks (expectation + grace + Telegram integration),
the Cloudflare Worker `/beat` endpoint (state + outside actuation), and the
fleet-box Kuma (self-hosted witness). Weekly jobs are registered as
cron-schedule checks **at creation time**, so a weekly eaten by a collar goes
Down externally within its grace window; the hourly GitHub Actions watchdog
reads the down-list, alerts again through a second channel, and commits the
miss to the ledger; weekly jobs run on the watermark rule so the missed week
is caught up on recovery, not skipped. Grace windows everywhere (never alert
at the deadline), transition-only alerts (never repeat while down), and the
always-on detector heartbeat routed to machines, not humans — per SRE, the
user should hear from this system rarely, and believe it every time.

### Honest limits of the whole lane

No external system can reach into this VM (no inbound connections, by the
user's own topology), so external actuation caps out at: alerting the human
through channels that bypass the box, leaving durable external records, and
triggering other external systems. F4's full cure still has to be built
on-box (more code-level shocks like the Telegram one). What this lane cures
completely is the *unknowing*: after this layer exists, there is no failure
mode in F1–F6 that can happen **silently**.
