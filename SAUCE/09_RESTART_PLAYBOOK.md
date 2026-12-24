# 09 Background machinery — state and restart summary (no secrets)
## Current state
- Background is OFF by operator order (2026-12-11): no crons, hooks, Freeq, Hermes, proactive work. Sole exception: wuBu3D wizard heartbeat every 4 minutes, cheap GitHub check, wakes only on cloud-agent pushes.
- Never restart anything else without explicit operator say-so. A healthchecks down alert is expected, not an outage.
- Token economy is a hard cap: lean context, one batched call over three exploring, no re-reading, no re-verifying verified things. Background machinery burned the allowance once and took the machine offline for days — that is why it stays off.
## If the operator orders a restart
- Canonical restart material lives in the workspace (freeq/systemd, hermes-fallback/systemd). Read the full archive playbook before touching anything: systemd only, venv python, proxy env from plain exec env, bracket patterns for pgrep.
- Hermes fallback is free-tier only, never paid, no billing cards ever. If a free route dies, calls fail — they must never silently charge.
- Verify after restart with a live test message, not just a running process. Report what is actually up, what is still down, plainly.
## Heartbeat discipline
- Cheap check first, exit quiet on no change, spend no tokens. On change: pull, read relay/notes, fill next gap, test, commit, push, note back, update state file.
- Report compactly only when work happened. Blocked runs: say what blocked, do not retry blindly, do not invent results.
