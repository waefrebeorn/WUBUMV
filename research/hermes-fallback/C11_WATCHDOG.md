# C11 Watchdog / Supervisor on a Headless Linux VM — Research Report

*Researched 2026-12-05. Sources are cited inline with the date read and whether they were checked in the live browser (`verified live`) or via the web index (`index`). Code skeletons are original, written for this report from the documented APIs cited.*

## Summary

**The single most important design decision: do not make the C program and systemd fight over the same job.**

- systemd is already a good supervisor: it restarts crashed processes (`Restart=`), enforces a start-rate limit (`StartLimitBurst=`), and kills hung ones if they stop sending watchdog pings (`WatchdogSec=` + `sd_notify`). Re-implementing all of that in C duplicates working machinery.
- What systemd cannot do is notice that *its own unit file was deleted from `/etc`*. That — plus "is the unit actually active?" — is the one job the C watchdog should own.
- So the recommended shape is **two layers**:
  1. **systemd supervises the gateway process** (restart, backoff on systemd 254+, watchdog heartbeat).
  2. **A small C watchdog, itself run as a systemd *user* unit from the home directory with lingering enabled, supervises the unit file**: every ~30 s it checks that `/etc/systemd/system/<gateway>.service` exists and matches the canonical copy in `$HOME`, reinstalls it atomically if not, runs `daemon-reload`, re-creates the enable symlink, and starts the unit if it is not active.
- Everything the watchdog needs — binary, canonical unit, state — lives under `$HOME`, which the mission states survives. `/tmp` and shell background jobs are not used for anything that must survive.
- If the gateway does not need root or a privileged port, run the gateway *itself* as a user unit too. Then nothing the watchdog does needs `sudo` at all, and an `/etc` wipe becomes almost irrelevant. If the gateway must be a system unit, the watchdog needs one narrow privilege path (a `sudoers` NOPASSWD rule for three exact commands, or a polkit rule) — a user process cannot write `/etc/systemd/system` unaided. This is the main unresolved deployment choice; see *Could not verify*.
- A direct `fork`/`exec`/`waitpid` supervision mode is still worth having in the same binary as a fallback (and is what Q1 is about), but it must be **either/or**: never let the C loop and systemd both start the same gateway — that is a double-start race.

Confidence: high on the API facts (systemd man pages, sd_notify man page, D-Bus interface page — all `index`, mutually consistent); `verified live` for the GitHub findings in §6.

---

## Findings

### 1. Process supervision in C: fork/exec/waitpid, backoff, zombies, signals, mature supervisors

#### The core inversion

