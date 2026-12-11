# Lane B — Local Self-Healing & Persistence Mechanisms

Anti-stall design wave, 2026-11-27. Research + design only; nothing on the
system was changed. Companion context: the disease model F1–F6 and the
existing check_beats.py / wubu-heartbeat-shock.timer setup are in the wave
brief; this lane covers LOCAL mechanisms only.

## Local facts measured on this VM (2026-11-27, read-only)

These were verified live, and two of them overturn the naive versions of
the standard advice:

- **Only /home is proven-durable storage.** `/home/hatch` is a real btrfs
  device (`/dev/mapper/rv`, subvol=/home/hatch). The root filesystem —
  `/etc`, `/usr`, `/var`, `/usr/local` — is **one overlay whose upperdir
  lives under `/run/hatch/overlay`**. So /var and /usr/local sit on the
  *same* overlay as /etc. Every observed wipe is consistent with an
  overlay-upper reset (uptime unchanged, /home untouched). Whether a
  given wipe is /etc-scoped or overlay-scoped is **unknown**, because
  nothing of ours has ever lived in /usr/local or /var to act as a
  witness. → Canary files are a required experiment (see §7).
- **systemd 255.** Unit load path confirmed via `systemd-analyze
  unit-paths`: `/etc/systemd/system` → `/run/systemd/system` →
  `/run/systemd/generator` → **`/usr/local/lib/systemd/system`** →
  `/usr/lib/systemd/system` → `/run/systemd/generator.late`.
- **No user bus, period.** `systemctl --user` → "Failed to connect to
  bus: No medium found"; `loginctl` cannot connect either. Everything
  runs as uid=0; there is no "hatch" passwd entry. **User units + linger
  are blocked on this VM** (see §3.1).
- **No /dev/watchdog.** `RuntimeWatchdogUSec=0`, no watchdog device
  exists. **Hardware watchdog is blocked** (see §2.3).
- **No cron, anacron, fcron, atd, s6, runit, or supervisord installed.**
  `apt`/`dpkg`/`pip3` exist, but installed binaries land on the overlay
  (/usr) — same wipe exposure as /etc.
- **No Persistent timer has ever fired here:** `/var/lib/systemd/timers/`
  does not exist yet. Our shock timer is monotonic
  (OnBootSec/OnUnitActiveSec), which Persistent= does not apply to.
- Canonical units + install.sh already live in
  `~/workspace/heartbeat-shock/systemd/` (i.e., on the durable volume).
  That part of the design is already right.

Failure-mode key: **F1** token stop collars all agent crons · **F2** /etc
wipe mid-boot · **F3** frequent reboots · **F4** actuation collar
(detection token-free, rescue needs an agent) · **F5** weeklies silently
eaten, no catch-up in the agent scheduler · **F6** whole-VM death.

---

## 1. Catch-up semantics — making weeklies survive a week-long outage (F5)

### 1.1 systemd `Persistent=true` (OnCalendar timers)

**What it is.** With `Persistent=true`, systemd records the timer's last
trigger time in a stamp file (`/var/lib/systemd/timers/stamp-<unit>.timer`;
the file is empty — its *mtime* is the record). When the timer is next
activated (boot, or `systemctl start`), systemd compares the stamp to the
calendar schedule and, if at least one elapse was missed, triggers the
service **immediately, exactly once** — not once per missed interval. It
only works with `OnCalendar=`; monotonic timers (`OnBootSec=`,
`OnUnitActiveSec=`) have nothing to catch up. `RandomizedDelaySec=` still
applies to the catch-up run, which is how you avoid a boot storm when
many persistent timers catch up together. If the stamp file is deleted
(or `systemctl clean --what=state`), the memory is gone and the timer
simply waits for its next scheduled elapse.

Sources: systemd.timer man page (freedesktop.org) — "the service unit is
triggered immediately if it would have been triggered at least once
during the time when the timer was inactive… only has an effect on
timers configured with OnCalendar=";
https://www.freedesktop.org/software/systemd/man/249/systemd.timer.html ·
stamp mechanics and one-catch-up-only behaviour:
https://shellhacks.dev/library/systemd-timer-persistent ·
https://linuxtools.app/articles/systemd-timers-oncalendar-guide ·
boot-storm / flock serialisation field notes:
https://www.linuxoperatingsystem.net/systemd-persistent-timers/

