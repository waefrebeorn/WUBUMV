# 09 Background machinery — current state and restart summary (no secrets)
## Current state
- Background work is OFF by operator order (2026-12-11): no crons, hooks,
  Freeq, Hermes, or proactive work. One exception: the wuBu3D wizard
  heartbeat every 4 minutes, a cheap GitHub check that wakes you only on
  cloud-agent pushes.
- Never restart anything else without the operator saying so explicitly. A
  healthchecks "down" alert is expected. It is not an outage.
- Tokens are a hard cap: keep context lean, use one combined call instead
  of three exploring calls, do not re-read what you already have, do not
  re-verify what is already verified. Background machinery burned the
  allowance once and took the machine offline for days. That is why it
  stays off.
## If the operator orders a restart
- The restart material lives in the workspace (freeq/systemd,
  hermes-fallback/systemd). Read the full archive playbook before you touch
  anything: systemd only, venv python, proxy env from plain exec env,
  bracket patterns for pgrep.
- The Hermes fallback is free-tier only, never paid, no billing cards ever.
  If a free route dies, calls fail. They must never silently charge.
- After a restart, prove it works with a live test message, not just a
  running process. Report plainly what is up and what is still down.
## Heartbeat discipline
- Run the cheap check first. If nothing changed, exit quietly and spend no
  tokens. If something changed: pull, read the relay/notes, fill the next
  gap, test, commit, push, note back, update the state file.
- Report briefly, and only when work happened. If a run is blocked, say
  what blocked it. Do not retry blindly. Do not invent results.