Every working supervision system is built on one idea: **the service runs in the foreground as a direct child of the supervisor.** A traditional daemon forks, detaches, writes a pidfile and disappears; the starter then has no reliable handle on it, and the pidfile "goes stale the instant the process dies and the PID gets reused." Supervision flips it — the supervisor "learns about death from `wait(2)`, instantly and reliably, with the exit status, instead of polling a pidfile and hoping" (https://rodhat.com/tips/2026-07-25-supervision-without-systemd/, read 2026-12-05, `index`). Practical corollaries:

- The supervised program needs a foreground mode; a daemon that backgrounding itself is unmanageable under any supervisor.
- In a `run`-style script the last command must be `exec`, so the process being watched *is* the application, not a shell in front of it — otherwise signals go to the shell and the service becomes hard to kill (same source).
- Capture output through a pipe to a separate logger process (daemontools `multilog`, runit `svlogd`, s6 `s6-log`) rather than letting the child open log files: rotation becomes the logger's problem and no log is lost on restart. Under systemd, skip this entirely — write to stdout/stderr and let journald do it.

#### What each mature tool actually does, and what to copy

| Tool | Structure | Lesson worth copying | Leave out |
|---|---|---|---|
| daemontools (1997) | `svscan` scans a service directory; one `supervise` per service; control via a FIFO in the service dir; logger is a separate supervised service | One supervisor per service, tiny and single-purpose; service = a directory; control = writing to a FIFO, not signals from random tools | The whole directory/FIFO control surface for a single-service watchdog |
| runit | `runsv` ≈ `supervise`; `runsvdir` rescans the service dir every ~5 s; optional `finish` script gets the exit code (−1 if killed) and the low byte of the wait status; restarts after ~1 s | Pass exit status to a cleanup/decision hook; rescan/poll on a timer as well as reacting to events (https://wiki.gentoo.org/wiki/Runit, read 2026-12-05, `index`) | Running as PID 1; the stage 1/2/3 init scripts |
| s6 | `s6-svscan` + `s6-supervise`; supervisor is "a fully asynchronous state machine", the two long-running programs "do not even allocate heap memory" and their main files are under 500 lines; keeps a tally of recent deaths and can declare permanent failure on a pattern of deaths | Event-driven, never busy-polls ("supervision suites should not wake up unless notified"); death tally → give up instead of restarting forever (https://www.skarnet.org/software/s6/why.html, read 2026-12-05, `index`) | execline, s6-rc dependency database, the super-server toolbox — a whole ecosystem for one service |
| Monit | One daemon that **polls** on a cycle (`set daemon N`, ~120 s in many distro defaults, 30 s is a saner setting) checking pidfile, ports, HTTP, resources; runs configured start/stop programs; classic rule `if 5 restarts within 5 cycles then unmonitor` | Polling is simple and adequate at 5–30 s granularity; health checks should test *behaviour* (a port answering), not just existence; always configure a give-up rule (https://www.akamai.com/cloud/guides/monitoring-servers-with-monit/, https://bitcoinvps.cc/guides/monitoring/monit, both read 2026-12-05, `index`) | The config language, the embedded HTTP server, email alerting |
| tini / dumb-init | ~150 lines of C (tini) that spawn **one** child, forward signals, and reap zombies; tini `-s` registers as a child subreaper, `-g` signals the child's whole process group; dumb-init forwards to the process group and can rewrite signals | The complete list of PID-1 duties is short: forward signals, reap *every* child (including adopted orphans), exit with the child's status. If your watchdog is ever PID 1 in a container or namespace, call `prctl(PR_SET_CHILD_SUBREAPER, 1)` (https://raw.githubusercontent.com/krallin/tini/master/README.md, read 2026-12-05, `index`) | Nothing — this is the floor. A from-scratch supervisor smaller than tini's feature set is missing something |

#### The mechanics that bite

- **Reaping.** Loop `waitpid(-1, &st, WNOHANG)` until it returns ≤ 0 whenever `SIGCHLD` arrives. Standard signals do not queue: three children dying can produce one `SIGCHLD`, so a single `waitpid` per signal leaks zombies. Zombies cost no memory/CPU but each holds a PID slot; enough of them and `fork()` starts failing elsewhere (https://brf.sh/en/blog/konteynerde-pid1-problemi-zombi-surecler-init, read 2026-12-05, `index`).
- **Signal handlers do almost nothing.** Only async-signal-safe functions may be called in a handler (`write`, `kill`, `waitpid`, `_exit` are on the list; `printf`, `malloc`, `syslog` are not). Use `sigaction`, not `signal()`; flags shared with the main loop are `volatile sig_atomic_t`, or a C11 `atomic_int` between threads (https://kindatechnical.com/operating-systems/lesson-19-signals.html, read 2026-12-05, `index`).
- **Better than handlers: no handlers.** Block `SIGTERM/SIGINT/SIGHUP/SIGCHLD` at startup and read them from a `signalfd` inside a `poll()` loop, or use a self-pipe. Then signal handling is ordinary code — it can log, allocate, and call `systemctl` (https://nalar.dev/handle-linux-signals-in-event-loops-with-signalfd/, read 2026-12-05, `index`). `signalfd` is Linux-only, which is fine here.
- **Forwarding.** Forward `SIGTERM/SIGINT/SIGHUP` to the child. Decide child-only vs process group up front: signalling the group (`kill(-child_pid, sig)`, child put in its own group with `setpgid`/`setsid`) also reaches helpers the child spawned; child-only can leave those helpers running. On shutdown: `TERM`, wait a grace period (5–10 s), then `SIGKILL` the group.
- **`EINTR` discipline.** `poll`/`nanosleep` are never auto-restarted even with `SA_RESTART`; with the signalfd design this mostly goes away, but every blocking call in the loop still needs an `EINTR` retry or a deliberate "wake up and re-check state" path.
- **Backoff.** Never restart immediately in a tight loop. The pattern that works everywhere: start at 1 s, double per consecutive failure, add jitter (±20 %), cap at 60–300 s, and **reset to the starting value once the child has run stably** (e.g. ≥ 60 s). Cap total attempts in a window (systemd's default is 5 starts in 10 s; Monit's idiom is N restarts in M cycles) and then stop and log loudly rather than spin forever. This exact shape exists in the wild in C: slermes' cron port has `cron_scheduler_provider_backoff_wait_seconds` — "plain interval while healthy, doubling per consecutive failure, capped at 15 minutes" (see §6).

#### Skeleton 1 — direct supervision loop (fallback mode)

```c
#define _GNU_SOURCE              /* signalfd, prctl */
#define _POSIX_C_SOURCE 200809L
#include <errno.h>
#include <signal.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/prctl.h>
#include <sys/signalfd.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <poll.h>
#include <time.h>
#include <unistd.h>

static uint64_t now_ms(void) {           /* POSIX clock_gettime, not C11 */
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint64_t)ts.tv_sec * 1000u + (uint64_t)ts.tv_nsec / 1000000u;
}
static void sleep_ms(long ms) {
    struct timespec ts = { ms / 1000, (ms % 1000) * 1000000L };
    while (nanosleep(&ts, &ts) < 0 && errno == EINTR) { }
}

/* delay: 1s,2s,4s,... cap 60s, +/-20% jitter; reset after a stable run */
static long backoff_ms(int failures) {
    long d = 1000L << (failures > 6 ? 6 : failures);
    if (d > 60000L) d = 60000L;
    return d - d / 5 + (long)(rand() % (int)(2 * (d / 5) + 1));
}

int supervise(char *const child_argv[])
{
    prctl(PR_SET_CHILD_SUBREAPER, 1, 0, 0, 0);   /* adopt orphans, like tini -s */

    sigset_t mask;
    sigemptyset(&mask);
    sigaddset(&mask, SIGCHLD); sigaddset(&mask, SIGTERM);
    sigaddset(&mask, SIGINT);  sigaddset(&mask, SIGHUP);
    sigprocmask(SIG_BLOCK, &mask, NULL);         /* no handlers at all */
    int sfd = signalfd(-1, &mask, SFD_CLOEXEC);

    int failures = 0;
    for (;;) {
        uint64_t started = now_ms();
        pid_t pid = fork();
        if (pid == 0) {
            setpgid(0, 0);                       /* own group: we can signal the tree */
            sigprocmask(SIG_UNBLOCK, &mask, NULL);
            execvp(child_argv[0], child_argv);   /* foreground child, never daemonizes */
            _exit(127);
        }
        if (pid < 0) { sleep_ms(backoff_ms(failures++)); continue; }

        bool stop = false, child_dead = false;
        while (!child_dead && !stop) {
            struct pollfd pfd = { .fd = sfd, .events = POLLIN };
            if (poll(&pfd, 1, -1) < 0) { if (errno == EINTR) continue; break; }
            struct signalfd_siginfo si;
            if (read(sfd, &si, sizeof si) != (ssize_t)sizeof si) continue;
            if (si.ssi_signo == SIGCHLD) {
                int st; pid_t w;
                while ((w = waitpid(-1, &st, WNOHANG)) > 0) {  /* reap them ALL */
                    if (w == pid) {
                        child_dead = true;
                        fprintf(stderr, "child %ld exited: %s\n", (long)w,
                            WIFEXITED(st) ? "normal" : "signalled");
                    }               /* any other w: an adopted orphan, now reaped */
                }
            } else {                /* TERM/INT/HUP: forward, grace, then KILL */
                kill(-pid, (int)si.ssi_signo);
                if (si.ssi_signo == SIGTERM || si.ssi_signo == SIGINT) {
                    stop = true;
                    for (int i = 0; i < 50 && !child_dead; i++) {
                        int st; if (waitpid(pid, &st, WNOHANG) == pid) child_dead = true;
                        sleep_ms(100);
                    }
                    if (!child_dead) { kill(-pid, SIGKILL); waitpid(pid, NULL, 0); }
                }
            }
        }
        if (stop) return 0;
        if (now_ms() - started >= 60000) failures = 0;   /* stable run: reset */
        if (++failures >= 20) {                          /* give-up rule */
            fprintf(stderr, "giving up after %d fast failures\n", failures);
            return 1;
        }
        sleep_ms(backoff_ms(failures));
    }
}
```

Notes: `rand()` for jitter is fine here (not security); seed it once. In the recommended architecture this loop is *not* used for the gateway (systemd does it) — it is the fallback for running where systemd is unavailable, and the same structure serves for supervising any helper child.

---

### 2. systemd integration from C

#### A unit for a C daemon

```ini
# gateway.service — canonical copy kept in $HOME, installed to /etc/systemd/system/
[Unit]
Description=Messaging gateway daemon
After=network-online.target
Wants=network-online.target
StartLimitIntervalSec=300
StartLimitBurst=10

[Service]
Type=notify
NotifyAccess=main
ExecStart=/home/USER/gateway/gatewayd --foreground
WorkingDirectory=/home/USER/gateway
User=USER
Restart=on-failure
RestartSec=5s
# systemd 254+: replaces a fixed RestartSec with geometric growth
# RestartSteps=5
# RestartMaxDelaySec=5min
WatchdogSec=30s
EnvironmentFile=-/home/USER/gateway/gateway.env

[Install]
WantedBy=multi-user.target
```

Facts behind the choices:

- `Type=notify` means systemd waits for a `READY=1` notification via `sd_notify(3)` "or an equivalent call" before starting follow-up units; if `NotifyAccess=` is missing it is forced to `main` (https://www.freedesktop.org/software/systemd/man/247/systemd.service.html, read 2026-12-05, `index`).
- `StartLimitBurst=`/`StartLimitIntervalSec=` belong in `[Unit]`, count **starts** (manual ones too), and on tripping the unit goes `failed` with result `start-limit-hit`. Defaults are 5 starts / 10 s, which with the default `RestartSec=` of 100 ms trips almost instantly on a crash loop (https://www.hvr.biz/articles/topic.php?slug=systemd-start-limits-why-your-service-stopped-restarting, read 2026-12-05, `index`). A watchdog must therefore treat "start-limit-hit" as a state to clear (`systemctl reset-failed`) before starting, not just call `start` again.
- Fixed `RestartSec=` was systemd's only delay for years; **exponential backoff built in only arrived in systemd 254** as `RestartSteps=` + `RestartMaxDelaySec=` (delays grow geometrically from `RestartSec=` to the max over that many steps) (https://www.bigiron.cc/guides/retries-with-exponential-backoff-in-ops-scripts, read 2026-12-05, `index`). Check the VM's systemd version before relying on it.
- `ExecStart=` is not a shell line: no pipes, no redirection, no `~`, no `$HOME` expansion. Use absolute paths. Specifiers exist (`%h` = home directory) but in a **system** unit `%h`/`%u` are the *manager's* user — root — not the `User=` account (https://folio.gurgul.pro/linux/systemd-deep.html, read 2026-12-05, `index`). Write the real home path into the canonical unit at install time.

#### sd_notify, with and without libsystemd

With libsystemd: `#include <systemd/sd-daemon.h>`, link `-lsystemd` (or `pkg-config --libs libsystemd`), call `sd_notify(0, "READY=1")` and `sd_notify(0, "WATCHDOG=1")`. Passing `unset_environment=0` keeps `$NOTIFY_SOCKET` for later calls.

Without it — the protocol is deliberately trivial, and the man page itself says the algorithms "can easily be reimplemented in daemons if it is important to support this interface without using the reference implementation." Internally `sd_notify()` sends "a single datagram with the state string as payload to the AF_UNIX socket referenced in the $NOTIFY_SOCKET environment variable" (https://manpages.ubuntu.com/manpages/trusty/man3/sd_notify.3.html, read 2026-12-05, `index`). The details that matter (https://dev.to/lyraalishaikh/your-service-is-ready-when-it-says-so-practical-sdnotify-readiness-on-linux-38p8, read 2026-12-05, `index`):

- Payload is newline-separated `KEY=VALUE` lines in **one** datagram: `READY=1`, `STATUS=...`, `STOPPING=1`, `WATCHDOG=1`.
- If `$NOTIFY_SOCKET` is unset, the process is not under systemd: make the call a no-op and return success, so the same binary runs in a terminal.
- A leading `@` means the abstract namespace: the first byte of `sun_path` becomes `'\0'`.
- `WatchdogSec=`: "the watchdog is activated when the start-up is completed. The service must call sd_notify(3) regularly with `WATCHDOG=1`… If the time between two such calls is larger than the configured time, then the service is placed in a failed state and it will be terminated with SIGABRT (or the signal specified by WatchdogSignal=)"; the interval is handed to the process in `$WATCHDOG_USEC`, and the man page recommends pinging at **half** that interval (systemd.service man page above; sd_notify man page, read 2026-12-05, `index`).
- Ping **after real work completes**, not from a dumb timer thread: "a heartbeat fired by a timer proves the timer thread is alive, not that the worker is doing anything" (http://mituakter.com/dispatches/systemd-watchdogs-cgroups-v2-self-healing-services, read 2026-12-05, `index`). Keep `NotifyAccess=main` — widening to `all` lets any process in the cgroup forge `READY=1`/`WATCHDOG=1`.

#### Skeleton 2 — raw sd_notify watchdog ping (no libsystemd)

```c
#define _POSIX_C_SOURCE 200809L
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>

/* Send one notification datagram. Returns 0 on success AND when not
   running under systemd (NOTIFY_SOCKET unset), -1 on a real error. */
static int sd_notify_raw(const char *state)
{
    const char *addr = getenv("NOTIFY_SOCKET");
    if (!addr || !*addr) return 0;

    struct sockaddr_un sa; memset(&sa, 0, sizeof sa);
    sa.sun_family = AF_UNIX;
    size_t n = strlen(addr);
    if (n >= sizeof sa.sun_path) return -1;
    memcpy(sa.sun_path, addr, n + 1);
    socklen_t len = (socklen_t)(offsetof(struct sockaddr_un, sun_path) + n);
    if (sa.sun_path[0] == '@') { sa.sun_path[0] = '\0'; len++; } /* abstract */

    int fd = socket(AF_UNIX, SOCK_DGRAM | SOCK_CLOEXEC, 0);
    if (fd < 0) return -1;
    int rc = sendto(fd, state, strlen(state), MSG_NOSIGNAL,
                    (struct sockaddr *)&sa, len) < 0 ? -1 : 0;
    close(fd);
    return rc;
}

/* Call once after init:  sd_notify_raw("READY=1");
   Then, from the main work loop (after a unit of work, not a timer):
       if (watchdog_enabled) sd_notify_raw("WATCHDOG=1");
   watchdog_enabled / interval: parse $WATCHDOG_USEC at startup
   (microseconds); ping every WATCHDOG_USEC/2. If $WATCHDOG_USEC is
   unset, watchdog is off — never ping blindly. */
```

#### Checking another unit's state and acting on it, from C

Three ways, in the order you should prefer them for this job:

| Method | How | Cost / caveat |
|---|---|---|
| **Exec `systemctl`** (recommended for a small watchdog) | `fork`/`posix_spawn` the absolute path `/usr/bin/systemctl` with an argv array (never a shell string). `systemctl is-active --quiet UNIT` → exit 0 = active. `systemctl show -p ActiveState -p SubState -p Result --value UNIT` → parse stdout via a pipe. `systemctl show -p NRestarts -p ExecMainStatus …` for detail | One small process per check (every 30 s: irrelevant). Human output formats can change — `show -p … --value` and exit codes are the stable parts. Needs the same privilege as the action itself |
| **D-Bus via sd-bus (libsystemd)** | `sd_bus_default_system(&bus)`; Manager object at `/org/freedesktop/systemd1`, interface `org.freedesktop.systemd1.Manager`, methods `GetUnit(name)`, `LoadUnit(name)`, `StartUnit(name, mode)` → job path, `RestartUnit`, `Reload()` (= daemon-reload). Read `ActiveState` with `sd_bus_get_property_string(bus, "org.freedesktop.systemd1", unit_path, "org.freedesktop.systemd1.Unit", "ActiveState", …)`; unit path is the escaped name under `/org/freedesktop/systemd1/unit/` (`.` → `_2e`) (https://www.freedesktop.org/software/systemd/man/261/org.freedesktop.systemd1.html, read 2026-12-05, `index`) | No process spawn, can subscribe to `PropertiesChanged` instead of polling; but adds a libsystemd + D-Bus dependency, polkit still governs who may call `StartUnit` on the system bus, and the escaping/async job-completion handling is real code. For a *user* unit, talk to the user bus / user manager instead |
| **Read `/proc` / cgroup** | `systemctl show -p MainPID` once, then check `/proc/<pid>/…` | Weakest. A PID in a file or from another namespace may not be the process you think (see §4 and Traps). Useful only as a cross-check, never as the source of truth |

Rule of thumb: **ask systemd about systemd's units.** `systemctl is-active` already accounts for the unit being loaded, failed, activating, etc.; re-deriving that from `/proc` reintroduces every pidfile failure mode.

#### Skeleton 3 — unit-state check + start via systemctl (no shell)

```c
#define _POSIX_C_SOURCE 200809L
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

/* Run systemctl with argv (no shell). If out != NULL, capture stdout
   (truncated to outsz-1). Returns the exit code, or -1 on spawn error. */
static int run_systemctl(char *const args[], char *out, size_t outsz)
{
    int pipefd[2] = { -1, -1 };
    if (out && pipe(pipefd) < 0) return -1;
    pid_t pid = fork();
    if (pid == 0) {
        if (out) { dup2(pipefd[1], STDOUT_FILENO); close(pipefd[0]); close(pipefd[1]); }
        execv("/usr/bin/systemctl", args);   /* absolute path, fixed argv */
        _exit(127);
    }
    if (pid < 0) return -1;
    if (out) {
        close(pipefd[1]);
        size_t used = 0; ssize_t r;
        char buf[256];
        while ((r = read(pipefd[0], buf, sizeof buf)) > 0)
            if (used + 1 < outsz) {
                size_t take = (size_t)r < outsz - 1 - used ? (size_t)r : outsz - 1 - used;
                memcpy(out + used, buf, take); used += take;
            }
        close(pipefd[0]);
        if (outsz) out[used] = '\0';
    }
    int st; while (waitpid(pid, &st, 0) < 0) { if (errno != EINTR) return -1; }
    return WIFEXITED(st) ? WEXITSTATUS(st) : -1;
}

/* true if the unit's ActiveState is "active" */
static bool unit_active(const char *unit)
{
    char state[64];
    char *args[] = { "systemctl", "show", "-p", "ActiveState",
                     "--value", (char *)unit, NULL };
    if (run_systemctl(args, state, sizeof state) != 0) return false;
    state[strcspn(state, "\n")] = '\0';
    return strcmp(state, "active") == 0;
}

/* daemon-reload, clear a start-limit failure, then start */
static int unit_heal_start(const char *unit)
{
    char *reload[] = { "systemctl", "daemon-reload", NULL };
    char *reset[]  = { "systemctl", "reset-failed", (char *)unit, NULL };
    char *start[]  = { "systemctl", "start", (char *)unit, NULL };
    if (run_systemctl(reload, NULL, 0) != 0) return -1;
    run_systemctl(reset, NULL, 0);           /* harmless if not failed */
    return run_systemctl(start, NULL, 0);
}
/* D-Bus equivalents, for reference: Manager.Reload(),
   Manager.StartUnit(unit, "replace"), property Unit.ActiveState. */
```

---

### 3. Self-healing unit reinstall

#### Detecting the problem

Two detectors, belt and braces — use both:

1. **Poll with `stat()` every cycle (primary).** Every 30 s: `stat("/etc/systemd/system/gateway.service")`. Missing (`ENOENT`) → reinstall. Present → compare with the canonical copy: size + a cheap content hash (or byte compare — unit files are a few hundred bytes, just read both and `memcmp`). Polling is unfashionable but it cannot lose events, survives the watched directory being deleted and recreated, and at 30 s costs nothing. This is the Monit lesson (§1).
2. **`inotify` on the directory (fast path, optional).** Watch `/etc/systemd/system` — the *directory*, never the file (a file watch dies with the file). `inotify_init1(IN_CLOEXEC|IN_NONBLOCK)`, `inotify_add_watch(fd, dir, IN_DELETE|IN_MOVED_FROM|IN_MOVED_TO|IN_CREATE|IN_CLOSE_WRITE|IN_ATTRIB)`, filter events by `name == "gateway.service"`, and on any hit simply run the same check as the poll (https://manpages.ubuntu.com/manpages/trusty/man7/inotify.7.html, read 2026-12-05, `index`). Treat inotify purely as "check now instead of in 30 s": events can overflow the queue, and if the platform wipes the whole directory the watch itself is removed (`IN_DELETE_SELF`/`IN_IGNORED`) — the poll is what guarantees recovery.

Also check the **enable symlink** (`/etc/systemd/system/multi-user.target.wants/gateway.service` → `../gateway.service`): a wipe that removes it leaves the unit present but not started at boot. Re-create it (or run `systemctl enable`, which also does the right thing for `[Install]` sections with `Also=`/`Alias=`).

And note the subtle state: if the file is deleted *while the unit is loaded*, the service keeps running and `is-active` still says active — systemd only notices on reload/restart. That is why the watchdog checks the **file** separately from the **state**.

#### Reinstalling correctly

- Copy from the canonical file in `$HOME` (e.g. `$HOME/watchdog/units/gateway.service`).
- Write to a **temporary file in the destination directory**, `fchmod` it `0644`, `fsync`, `rename()` over the target, `fsync` the directory. Rename within one filesystem is atomic — a crash mid-install leaves the old file or the new file, never half a file; the fsyncs are what make it survive power loss rather than just process death (https://kindatechnical.com/operating-systems/lesson-71-journaling-crash-consistency.html, https://0xkiire.com/crash-consistency-fsync-rename/, both read 2026-12-05, `index`). Never copy via a temp in `/tmp`: different filesystem → `rename` fails with `EXDEV`, and `/tmp` may not survive anyway.
- Ownership/mode for a system unit: `root:root 0644`. If the watchdog runs as a user it cannot do this step at all — see the privilege note below.
- Then, in order: `daemon-reload` → re-enable (symlink) → `reset-failed` → `start` if not active (Skeleton 3). Reload *before* start, or systemd starts the stale/missing definition it has in memory.

#### Skeleton 4 — the reinstall path

```c
#define _POSIX_C_SOURCE 200809L
#include <errno.h>
#include <fcntl.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#include <sys/stat.h>
#include <unistd.h>

static bool write_all(int fd, const char *buf, size_t len) {
    while (len) {
        ssize_t w = write(fd, buf, len);
        if (w < 0) { if (errno == EINTR) continue; return false; }
        buf += w; len -= (size_t)w;
    }
    return true;
}

/* Install `canonical` (in $HOME) as `target` (/etc/systemd/system/x.service),
   atomically, mode 0644. Caller must have write permission on the
   destination directory (root, or the sudo helper — see text). */
static int install_unit(const char *canonical, const char *target)
{
    char canon[8192]; ssize_t clen;
    int in = open(canonical, O_RDONLY | O_CLOEXEC);
    if (in < 0) return -1;
    clen = read(in, canon, sizeof canon); close(in);
    if (clen <= 0) return -1;

    /* cheap "already identical?" check: size + memcmp via the poll loop
       normally runs first; omitted here for brevity — reinstalling an
       identical file is harmless but causes a needless daemon-reload. */

    char tmp[4096];
    if (snprintf(tmp, sizeof tmp, "%s.tmp.%ld", target, (long)getpid())
            >= (int)sizeof tmp) return -1;
    int out = open(tmp, O_WRONLY | O_CREAT | O_TRUNC | O_CLOEXEC, 0644);
    if (out < 0) return -1;
    bool ok = write_all(out, canon, (size_t)clen)
           && fchmod(out, 0644) == 0
           && fsync(out) == 0;
    if (close(out) < 0) ok = false;
    if (!ok || rename(tmp, target) < 0) { unlink(tmp); return -1; }

    /* make the rename itself durable: fsync the containing directory */
    char dir[4096];
    if (snprintf(dir, sizeof dir, "%s", target) >= (int)sizeof dir) return -1;
    char *slash = strrchr(dir, '/'); if (slash) *slash = '\0';
    int dfd = open(dir, O_RDONLY | O_DIRECTORY | O_CLOEXEC);
    if (dfd >= 0) { fsync(dfd); close(dfd); }
    return 0;
}
/* After install_unit() succeeds:
     unit_heal_start("gateway.service");            // Skeleton 3
   plus ensure the enable symlink exists:
     /etc/systemd/system/multi-user.target.wants/gateway.service
         -> ../gateway.service        (or run: systemctl enable gateway)
*/
```

#### Which home for the watchdog survives an /etc wipe better?

| Pattern | Where it lives | Survives `/etc` wipe? | Survives reboot? | Privilege needed | Weakness |
|---|---|---|---|---|---|
| Boot-time oneshot "installer" unit in `/etc/systemd/system` (`Type=oneshot`, `ExecStart=…/install-units`, `WantedBy=multi-user.target`) | `/etc` | **No — it is itself wiped.** It heals other units only on boots where it still exists | Yes, while it exists | Root (it is a system unit) | Single point of failure is in exactly the directory that gets wiped; also only heals at boot, not mid-run |
| System timer + oneshot in `/etc` (periodic reinstall) | `/etc` | No, same problem | Yes | Root | Same |
| **User unit + linger (recommended)** | `~/.config/systemd/user/watchdog.service`, `WantedBy=default.target`; linger flag is a file in `/var/lib/systemd/linger/` | **Yes** — nothing it needs is in `/etc`. The user manager is started at boot by logind "and kept around after logouts" when lingering is on (https://everpod.ai/guides/systemd-user-service-linger-ai-agent, read 2026-12-05, `index`) | Yes | None to *run*; **but** writing `/etc/systemd/system` + system `daemon-reload`/`start` needs root — a narrow `sudoers` NOPASSWD rule or polkit rule, or make the gateway a user unit too | If the platform also wipes `/var/lib/systemd/linger` or disables linger, boot start is lost — the watchdog should re-check `loginctl show-user $USER -p Linger` and log loudly if it is off. Without linger the user manager stops ~10 s after the last session ends (https://www.bigiron.cc/guides/letting-users-run-daemons-systemd-user-services-lingering-and-port-rules, read 2026-12-05, `index`) |
| `systemd.path` unit watching for the unit file | `/etc` (or user dir) | No if in `/etc`; a *user* `.path` unit inherits the user-unit advantages | Yes | Same as its service | `PathExists=` fires while the file *exists* — expressing "fire when missing" needs a trick (watch a sentinel, or invert in the service); path units are inotify-based with trigger rate limits. Simpler to poll in C (freedesktop systemd.path man page, read 2026-12-05, `index`) |
| cron `@reboot` / crontab in home | crontab spool is in `/var/spool`, script in `$HOME` | Mostly | Yes | cron's own | No supervision between boots, no restart on crash, environment is minimal; a fallback, not a design |

**Verdict:** the watchdog belongs in a **user unit with linger enabled**, with its binary and canonical units in `$HOME`. Add the `/etc` oneshot installer as a *second*, independent layer if you have root at install time — it costs nothing and covers the case where linger was turned off — but never rely on it alone, because it lives in the blast radius.

Privilege options for the system-unit case, best first:
1. Make the gateway a user unit as well → no privilege needed anywhere. (Only blocked by: needs a port < 1024 — fixable with `AmbientCapabilities=CAP_NET_BIND_SERVICE` in the user unit or `sysctl net.ipv4.ip_unprivileged_port_start` — or needs to run as another user / access root-owned files.)
2. `sudoers.d` rule allowing the user to run exactly: `/usr/bin/systemctl daemon-reload`, `/usr/bin/systemctl start gateway.service`, `/usr/bin/systemctl reset-failed gateway.service`, `/usr/bin/systemctl enable gateway.service`, and one root-owned install helper (a tiny root-owned script/binary that copies a *named* canonical file to a *fixed* destination — never a general `cp`). The watchdog then calls `sudo -n /usr/bin/systemctl …` (absolute paths, `-n` so it fails instead of prompting).
3. A polkit rule allowing that user to manage that one unit via D-Bus. More moving parts; only worth it if you are already using the D-Bus path.

---

### 4. Heartbeat and liveness files, flock single-instance, PID files

#### Heartbeat by file mtime

Pattern: the supervised process periodically updates a status file in a **persistent** directory (`$HOME/watchdog/status/gateway.heartbeat` — not `/tmp`, not `/run`, both of which are volatile/tmpfs on most systems); the watchdog `stat()`s it and compares `st_mtime` with now.

```c
/* producer (in the gateway, or a helper thread after real work): */
static void heartbeat_touch(const char *path) {
    int fd = open(path, O_WRONLY | O_CREAT | O_CLOEXEC, 0644);
    if (fd >= 0) close(fd);                    /* close alone may not bump mtime */
    utimensat(AT_FDCWD, path, NULL, 0);        /* NULL times = now */
}

/* checker (in the watchdog): */
static bool heartbeat_fresh(const char *path, long max_age_sec) {
    struct stat st;
    if (stat(path, &st) < 0) return false;     /* missing = not fresh */
    return (time(NULL) - st.st_mtime) <= max_age_sec;
}
```

Improvements and caveats:

- **Write content, not just a timestamp.** Put a counter and the writer's PID in the file and update it with the atomic-replace pattern of §3. `mtime` alone can be fooled by clock steps (NTP moving wall time backwards makes a dead service look fresh; forwards makes a live one look dead). A counter that must *increase* between two checks is immune to clock games. If you must use time, compare monotonic-to-monotonic: have the writer store `CLOCK_MONOTONIC` + the boot ID from `/proc/sys/kernel/random/boot_id`, and reject heartbeats from a previous boot.
- Decide what a stale heartbeat *means* before wiring it to a restart: stale → the process is hung, not dead, so the restart path is `systemctl restart` (or kill, then start), and it needs the same backoff/give-up rules as crash restarting or a flapping gateway will be restarted every cycle forever.
- This is the file-based equivalent of `WatchdogSec=` (§2). Prefer `WatchdogSec=` when systemd supervises the gateway — it is checked by PID 1, not by a process that can itself be dead. Use the file heartbeat for the one thing systemd cannot see: end-to-end proof that the gateway did real work (e.g. "last message relayed at …"), checked by the watchdog and reported, not necessarily acted on automatically.

#### Single instance with flock

```c
/* At watchdog startup, before anything else. Keep lock_fd open for
   the life of the process; never unlink the lock file. */
static int lock_fd = -1;
static bool take_single_instance_lock(const char *path) {
    lock_fd = open(path, O_RDWR | O_CREAT | O_CLOEXEC, 0644);
    if (lock_fd < 0) return false;
    if (flock(lock_fd, LOCK_EX | LOCK_NB) < 0) return false;  /* already running */
    dprintf(lock_fd, "%ld\n", (long)getpid());               /* informational */
    return true;   /* kernel releases the lock on ANY exit, incl. SIGKILL */
}
```

Why this and not a pidfile check: the lock is held by the kernel on the open file description and is released automatically when the process dies *however* it dies, so a stale lock file is harmless — the next instance can lock it. A pidfile alone does not prevent two instances, "because a crashed daemon leaves a stale file behind. A lock on the pid file does: the kernel releases it automatically when the process dies." Also note `flock()` locks are shared across `fork()` (they belong to the open file description), while POSIX `fcntl()` locks are not inherited — take the lock before forking children, or use `flock` (https://www.devstack.it.com/article/writing-a-linux-daemon, read 2026-12-05, `index`). Two rules: open the lock file under `$HOME` (persistent, and the directory must not be cleaned), and **never delete the lock file** while running — deleting and recreating it creates a second inode that a second instance can lock happily.

The same trick is the right mutex between the watchdog's poll cycle and any manual run of its `--install` mode.

#### PID files and their failure modes

Treat a pidfile as a *hint for humans*, never as authority:

1. **Stale file** — process died, file remains; `kill(pid, 0)` then signals an innocent… no, worse:
2. **PID reuse** — the number now belongs to a different process; killing it kills the wrong thing. Mitigation if you must use one: also record the process start time (`/proc/<pid>/stat` field 22) and the executable path, and verify all three before signalling. Linux ≥ 5.3 offers `pidfd_open()`, which pins the *process*, not the number.
3. **Check-then-act race** — the process exits and the PID is reused between your check and your `kill`.
4. **Namespace mismatch** — the PID was written inside a container/PID namespace and means something else (or nothing) outside it (see Traps).
5. **Who wrote it?** — a pidfile written by a wrapper script contains the wrapper's PID, not the daemon's.

If systemd manages the gateway, none of this is needed: `systemctl show -p MainPID` asks the manager, which tracked the process from `fork`.

---

### 5. C11 discipline for this kind of systems code

#### What is ISO C11 and what is not

| Facility | ISO C11? | Notes for this project |
|---|---|---|
| `<stdatomic.h>`, `_Atomic`, memory orders | Yes | Optional in C11 — check `__STDC_NO_ATOMICS__`. Use for flags shared between threads; for signal-handler flags `volatile sig_atomic_t` is the portable classic |
| `<threads.h>` (`thrd_create`, `mtx_t`, `cnd_t`) | Yes, **optional** | Check `__STDC_NO_THREADS__`. glibc only gained it in 2.28; musl has it. Most Linux systems code uses pthreads instead — either is fine, do not mix them in one program without a reason (C11 feature list: https://www.staroceans.org.s3-website-us-east-1.amazonaws.com/wiki/A/C11_(C_standard_revision), read 2026-12-05, `index`) |
| `timespec_get()` / `TIME_UTC` | Yes | Only `TIME_UTC` is required to work. It is wall time — wrong tool for measuring intervals (clock steps). Use POSIX `clock_gettime(CLOCK_MONOTONIC, …)` for backoff/heartbeat intervals |
| `_Static_assert`, `_Generic`, `_Alignas/_Alignof`, `<stdint.h>`, `snprintf`, Annex K bounds-checking (`*_s`) | Yes (Annex K optional and widely *not* implemented in glibc) | Do not rely on `strcpy_s` etc. on Linux |
| `fork`, `execvp`, `posix_spawn`, `waitpid`, `kill`, `sigaction`, `poll`, `nanosleep`, `clock_gettime`, `stat`, `fsync`, `rename`, `flock`, `utimensat`, `getpwuid_r`, sockets | **No — POSIX** | Exposed by defining `_POSIX_C_SOURCE 200809L` (POSIX.1-2008) before any include (glibc feature-test manual: https://sourceware.org/glibc/manual/latest/html_node/Feature-Test-Macros.html, read 2026-12-05, `index`) |
| `signalfd`, `inotify`, `prctl(PR_SET_CHILD_SUBREAPER)`, `pidfd_open`, abstract `AF_UNIX` sockets, `sd_notify` protocol | **No — Linux / systemd only** | Need `_GNU_SOURCE` for some declarations. Fine to use: the target is one Linux VM, but keep them behind clearly named functions (`linux_signalfd_open()`, …) so the POSIX core stays readable |

#### Compiler flags

```make
CC      = cc
CFLAGS  = -std=c11 -D_POSIX_C_SOURCE=200809L -D_GNU_SOURCE \
          -O2 -Wall -Wextra -Wpedantic \
          -D_FORTIFY_SOURCE=3 -fstack-protector-strong \
          -fPIE
LDFLAGS = -pie -Wl,-z,relro,-z,now
# build:  $(CC) $(CFLAGS) watchdog.c -o watchdog $(LDFLAGS)
# ship:   strip watchdog
```

- **`-std=c11` alone will hide the POSIX declarations this program lives on.** Strict ISO mode switches glibc out of its default feature profile; functions then appear "implicitly declared" or vanish. This exact bug is documented in the wild: distiller-c11's build history records "*-std=c11 without a feature-test macro hides the POSIX declarations this tree actually uses. clock_gettime, strtok_r, termios and ioctl*" and fixed it by centralising flags in one `tools/flags.sh` (§6). Define the feature macros in the build flags *and/or* at the top of every `.c` file before includes — belt and braces, and keep them in exactly one place in the Makefile.
- `-D_FORTIFY_SOURCE=3` needs optimisation on; it turns common `strcpy`/`sprintf` overflows into compile-time or runtime aborts.
- Development builds: add `-fsanitize=address,undefined -g` as a separate target, never in the shipped binary.

#### Static vs dynamic, size and footprint

Measured reference points for trivial programs: a stripped static hello-world is ~600 KB with glibc and ~7 KB with musl (https://sta.li/faq/, read 2026-12-05, `index`); a dynamic glibc binary is ~15–20 KB on disk because libc is shared. Realistic expectations for this watchdog (a few thousand lines, no libsystemd if you use raw `sd_notify` + `systemctl` exec):

| Build | Disk size (stripped, order of magnitude) | RSS at runtime | Notes |
|---|---|---|---|
| Dynamic glibc (`-O2`, stripped) | 20–60 KB | ~1–3 MB (most of it shared libc pages) | **Recommended default.** Gets libc security fixes from the OS; runs only on this VM anyway |
| Static glibc (`-static`) | 700 KB–1 MB | ~1 MB, unshared | The linker warns that `getaddrinfo`/`getpwuid` "in statically linked applications requires at runtime the shared libraries from the glibc version used for linking" — glibc's NSS loads modules with `dlopen` at runtime, so a static glibc binary is *not* fully self-contained (https://www.ssdnodes.com/learn/portable-linux-binaries-glibc-musl, read 2026-12-05, `index`). Avoid `getpwuid`/DNS in a static build, or accept the caveat |
| Static musl (`musl-gcc -static`) | 50–200 KB | < 1 MB | The clean way to get a truly portable static binary; musl has no NSS. Worth it only if the binary must run on a different/older distro than it was built on |

Contrast: slermes, the C11 reimplementation in §6, produced a **33 MB** binary with 4,978 objects — that is what a whole agent costs; a watchdog should be three orders of magnitude smaller, and if it is not, something has gone wrong. Either way, memory footprint is a non-issue on any VM that can run a messaging gateway; choose dynamic glibc for maintainability unless portability forces musl-static.

#### Safe string and path handling

- No `strcpy/strcat/sprintf/gets`, ever. Use `snprintf` and **check its return value** (`>= (int)sizeof buf` means truncation — treat as an error, not a shorter path). `strncpy` does not guarantee NUL-termination and zero-fills the whole buffer (slow); if you want `strlcpy` semantics, glibc only added it in 2.38 — slermes carries its own `hermes_strlcpy` for exactly this reason (§6).
- Fixed `PATH_MAX` buffers are a convention, not a guarantee (a path can exceed it; `realpath` can return longer). For this program, paths are built from a known home directory plus fixed suffixes, so: build with `snprintf` into a 4 KB buffer, fail loudly on truncation, and never build paths from untrusted input.
- **Home directory:** do not trust `$HOME` alone, and never use `~` (nothing expands it outside a shell). Resolve in this order: explicit config/argv → `getenv("HOME")` → `getpwuid_r(getuid())->pw_dir`. This is a real-world failure, not a theoretical one: slermes had three copies of its home-dir function, two of which "hard-coded a `/root` fallback when HOME was unset… so those TUs resolved the wrong home directory" (§6). One canonical function, used everywhere.
- Open files relative to a directory fd (`openat`) where a path is used repeatedly, and prefer operating on fds (`fstat`, `fchmod`) over re-opening by name — it removes check-then-open races.
- All external commands are exec'd with an argv array and an absolute path (Skeleton 3). No `system()`, no `popen()`, no shell strings anywhere in the program: that removes quoting bugs and shell-injection in one move.

---

### 6. GitHub user `waefrebeorn` — slermes and distiller-c11 (verified live, 2026-12-05)

Checked directly in the browser: the user page (124 public repositories), both repository front pages, and both `src/` listings including their commit messages. Individual `.c` file bodies were **not** read line-by-line; where a claim below rests on a file name or a commit message rather than file contents, it says so.

#### slermes — https://github.com/waefrebeorn/slermes

What it actually is:

- A fork of `NousResearch/hermes-agent` described as a "Pure C11 reimplementation of Hermes Agent — no Python, no C++, no interpreter. Single native binary." Language: C. 10 stars, 1 fork. The commit count (53,659) is mostly inherited upstream history: the branch is 4,618 commits ahead of and 33,036 commits behind upstream.
- **It is roughly half finished, by its own README.** The live status block on the front page reads: PORTED 21,129 / 49,699 (42.5 %), REAL_GAP 28,532 (57.4 %). The README also warns that its scanner count "is a pointer to work, never a verdict" and that a stricter audit scores placeholder bodies of the form `(void)x; return 0;` as placeholders, not implementations. Treat any individual module as *possibly a stub* until you have read and tested it.
- Entry point is `src/main.c`; the binary dispatches on argv — interactive CLI by default, plus `gateway`, `cron`, `setup`, `init`, `doctor`, `update`, `acp`, `mcp-serve [port]`, `api-server [port]`, `--tui`, `--json`, `--session`, `--profile`, `--eval`. First run resolves its home as `$SLERMES_HOME` → `~/.slermes` → `~/.hermes` and loads `.env` from there. Linux build deps include `libssl-dev`, `libwayland-dev`, `libxkbcommon-dev` — it is a full agent with a desktop GUI, not a utility library.
- **Licence warning:** "Waefrebeorn Umbrella License v3.0 — custom source-available license. Not OSI-approved, not FSF-approved" (README). Copying code into another project needs a licence decision; copying *patterns* does not.

Reusable for a watchdog project — specific, named pieces (from the `src/` listing and its commit messages, `verified live`):

| Piece | What it is | Reuse value |
|---|---|---|
| `src/hermes_posix_compat.c` — `hermes_spawn_detached(argv, log_path)` | Detached spawn: `setsid`, stdin from the null device, stdout+stderr appended to a log file (Windows side uses `DETACHED_PROCESS`). The commit notes a real bug it caught: handles must be inheritable or the child gets no stdout | Directly relevant process-spawning pattern; the closest thing in either repo to a process helper |
| `src/cron/scheduler_provider.c` — `cron_scheduler_provider_backoff_wait_seconds(interval, consecutive_failures)` | Exponential backoff: plain interval while healthy, doubling per consecutive failure, capped at 15 min | Exactly the §1 backoff shape, already in C11 |
| `include/hermes_util_str.h` + `src/util_str.c` — `hermes_strlcpy()`, `hermes_home_dir()` | `strlcpy` replacement (179 `strncpy` call sites converted to it) and the one canonical home resolver: `HERMES_HOME` → `SLERMES_HOME` → `HOME/.hermes` → `./.hermes`. Earlier duplicate copies omitted the env vars and hard-coded a `/root` fallback | Both the helper and the cautionary tale (§5) |
| `lib/libpath/path.c` — `path_rename_replace()` | One shared implementation of atomic replace (temp file + rename), after it was found that 17 call sites each did it their own way and the Windows/POSIX semantics differed | The §3 install pattern, as a library function |
| `include/hermes_clock.h` — `clock_now_ms()` | Monotonic millisecond clock (`gettimeofday`/`GetTickCount64` per platform), extracted after two identical copies were found in the gateway code | Trivial but shows the house style: small shared headers |
| `src/hermes_logging.c`, `src/hermes_error.c`, `src/file_ops.c`, `src/slermes_home.c`, `src/gateway_probe.c`, `src/hermes_startup_watchdog.c` | Files exist with these names in `src/` | **Not verified beyond existing.** Their contents were not read; in particular, despite its name, there is no evidence `hermes_startup_watchdog.c` does systemd watchdog/`sd_notify` work — do not assume it |
| Build system | `Makefile` + `build/config.mk` using `-D_GNU_SOURCE`; one commit mentions a produced **33 MB** binary and 4,978 objects in `build/objects.mk` | A scale reference (§5), and confirmation that feature-test macros matter in this codebase too |

What is **not** there (from the full `src/` top-level listing): no supervisor loop, no `sd_notify`/systemd module, no `flock` single-instance helper, no inotify unit-watcher as a separable component. The gateway code is an agent gateway (chat platforms), not a process supervisor. Net assessment: **borrow the four small helpers/patterns above after reading them; do not treat slermes as a source of supervision code, and do not link against it.**

#### distiller-c11 — https://github.com/waefrebeorn/distiller-c11

What it actually is:

- "C11 reimplementation of the Distiller One e-ink SDK — dither/pack/image/compose/eink, 5/5 tests on CM4, 3.13 ms/frame." 81 commits, 0 stars, 0 forks; C 57.5 %, Makefile 33.9 %. Same Waefrebeorn Umbrella License v3.0.
- README: modules are "all self-contained, opaque structs, C11 only"; builds with `gcc -std=c11 -O2 -Wall -Wextra` with zero warnings and ASan/UBSan clean; CMake build available; "No third-party dependencies. Pure C11 + POSIX (pthread for the SAM monitor thread)."
- `src/` contains only e-ink domain code: `ai/`, `apps/gallery/`, `codec/`, `compose/`, `dither/`, `eink/`, `hw/`, `image/`, `io/`, `neon/`, `pack/`, `port/`, `ui/`. **There is no argument-parsing, logging, file-helper or process-helper library in it** — nothing a watchdog could reuse directly.
- Two transferable *practices*, both from commit messages on the `src/` listing (`verified live`):
  1. `tools/flags.sh` holds the single compiler-flag set for the whole tree, after two build scripts disagreed — and the flags themselves were the bug: "-std=c11 without a feature-test macro hides the POSIX declarations this tree actually uses" (see §5).
  2. `src/io/netpbm.c` — one file-writer (`netpbm_write_pgm()`/`netpbm_write_pbm()`) replacing three hand-rolled copies, "each with its own idea of the header". Same lesson as slermes' `path_rename_replace`: one implementation of each file operation.
  3. `tools/menu_launch_task.c` (mentioned in an `hw/` commit) is a small worker that stops a monitor, runs a child process, and restarts the monitor — a process hand-over pattern, but it is a device-menu tool, not a general supervisor.

Net assessment for Q6: **the reusable yield is small and specific** — from slermes: detached spawn, a backoff function, `strlcpy` + home resolution, atomic rename, a millisecond clock. From distiller-c11: nothing but build discipline. Neither repo contains supervision, systemd, `sd_notify`, locking, or unit-repair code that could be lifted, and both are under a custom non-OSI licence with (for slermes) a self-declared ~57 % unported remainder.

---

## Recommended architecture

```
                        ┌──────────────────────────────────────────────┐
  boot                  │ logind (linger: /var/lib/systemd/linger/USER) │
  ───────────────────►  │ starts the user manager at boot               │
                        └───────────────┬──────────────────────────────┘
                                        │ starts (WantedBy=default.target)
                                        ▼
  $HOME/watchdog/       ┌──────────────────────────────────────────────┐
    watchdog  (binary)  │ C WATCHDOG  (user unit: watchdog.service)     │
    watchdog.service    │  - flock single-instance lock in $HOME        │
    units/              │  - every 30 s (+ inotify fast path):          │
      gateway.service ──┼──►  1. stat /etc/systemd/system/gateway.service
        (canonical)     │        missing or differs -> install_unit()  │
    status/             │        (temp+fsync+rename, 0644 root:root*)  │
      gateway.heartbeat │     2. enable symlink missing -> re-create    │
                        │     3. systemctl daemon-reload (if installed) │
                        │     4. not active -> reset-failed + start     │
                        │     5. heartbeat file stale -> log; restart   │
                        │        only under backoff/give-up rules       │
                        └───────────────┬──────────────────────────────┘
                                        │ systemctl (or sudo -n systemctl*)
                                        ▼
                        ┌──────────────────────────────────────────────┐
                        │ systemd (PID 1, system manager)               │
                        │  gateway.service: Type=notify, Restart=       │
                        │  on-failure, RestartSec/RestartSteps,         │
                        │  WatchdogSec=30s, StartLimitBurst             │
                        └───────────────┬──────────────────────────────┘
                                        │ fork/exec, WATCHDOG=1 pings
                                        ▼
                        ┌──────────────────────────────────────────────┐
                        │ GATEWAY DAEMON (foreground, --foreground)     │
                        │  READY=1 after init; WATCHDOG=1 after each    │
                        │  unit of work; touches heartbeat file with    │
                        │  a counter after each relayed message         │
                        └──────────────────────────────────────────────┘
   * the two starred steps need root if gateway.service is a system unit:
     either make the gateway a user unit too (no root anywhere), or grant
     one narrow sudoers NOPASSWD rule / a root-owned install helper.
```

**Division of labour, in one paragraph.** systemd restarts the gateway when it crashes, spaces the restarts out, kills it when its watchdog pings stop, and starts it at boot. The C watchdog does only what systemd cannot: it notices the unit file (or its enable symlink) has been wiped, puts it back from the canonical copy in `$HOME`, reloads systemd, clears any start-limit failure, and starts the unit; and it watches a work-level heartbeat file for the "process alive but doing nothing" case. The watchdog itself is kept alive by the user manager + linger, which lives outside `/etc`. Nothing depends on `/tmp`, a login session, or a background shell job.

**Build/ship checklist**

1. One C file (or a few) compiled with the §5 flags; dynamic glibc; stripped; installed to `$HOME/watchdog/watchdog` with the canonical units beside it.
2. `watchdog --install` mode: writes its own user unit, runs `systemctl --user daemon-reload && systemctl --user enable --now watchdog.service`, checks `loginctl enable-linger $USER` state and prints what to run if it is off.
3. First run also installs the gateway unit (system or user, per the privilege decision) — after that, the loop maintains it.
4. Logging: plain lines to stderr (journald captures them under the user unit) plus a small append-only log file in `$HOME/watchdog/` for the times systemd itself is the problem. Timestamp with wall time for humans, monotonic for intervals.
5. Test the actual failure modes before trusting it: `kill -9` the gateway; delete the unit and the wants symlink mid-run; `systemctl stop` the gateway (watchdog must respect an *intentional* stop — check for a "down" marker file in `$HOME/watchdog/` that an operator touches, the daemontools `down`-file idea, or check `systemctl is-enabled`/unit `Result` — decide this explicitly, or the watchdog will fight the operator); reboot the VM; disable linger and reboot again.

---

## Traps that bite in practice

1. **PID namespaces hide processes from `ps` and `/proc`.** `/proc` shows only the processes in your PID namespace: "ps inside a container only shows container processes — it's reading a namespace-scoped /proc", and the same process has a different PID in each ancestor namespace (https://www.onenoughtone.com/learning-path/operating-systems/learning/namespaces-and-cgroups/2, read 2026-12-05, `index`). On a VM where part of the stack runs in containers (or with `hidepid=2` on `/proc`, which hides other users' processes entirely), a watchdog that concludes "gateway not running" from `ps`/`/proc` scanning will start a second copy. Ask systemd (`is-active`, `MainPID`) instead; compare namespace IDs (`readlink /proc/self/ns/pid`) if you must cross-check.
2. **`~` and `$HOME` expand to the wrong place under sudo and systemd.** Under `sudo`, the environment is rebuilt: a measured `sudo env` shows `HOME=/root` with the original preserved only in `SUDO_HOME=/home/deployer` (https://www.simplified.guide/sudo/sudo-secure-path-change, read 2026-12-05, `index`) — and some sudo policies instead keep the caller's HOME, so you cannot rely on either behaviour. In a system unit, `%h` is root's home, not the `User=` account's. And slermes shipped this bug for real: duplicate home-dir helpers hard-coding a `/root` fallback (§6). Rule: resolve the target user's home **once**, from `getpwuid_r`, write absolute paths into unit files, and never let a path pass through a shell or a specifier.
3. **Proxy environment is not inherited by units.** A variable exported in your shell "is copied only to that shell's children. The cron daemon and systemd (PID 1) were started at boot and are not children of your shell at all", and `sudo` "deliberately throws most of the inherited environment away" (https://www.sparkproxy.io/blog/proxy-env-vars-ignored-sudo-cron-systemd, read 2026-12-05, `index`). A measured systemd service environment contained none of the user's `.bashrc`, `.profile`, or `/etc/environment` values (https://www.hvr.biz/articles/topic.php?slug=systemd-service-environment-variables-bashrc-environmentfile, read 2026-12-05, `index`). So a gateway that needs `http_proxy`/`https_proxy`/`no_proxy` works in your SSH session and silently goes direct (or fails) as a service. Fix it in the unit: `Environment=` lines or an `EnvironmentFile=` in `$HOME` — remembering that in a unit file `%` starts a specifier, so a percent-encoded proxy password must be written `%%`.
4. **Deleting a unit file does not stop the service, and adding one does not load it.** systemd works from its in-memory copy until `daemon-reload`. A watchdog that only checks `is-active` will miss a wipe for days; one that only checks the file will "fix" a unit systemd has not loaded. Check both, reload after installing.
5. **Start-limit lockout looks like a dead service.** After `StartLimitBurst` starts in the interval, systemd refuses further starts (`start-limit-hit`) even though the binary is fine. Any automated starter must `reset-failed` first (Skeleton 3).
6. **`Type=notify` without `READY=1` is a hang, not a start.** If the gateway (or a wrapper script that scrubs the environment, e.g. `env -i …`) never sends the notification, systemd waits, then kills it on timeout. Keep `NOTIFY_SOCKET` intact through any wrapper — the wrapper must `exec`.
7. **The enable symlink is a separate file that can be wiped separately.** Unit present ≠ unit enabled. Check `multi-user.target.wants/` (system) or `default.target.wants/` (user) too.
8. **inotify watches die with the thing watched.** Watch the directory, handle `IN_IGNORED`, and keep the stat poll as the guarantee (§3).
9. **Two supervisors, one service.** If the C watchdog both `systemctl start`s the gateway and has a fork/exec fallback, a timing overlap runs two gateways. One mode, chosen by config, with the flock held across the decision.
10. **Fighting the operator.** A watchdog that restarts whatever is not active makes `systemctl stop` useless during maintenance. Provide a down-marker (`$HOME/watchdog/gateway.down`): if present, the watchdog logs and does nothing. (This is daemontools' `down` file, and runit's.)
11. **`/tmp` and `/run` are not storage.** Both are commonly tmpfs and are cleared at boot (and `/tmp` may be cleaned mid-run by `systemd-tmpfiles`). Lock files, heartbeats, canonical units: `$HOME` only — which is also what the mission requires.
12. **Clock steps fake heartbeat results.** NTP stepping wall time makes mtimes lie in both directions. Prefer a counter in the heartbeat file (§4).

---

## Could not verify

- **The privilege path for writing `/etc/systemd/system` from a user-level watchdog cannot be settled from the web** — it depends on this VM's sudoers/polkit configuration, which the mission does not describe. The report gives the three options (§3); the requesting agent must pick one, or decide the gateway can be a user unit (preferred).
- **The VM's systemd version** is unknown, so whether `RestartSteps=`/`RestartMaxDelaySec=` (254+) are available could not be confirmed. The unit in §2 works without them (fixed `RestartSec=`).
- **slermes file contents:** only the repository front page, README, and `src/` directory listing (including commit messages) were read live. Claims about `hermes_spawn_detached`, `cron_scheduler_provider_backoff_wait_seconds`, `hermes_strlcpy`, `hermes_home_dir`, and `path_rename_replace` rest on those commit messages and file names, not on reading the function bodies. Nothing in either repo was compiled or run.
- **No source was found that benchmarks this exact watchdog design** (user-unit watchdog repairing a system unit); the architecture is a composition of the documented pieces cited, not a copied reference design.
- Whether the platform deployment that wipes `/etc` also touches `/var/lib/systemd/linger/` or `~/.config/systemd/user/` is unknowable from outside; the design assumes, per the mission, that home-directory storage survives.

## Sources

All read 2026-12-05. `verified live` = read in the research browser; `index` = read via web search results.

Process supervision
- https://rodhat.com/tips/2026-07-25-supervision-without-systemd/ — foreground-child model, runit walkthrough (`index`)
- https://wiki.gentoo.org/wiki/Runit — runsv/runsvdir/finish semantics (`index`)
- https://www.skarnet.org/software/s6/why.html — s6 design criteria (`index`)
- https://skarnet.org/lists/supervision/2723.html — s6 vs runit (`index`)
- https://raw.githubusercontent.com/krallin/tini/master/README.md — tini: reaping, forwarding, subreaper, process-group kill (`index`)
- https://sumguy.com/tini-vs-dumb-init-vs-docker-init/ — tini vs dumb-init comparison (`index`)
- https://brf.sh/en/blog/konteynerde-pid1-problemi-zombi-surecler-init — PID 1 duties, zombie/pids-limit failure (`index`)
- https://www.akamai.com/cloud/guides/monitoring-servers-with-monit/ — Monit poll cycle, pidfile checks (`index`)
- https://bitcoinvps.cc/guides/monitoring/monit — Monit restart give-up rule, behaviour probes (`index`)
- https://kindatechnical.com/operating-systems/lesson-19-signals.html — sigaction, async-signal-safety, sig_atomic_t (`index`)
- https://nalar.dev/handle-linux-signals-in-event-loops-with-signalfd/ — signalfd pattern (`index`)

systemd
- https://manpages.ubuntu.com/manpages/noble/man3/sd_pid_notify.3.html — sd_notify assignments, WATCHDOG=1, NOTIFY_SOCKET datagram (`index`)
- https://dev.to/lyraalishaikh/your-service-is-ready-when-it-says-so-practical-sdnotify-readiness-on-linux-38p8 — raw NOTIFY_SOCKET protocol, abstract socket, no-libsystemd client (`index`)
- http://mituakter.com/dispatches/systemd-watchdogs-cgroups-v2-self-healing-services — WatchdogSec practice, ping after work (`index`)
- https://www.freedesktop.org/software/systemd/man/247/systemd.service.html — Type=, WatchdogSec=, NotifyAccess=, Restart= (`index`)
- https://man.archlinux.org/man/systemd.service.5 — systemd.service, current (`index`)
- https://www.freedesktop.org/software/systemd/man/261/org.freedesktop.systemd1.html — D-Bus Manager API: GetUnit/StartUnit/Reload, unit objects (`index`)
- https://www.hvr.biz/articles/topic.php?slug=systemd-start-limits-why-your-service-stopped-restarting — StartLimitBurst/Interval, start-limit-hit (`index`)
- https://www.bigiron.cc/guides/retries-with-exponential-backoff-in-ops-scripts — RestartSteps/RestartMaxDelaySec (systemd 254+) (`index`)
- https://www.digitalocean.com/community/tutorials/understanding-systemd-units-and-unit-files — unit search paths and precedence (`index`)
- https://kindatechnical.com/linux-administration/systemd-drop-ins-overrides-unit-precedence.html — /etc > /run > /usr/lib, drop-ins (`index`)
- https://everpod.ai/guides/systemd-user-service-linger-ai-agent — linger mechanics, /var/lib/systemd/linger (`index`)
- https://www.bigiron.cc/guides/letting-users-run-daemons-systemd-user-services-lingering-and-port-rules — user services, linger, session stop behaviour (`index`)
- https://www.freedesktop.org/software/systemd/man/249/systemd.path.html — path units, PathExists/PathChanged (`index`)
- https://folio.gurgul.pro/linux/systemd-deep.html — %u/%h are the manager's user (`index`)

Files, locking, durability
- https://www.devstack.it.com/article/writing-a-linux-daemon — locked pidfile, flock vs fcntl across fork (`index`)
- https://manpages.ubuntu.com/manpages/trusty/man7/inotify.7.html — inotify API and event masks (`index`)
- https://kindatechnical.com/operating-systems/lesson-71-journaling-crash-consistency.html — temp+fsync+rename+fsync-dir (`index`)
- https://0xkiire.com/crash-consistency-fsync-rename/ — same pattern, C code (`index`)

C11 and linking
- http://www.staroceans.org.s3-website-us-east-1.amazonaws.com/wiki/A/C11_(C_standard_revision) — C11 features and optional parts (`index`)
- https://sourceware.org/glibc/manual/latest/html_node/Feature-Test-Macros.html — _POSIX_C_SOURCE values (`index`)
- https://sta.li/faq/ — static binary sizes, glibc vs musl (`index`)
- https://www.ssdnodes.com/learn/portable-linux-binaries-glibc-musl — static glibc NSS warning, musl static (`index`)

Traps
- https://www.sparkproxy.io/blog/proxy-env-vars-ignored-sudo-cron-systemd — proxy vars lost under sudo/cron/systemd, measured (`index`)
- https://www.hvr.biz/articles/topic.php?slug=systemd-service-environment-variables-bashrc-environmentfile — what environment a service actually gets, measured (`index`)
- https://www.simplified.guide/sudo/sudo-secure-path-change — `sudo env` showing HOME=/root, SUDO_HOME (`index`)
- https://www.onenoughtone.com/learning-path/operating-systems/learning/namespaces-and-cgroups/2 — PID namespaces and /proc scoping (`index`)

GitHub (all `verified live`, 2026-12-05)
- https://github.com/waefrebeorn — user page: 124 repos, pinned slermes description
- https://github.com/waefrebeorn/slermes — README, parity status (42.5 % ported / 57.4 % real gap), argv dispatch, home resolution, licence
- https://github.com/waefrebeorn/slermes/tree/main/src — src/ listing and commit messages naming hermes_spawn_detached, backoff function, hermes_strlcpy, hermes_clock.h, path_rename_replace, 33 MB binary
- https://github.com/waefrebeorn/distiller-c11 — README: e-ink SDK, build flags, no third-party deps, licence
- https://github.com/waefrebeorn/distiller-c11/tree/main/src — src/ module list; commit messages for tools/flags.sh feature-macro lesson, io/netpbm.c, menu_launch_task