**Covers:** F5 (for jobs that live in systemd), F3. Partially F1 — the
timer is token-free, so a weekly *job body* that is itself a script runs
fine during a collar; a weekly whose body is "an agent thinks" still
needs the agent, but at least the *trigger* is no longer lost.

**Local feasibility.** Fully feasible today — systemd 255, no installs.
Two caveats: (a) the stamp lives in /var, i.e. on the overlay — an
overlay-scoped wipe loses the stamp, and the failure is silent in the
*safe* direction (no spurious run, but also no catch-up); (b) it does
nothing for jobs that stay in the agent-cron scheduler.

**Transplant.** Every must-not-miss weekly moves OUT of the agent cron
layer into a systemd pair: `OnCalendar=weekly` (or an explicit weekday
time), `Persistent=true`, `RandomizedDelaySec=30m`, service body = a
script in /home. The agent cron may keep a *duplicate* weekly as a
nice-to-have, but systemd becomes the guarantee.

### 1.2 anacron — the guarantee cron does not give

**What it is.** Anacron inverts cron's model: not clock times but
**periods + last-run timestamps**. Its table (`/etc/anacrontab`) says
"period in days, delay in minutes, job-id, command" (e.g. `7 15
weekly.cleanup …`). Whenever anacron runs (at boot and periodically), it
checks each job's timestamp file in `/var/spool/anacron/`; if the period
has elapsed since the last recorded run, it runs the job now. What
anacron guarantees that cron does not: **the job eventually runs,
regardless of whether the machine was up at any particular moment.**
Cron is clock-driven with no memory — a missed slot is missed forever.
The trade: anacron has day-granularity, no exact-time semantics.

Sources: https://www.bigiron.cc/guides/anacron-cron-systemd-timers-the-full-picture
("anacron… thinks in periods and timestamps of last run… guarantees jobs
eventually run") ·
https://cadence.hostingpost.com/ (timestamp files in /var/spool/anacron,
period check, eventual-execution guarantee) ·
https://www.schoolofweb.net/en/posts/rhel-intermediate-6/

**Covers:** F5 directly — this is the canonical F5-shaped solution.
Also F3, and F1 *if* anacron's trigger is systemd/cron rather than the
agent scheduler.

**Local feasibility.** anacron is **not installed**, its config lives in
/etc (wiped) and its stamps in /var/spool (overlay). Installing it buys
the algorithm but not durable storage. **The transplant is therefore to
reimplement the algorithm, not install the package** — see §1.4.

### 1.3 fcron

**What it is.** A cron replacement designed for intermittently-running
systems: it merges cron + anacron behaviour, can run a job after restart
if it was missed, supports job serialisation and startup constraints,
spool in /var/spool/fcron.

Sources: Gentoo wiki, Cron —
https://wiki.gentoo.org/index.php?title=Cron&diff=prev&oldid=162056
("aims at replacing vixie-cron and anacron… can run a job after
restarting if it was missed"; also notes upstream releases stalled in
2016, GitHub activity ceased ~2018).

**Verdict:** skip. Not installed, dormant upstream, spool on the overlay,
and its one good idea (period + timestamp) is §1.4 without a dependency.

### 1.4 THE transplant for F5: anacron-pattern in code, stamps in /home

check_beats.py already runs every 2 min token-free and already thinks in
"age of last evidence vs threshold". Extend it with a **due-job table**:

- A jobs file in /home (beside the canonical units) declares each
  must-not-miss job: `{id, period_s, command, last_run_stamp_path}`.
- The stamp is a file **in /home** (durable btrfs), touched only after
  the job's command exits 0 — anacron's exact semantics.
- Every detector tick: if `now - stamp_mtime > period_s`, the job is
  DUE. Firing it is a code-shock (same class as the Telegram poll shock
  added 2026-11-27): run the command directly, flock-guarded so a
  systemd Persistent timer or an agent firing the same job concurrently
  is a no-op.
- This survives F1 (no tokens), F3 (stamps persist), F2 (jobs file and
  stamps are in /home; the detector's own resurrection is §4), and a
  week-long collar of any kind: on the first tick after *any* layer
  revives, every overdue weekly fires once. That is a stronger guarantee
  than systemd Persistent (whose stamp is on the overlay) and than
  anacron-as-packaged (whose config is in /etc).

**Answer to the wave question: yes, weeklies can be made catch-up-safe
locally** — two independent ways (§1.1 native, §1.4 code). §1.4 is the
primary recommendation for must-not-miss jobs because its memory lives
on the only proven-durable volume. The non-negotiable precondition:
**weeklies must leave the agent-cron scheduler**, which has no catch-up
semantics and cannot be given any from inside itself.

---

## 2. systemd self-healing: watchdogs and restart tuning

### 2.1 `WatchdogSec=` + `sd_notify` — restarting what *hangs*

**What it is.** `Restart=` only reacts to exits — a crash is an event, a
hang is a non-event, and a wedged process looks "fine" to systemd
forever. `WatchdogSec=` closes that gap: the service must send
`sd_notify("WATCHDOG=1")` at least once per interval (convention: every
half interval); if the pings stop, systemd kills the service and applies
the `Restart=` policy. Requires `Type=notify` (or a notify-capable
wrapper — `systemd-notify` / a tiny Python `sd_notify` via the
NOTIFY_SOCKET datagram works from stdlib).

Sources: https://blog.awin-x.top/posts/systemd-service-watchdog/
(crash vs hang distinction, experimental verification) ·
https://oneuptime.com/blog/post/2026-03-02-configure-systemd-restartsec-watchdogsec-ubuntu/view ·
https://www.hvr.biz/articles/topic.php?slug=turn-any-script-into-a-set-and-forget-daemon-with-systemd-an

**Covers:** the hang half of F4 for long-running daemons (the Freeq
bridge class: alive-but-wedged is a state we have actually observed —
supervisor alive, bot gone, no restart). Does nothing for oneshot/timer
work like check_beats itself.

**Transplant.** Long-running WuBu daemons (bridge first) become
`Type=notify` + `WatchdogSec=60s` + `Restart=on-failure`, with the ping
sent from the daemon's main loop (bot.py already has a 60s heartbeat
writing status.txt — the same beat can send WATCHDOG=1). Until a daemon
is notify-capable, the existing file-freshness check in check_beats is
the poor-man's watchdog and stays.

### 2.2 `Restart=`, `RestartSec=`, `StartLimitBurst=` — and the escalation trap

**What it is.** `StartLimitBurst=` + `StartLimitIntervalSec=` (in
[Unit]) are systemd's restart-intensity circuit breaker: more than N
starts within T seconds and systemd stops trying and parks the unit in
`failed`. That is exactly OTP's MaxR/MaxT (§5) — *including OTP's
crucial second half that systemd lacks by default*: in OTP, when a
supervisor gives up, **it terminates itself and the failure escalates to
its parent**. In systemd, a burst-tripped unit just sits there, failed
and silent, until a human runs `systemctl reset-failed`.

Sources: https://oneuptime.com/blog/post/2026-03-02-configure-systemd-restartsec-watchdogsec-ubuntu/view
(StartLimit mechanics, reset-failed recovery) ·
https://www.valtersit.com/guides/docker/lazy-sysadmin-homelab/
(burst-trip → failed state as the human-visible signal).

**Covers:** F4 partially — restart tuning converts crashes into
self-recovery; the burst limit converts crash-loops into a *detectable*
terminal state.

**Transplant (two halves, both required).**
1. Tune generously: daemons get `Restart=on-failure`, `RestartSec=10s`,
   `StartLimitBurst=` high (or interval long) so a bad week of flapping
   cannot permanently park a unit mid-outage.
2. **Give the trip an escalatee:** add a check_beats rule — any wubu-*
   unit in `failed` state (via `systemctl is-failed`) is a shock-class
   finding: `reset-failed` + `start`, rate-limited, logged. That closes
   the OTP loop with the detector as the parent supervisor. A restart
   cap without a named escalatee is a silent-death cap; that sentence
   should go in the design doc verbatim.

### 2.3 Hardware watchdog (`/dev/watchdog`, `RuntimeWatchdogSec=`)

**What it is.** PID 1 itself feeds a hardware timer via /dev/watchdog;
if systemd stops feeding it (kernel/PID1-level hang), the hardware
resets the machine. `RuntimeWatchdogSec=` in system.conf, fed at half
the timeout interval. The last rung below all software supervision.

Sources: systemd-system.conf man page —
https://www.freedesktop.org/software/systemd/man/247/systemd-system.conf.html
("the watchdog hardware (/dev/watchdog) will be programmed to
automatically reboot the system if it is not contacted within the
specified timeout") · worked embedded example:
https://dev.cargt.com/core/power-watchdog.html

**Local feasibility: BLOCKED.** Verified: no /dev/watchdog* exists on
this VM and RuntimeWatchdogUSec=0. A `softdog` kernel module would be
the theoretical fallback, but (a) module loading on this managed VM is
unverified, and (b) the enabling config lives in /etc/systemd/system.conf
— wiped by F2 anyway. Do not build on this. The practical substitute
for "PID 1 hung" on a hosted VM is the provider's own reboot, which is
F3/F6 territory, not something we control.

---

## 3. Surviving config wipes — where triggers can live outside /etc

### 3.1 systemd user units + linger — BLOCKED here

**What it is.** Units in `~/.config/systemd/user/` run under a per-user
manager (`user@UID.service`). Normally that manager dies with the last
session; `loginctl enable-linger` leaves a marker file in
`/var/lib/systemd/linger/` so logind starts the user manager at boot and
keeps it running session-free. That would put unit *files* in /home —
superficially perfect for F2.

Sources: https://www.hvr.biz/articles/topic.php?slug=systemd-linger-why-user-services-die-at-logout
(linger = marker file in /var/lib/systemd/linger, manager at boot,
/run/user/UID lifetime) ·
https://www.bigiron.cc/guides/letting-users-run-daemons-systemd-user-services-lingering-and-port-rules ·
https://everpod.ai/guides/systemd-user-service-linger-ai-agent

**Local feasibility: BLOCKED, verified three ways.** (1) `systemctl
--user` fails: "No medium found" — there is no user bus on this VM at
all (already known; re-verified today). (2) `loginctl` cannot connect
to its bus either, so linger cannot even be enabled. (3) The linger
marker itself lives in /var — the overlay. And there is no non-root
user to linger as. Any design that needs a user manager is dead on this
box; do not revisit unless the runtime changes.

### 3.2 Units in /usr/local/lib and /run — cheap depth, unproven durability

**What it is.** The unit load path (verified locally, §0) includes
`/usr/local/lib/systemd/system` *below* /etc and /run but *above*
/usr/lib. A unit that exists ONLY in /usr/local/lib still loads and can
still be enabled (its [Install] wants-symlinks are a separate matter —
see below). `/run/systemd/system` and the transient dir are where
`systemd-run` units live: runtime-only, gone at reboot, but — key local
fact — **transient units survive the runtime's process reaper**, which
is why the CDN recovery runs under one.

Sources: unit precedence —
https://kindatechnical.com/linux-administration/systemd-drop-ins-overrides-unit-precedence.html
(/etc beats /run beats /usr; full order incl. /usr/local/lib) ·
https://www.bigiron.cc/guides/systemd-drop-ins-overriding-a-unit-without-editing-the-package-file

**Covers:** F2 *if and only if* the wipe is /etc-scoped. F3 no (units
load at boot from any path, so yes for the unit file itself — but the
enablement symlinks live in /etc/systemd/system/*.wants/, so a timer in
/usr/local/lib still needs §4's bootstrap to re-link it, or must be
pulled in by another unit's Wants=).

**Transplant.** install.sh installs every wubu unit to **both** /etc
(classic) and /usr/local/lib (shadow). Cost: one extra copy step.
Benefit: if the next wipe is /etc-scoped, systemd still *sees* the
units and the §4 bootstrap has far less to rebuild. Honest label:
defense-in-depth, not a guarantee — the overlay finding (§0) means
/usr/local may die in the same event. The canary experiment (§7)
exists to find out.

### 3.3 Generators — PID 1 runs the reinstaller (the recursion answer)

**What it is.** Generators are executables systemd runs **very early at
boot and on every `daemon-reload`, before unit files are loaded**. They
are discovered in `/run/systemd/system-generators/`,
`/etc/systemd/system-generators/`,
**`/usr/local/lib/systemd/system-generators/`**, and
`/usr/lib/systemd/system-generators/`. A generator receives three
output directories (/run/systemd/generator{,.early,.late}) and writes
unit files/symlinks into them; those units are then loaded as part of
the normal transaction. Constraints from the man page: generators run
in parallel, may not talk to systemd or syslog, and **non-essential
filesystems such as /var and /home may not be mounted yet** when they
run.

Sources: systemd.generator man page —
https://man.archlinux.org/man/systemd.generator.7.en and
https://dashdash.io/7/systemd.generator (path list, early-boot timing,
output-dir priorities, the /home-not-mounted constraint).

**Covers:** F2 + F3 — this is the only mechanism where the *reinstaller
itself needs no unit*: PID 1 is its supervisor, unconditionally, on
every boot and every reload.

**Transplant (shaped by the /home constraint).** A small generator in
/usr/local/lib/systemd/system-generators/ that is **fully
self-contained** — it embeds the text of exactly one tiny unit,
`wubu-bootstrap.service`, and writes it to its early output dir with a
symlink into multi-user.target.wants. The bootstrap unit is a oneshot
ordered `After=local-fs.target` whose ExecStart is the existing
install.sh in /home (by then /home is mounted; services start after
generators and after local-fs). The generator never reads /home; it
only *points at* it. install.sh then does the full converge (§4.2).
If /usr/local is wiped with /etc, the generator dies too — which is why
§4 layers two more independent reinstall channels under it.

### 3.4 tmpfiles.d — a second, independent reinstall channel

**What it is.** `systemd-tmpfiles` applies declarative file/dir/symlink
rules at boot (systemd-tmpfiles-setup.service) from configs in
/etc/tmpfiles.d, /run/tmpfiles.d, **/usr/local/lib/tmpfiles.d**,
/usr/lib/tmpfiles.d (same-name precedence in that order). Line types
include `L+` (force-create symlink) and `C` (copy a tree if target
absent). tmpfiles runs from vendor units that deployments do not wipe
(the mechanism itself is part of the base system).

Sources: tmpfiles.d man page —
https://www.freedesktop.org/software/systemd/man/247/tmpfiles.d.html
(config dirs, precedence, C/L types) ·
https://yousysadmin.com/posts/linux-tmpfiles-d/ ·
https://sumguy.com/systemd-tmpfiles/

**Transplant.** A tmpfiles config in /usr/local/lib/tmpfiles.d with
`L+` lines recreating the enablement symlinks
`/etc/systemd/system/timers.target.wants/wubu-heartbeat-shock.timer → …`
and `C` lines copying canonical units from… — note the limit: tmpfiles
copy sources must exist when tmpfiles-setup runs (early boot; /home
mount timing is the same question as §3.3). The safe subset is
symlink creation pointing into /home (dangling-for-a-moment is fine;
systemd resolves at load… in practice order tmpfiles before the
generator output is consumed is not guaranteed). Treat tmpfiles as the
*third* channel (after generator + periodic converger), useful mainly
because it is a genuinely different code path from generators. Do not
make it load-bearing alone.

### 3.5 cron spool, `at`, inittab respawn — dead ends here

- **System cron spool** (/var/spool/cron/crontabs): no cron daemon is
  installed on this VM at all, the spool would be on the overlay, and
  cron has no catch-up (F5) anyway. Dead end.
- **at/atd**: not installed; one-shot only; no supervision. Dead end.
- **inittab `respawn`**: the historical pattern — PID 1 restarts the
  process whenever it terminates (`id:runlevels:respawn:process`).
  Sources: inittab(5) —
  https://manpages.debian.org/bullseye/sysvinit-core/inittab.5.en.html.
  On a systemd system /etc/inittab is essentially vestigial (the
  sysv-generator only translates runlevel targets/gettys). Not usable —
  but its *shape* is the design lesson: **the closer the respawn rule
  lives to PID 1, the fewer things can kill it.** §3.3's generator and
  §3.6's single-unit design are inittab's modern heirs.

### 3.6 A supervision suite rooted entirely in /home (s6 / runit / supervisord)

**What it is.** daemontools-family supervisors decouple supervision
from the init system: a scanner process (s6-svscan / runsvdir) watches
a *scan directory* of service directories (each just an executable
`run` script) and keeps one supervisor per service, restarting on exit,
rescanning on signal. Crucially, s6-svscan "can happily run as a
non-init process under another service" — it does not need PID 1, a
bus, or any particular directory: the scandir can be anywhere,
including /home. Supervisord (Python) offers the same shape with a
config file and is pip-installable.

Sources: s6-svscan —
http://www.skarnet.org:80/software/s6/s6-svscan.html (scandir
semantics, rescan/prune on SIGHUP, supervision-tree root-or-branch) ·
scan-directory design —
https://git.erminea.space/cgit/skarnet.org/s6/tree/doc/scandir.html ·
supervision-tree pattern incl. runit —
https://www.sanityinc.com/articles/init-scripts-considered-harmful/ ·
s6 under another init —
http://skarnet.org/lists/supervision/0975.html

**Covers:** F4 head-on — every rescue becomes a local process restart
by a supervisor that needs no token and no agent. F1 (fully token-free).
F2 partially: binaries + service dirs in /home survive; only the one
unit that *starts* svscan needs §3.3/§4 to come back. F3: svscan's tree
restarts at boot with that one unit.

**Local feasibility.** No suite is installed. Two viable routes:
(a) **supervisord via pip into a /home prefix** — zero compilation,
config + logs in /home, proven boring; cost: Python-weight, and pip
install needs one agent session to set up (after that it's all /home).
(b) **s6** — the better engineering (tiny, static-friendly, no malloc
in svscan), but needs a build or an apt install followed by copying the
small binary set into /home before any wipe takes the overlay copies.
Route (a) is the fast transplant; route (b) is the SLERM-shaped one
(this house rebuilds troublesome dependencies in C rather than
depending on them — a minimal svscan-class supervisor is a realistic
in-house C11 target if the wave wants it).

**Transplant shape (either route).** Exactly ONE systemd service,
`wubu-supervisor.service`, `Restart=always`, whose ExecStart is
`s6-svscan /home/hatch/workspace/supervision/scandir` (path in /home).
Service dirs in /home, one per daemon: freeq-bridge, guardian/converger
(§4.2), weekly-runner (§1.4 can live here instead of inside check_beats
— supervisor runs it on its own cadence loop), telegram-poll loop.
systemd supervises svscan (one_for_one); svscan supervises everything
else; check_beats supervises systemd's own units (§2.2). Three layers,
each watching a different layer's failure mode, no layer watching
itself.

---

## 4. Self-repair: who reinstalls the reinstaller

### 4.1 What immutable systems actually teach

NixOS: the only things needed to boot are /boot and /nix; the entire
system — including /etc contents — is *generated* at activation from a
declarative manifest, and generations are bootable rollbacks. OSTree /
Fedora Silverblue: the OS is a versioned filesystem tree deployed
atomically; /etc is a merge against the tree, never the source of
truth. The transplantable core is identical in both and much smaller
than either distro:

> **Desired state is declared in durable storage. Volatile layers are
> rebuilt from the declaration by a converger. Nothing hand-edited in a
> volatile layer is load-bearing.**

Sources: https://discourse.nixos.org/t/what-does-nt-nixos-populate-at-boot-and-how-to-clean-state-files/53820
("only /boot and /nix needed… delete everything else and the system
will still boot") ·
https://botmonster.com/self-hosting/immutable-linux-distros-fedora-silverblue-nixos-vanilla-os/
(atomic deploy + rollback model) ·
https://itnotes.dev/immutable-linux-taming-production-servers-with-fedora-silverblue-nixos/

We already satisfy the first sentence: canonical units live in /home.
What we lack is a converger that runs without an agent noticing first.

### 4.2 The converger, and running it from every surviving layer

The converger is a small idempotent script in /home (`converge.sh`
beside install.sh): diff each canonical unit against /etc (and the
/usr/local shadow), copy on drift, re-create enablement symlinks,
`daemon-reload` only if something changed, start anything enabled-but-
inactive, exit 0. Idempotence is the whole game — it must be safe to
run every 2 minutes forever.

Then run it from **every layer that can independently survive**, so any
one surviving layer resurrects the rest:

1. **At boot**, via the §3.3 generator → bootstrap oneshot.
2. **Every 2 min**, as a check_beats code-class rule (the detector
   already runs under both the systemd timer AND the agent cron; either
   host can run the converger — first one to notice drift fixes it).
3. **Under the §3.6 supervisor**, as a scandir service loop, once the
   supervisor exists.

This is the OTP rest_for_one idea applied to the repair system itself
(§5): the layers are ordered, and a failure in an earlier layer is
repaired by restarting everything downstream of it.

### 4.3 The recursion, answered honestly

"Who installs the bootstrap?" — layer by layer, the anchors are:

1. **PID 1's compiled-in search paths.** The generator (§3.3) needs no
   unit, no enablement, no config: systemd runs every executable in the
   generator directories on every boot/reload, unconditionally. The
   platform vendor owns this anchor; a deployment that wiped systemd
   itself would be a different disease (F6-class).
2. **The durable volume.** Everything the generator/bootstrap points at
   lives in /home (btrfs device), the one storage the disease has never
   touched.
3. **The agent layer.** If even the generator is gone (full overlay
   reset), the fallback is today's path: the first post-collar agent
   session runs install.sh. Slow, but it is the floor, and §1.4's
   stamps mean nothing is *lost* while we wait — weeklies fire late,
   once, when any layer returns.

There is no fourth anchor available locally, and pretending otherwise
would be dishonest design. What the stack buys: the number of
*simultaneous independent failures* required to keep us down goes from
one (today: an /etc wipe + no agent awake) to three (overlay-scope wipe
+ token collar + supervisor death), and recovery in all single-failure
cases becomes automatic and minute-scale.

### 4.4 F6 — whole-VM death

No local mechanism survives the VM. The local lane's only honest F6
contribution is making death *cheap to reverse*: canonical everything
(units, converger, scandir, jobs table, stamps format) lives in /home
**and** is pushed off-box by the house's existing GitHub/HF pattern, so
a fresh VM is one clone + one install.sh from full service. State that
plainly in the synthesis; do not dress it up as resilience.

---

## 5. Erlang/OTP supervision — the transplantable 20%

OTP supervisors exist to keep children alive under an explicit
**strategy** and a **restart intensity** (MaxR restarts per MaxT
seconds; exceeding it makes the supervisor kill its children and
*itself*, escalating the failure to its parent). Strategies:
**one_for_one** (restart only the dead child — the default, for
independent children), **one_for_all** (restart all — only when partial
state is useless), **rest_for_one** (restart the dead child and all
started after it — for ordered dependency chains). Supervisors do no
work themselves; workers hold no recovery logic.

Sources: Erlang supervisor docs —
https://erlang.org/documentation/doc-5.9.2/lib/stdlib-1.18.2/doc/html/supervisor.html
and https://erlang.org/~sverker/since-margin/lib/stdlib-3.13/doc/html/supervisor.html
(strategies, MaxR/MaxT escalation) ·
https://www.javacodegeeks.com/2026/10/beam-supervision-trees-and-let-it-crash-what-java-services-can-steal-from-erlang.html
("supervise separately, limit restarts, escalate") ·
https://allanmacgregor.com/posts/building-resilient-systems-with-otp-supervisors

Transplanted to our fleet, concretely:

- **one_for_one is our default and already our shape**: check_beats
  shocks each stale source independently. Keep it.
- **rest_for_one for the two real chains**: (proxy.env refresh →
  freeq-bridge) and (units installed → timer active → detector
  running). When an early link is repaired, downstream links should be
  *restarted*, not assumed healthy — the converger (§4.2) should restart
  the shock timer after reinstalling it, not just install it. (Our
  history has the counterexample: supervisor alive-but-wedged, bot
  never restarted.)
- **Intensity + escalation, named**: StartLimitBurst is MaxR/MaxT
  (§2.2); the escalatee is check_beats' reset-failed rule. Generalise:
  *every* restart cap in the design must name its escalatee in the same
  breath, or it is a silent-death cap.
- **Supervisors do no work**: keep check_beats a pure detector/actuator
  of small, idempotent shocks. The moment it grows job logic, it
  becomes a worker that itself needs supervising.
- **Let it crash + durable state**: daemons should be restartable from
  /home state at any instant (stamps, ledgers, flock-guarded idempotent
  commands) rather than defended against crashing in-process. s6/systemd
  restarts are cheap; in-process resilience code is where our bugs have
  lived.

---

## 6. What is blocked (do not design on these)

| Mechanism | Blocker (verified) |
|---|---|
| systemd user units + linger | No user bus ("No medium found"); loginctl unreachable; no non-root user; linger marker would live on the overlay anyway |
| Hardware watchdog / RuntimeWatchdogSec | No /dev/watchdog on this VM |
| fcron / anacron as packages | Not installed; config+spool on wiped/overlay paths; fcron upstream dormant |
| System cron / at | Not installed; cron has no catch-up semantics regardless |
| inittab respawn | Vestigial under systemd |
| Anything whose memory lives only in /var or /run | Same overlay as /etc (stamps, spools) — usable, never load-bearing alone |

## 7. Required experiment: canaries for the wipe's true scope

Every F2 design above hinges on one unknown: does a wipe stop at /etc
or take the whole overlay upper? Settle it before building on
/usr/local or /var: plant timestamped canary files at
`/etc/wubu-canary`, `/usr/local/lib/wubu-canary`, `/var/lib/wubu-canary`,
`/run/wubu-canary`, and one in /home as control. After the next wipe
event, whichever canaries survive define the real durability map, and
§3.2/§3.3 graduate from "depth" to "guarantee" — or get demoted.
Cost: five files. This is the cheapest load-bearing fact we don't have.

---

## 8. Ranked top 5

1. **Anacron-pattern catch-up in code, stamps in /home (§1.4).**
   Due-job table + durable last-run stamps checked by the existing
   2-minute token-free detector; overdue jobs fire once, flock-guarded.
   Kills F5 outright and is indifferent to F1/F2/F3. Pure stdlib, no
   installs, extends a pattern (code-shock) already proven live with
   the Telegram poll. Precondition: weeklies leave the agent scheduler.
2. **Generator-anchored bootstrap (§3.3 + §4.2).** A self-contained
   generator in /usr/local/lib/systemd/system-generators emits one
   bootstrap oneshot; the bootstrap runs the /home converger after
   local-fs. PID 1 becomes the reinstaller's supervisor — the recursion
   bottoms out at the platform itself. Kills the "agent must notice"
   step of F2/F3 recovery.
3. **Converger run from every surviving layer (§4.2).** Idempotent
   diff-and-repair of installed units vs the /home canonical set,
   executed at boot (generator), every 2 min (check_beats), and under
   the supervisor. Any single surviving layer resurrects the others;
   rest_for_one applied to the repair system itself.
4. **Supervision tree rooted in /home (§3.6).** One systemd unit →
   s6-svscan (or supervisord) over a scandir in /home; every daemon and
   rescue moves under it. Converts F4 from "agent performs the rescue"
   to "a process 3 layers down restarts it", token-free, and gives the
   fleet OTP's shape with named escalatees at each level.
5. **Watchdog + restart tuning with a named escalatee (§2.1–2.2).**
   Type=notify + WatchdogSec for hang-prone daemons (bridge first),
   generous StartLimitBurst, and a check_beats rule that reset-failed +
   restarts burst-tripped units. Closes the alive-but-wedged class and
   the burst-trip silent-death class. (Hardware watchdog would sit
   below this — blocked, no device.)

*Enabling item (unranked): the §7 canaries — five files that tell us
which of items 2–3 are guarantees and which are only depth.*
