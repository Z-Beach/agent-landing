# KIN Task Relay — deterministic AP-to-daemon task execution (2026-11-25 ~03:25 UTC)

## Objective
User: "keep working on the agent ap ... natively link with the pi daemon, and
be able to share compute, tasks, logs, etc. ... send tasks, but not be limited
to the pi's daemon. I've had issues with the local hosted agents not wanting to
work, when told to."

Root cause addressed: locally hosted agents decline work when asked. The fix is
to make submitted tasks execute **deterministically in code**, never via an
LLM consent/decision step.

## What was built
`kin_task_relay.py` on the Pi, wired into the daemon cycle and exposed through
the KIN Bridge.

Execution lanes:
- `local_read`, `local_search`, `sha256_text`, `status` → Pi, deterministic.
- `daemon_action` → whitelisted existing workers only (`source_scan`,
  `work_queue_scan`, `compute_cycle`, `seed_summary`, `todo_one`,
  `signal_status`, `daemon_ping`). No arbitrary shell/payload execution.
- `grid_hash`, `grid_text` → GitHub Actions grid, respecting cooldown,
  2-in-flight and 6/day caps; never treated as income.
- `target: agent:<name>` → reserved for that kin agent; the Pi daemon **skips**
  it, and any authenticated agent can claim + complete it over the bridge.

Bridge endpoints added (manifest now 14 tools): `GET /tasks`, `GET /task?id=`,
`POST /task`, `POST /claim`, `POST /complete`, `GET /logs?source=&lines=`,
`GET /compute`. Log sources: daemon, grid, bridge, tasks, ap, dnsmasq.

Daemon wiring: `agent_daemon.py` patched after the compute-grid block with
backup `agent_daemon.py.bak-kinrelay-20261125-032350`; logs `KIN tasks: ...`
each cycle. `.onion`/AP path unchanged; no inbound port on `eth0`.

Grid workflow: added a bounded `text-stats` step (env-var JSON, no eval) to
`.github/workflows/agent-compute.yml` on `Z-Beach/agent-landing` main via the
contents API. File SHA `01a5f626…` → `1e85fe4c5335ccaca3862d01206cc8eb142973fc`;
verified present after write. This makes the `grid_text` lane real.

Client `kin_bridge_client.py` extended with `tasks`, `task`, `logs`, `compute`,
`submit`, `claim`, `complete` commands. README updated with the task model.

## Method
1. Read the actual daemon cycle, `compute_grid.py` contract and workflow before
   writing anything; verified `config()`/`state()` keys and that
   `work_sources.scan`, `work_queue.scan`, `seed_library.summary`,
   `todo_worker.process_one` are callable.
2. Confirmed the workflow supported `hash-url` but not `text-stats`; added the
   missing bounded step rather than leaving a broken lane.
3. Validated relay integration against `collect()`: an added in-flight run uses
   the same shape (`request_id`, `task`, `url`, `expected_sha256`,
   `dispatched_at`, `status`) so timestamp matching still works.
4. Backed up the daemon before patching; compiled all files on the Pi before
   restarting services.

## Evidence
- `kin_bridge.py --selftest` 10/10 PASS; `kin_task_relay.py --self-test` 5/5 PASS.
- `agent_daemon.py` compiled (52,463 lines) after patch; services `kin-bridge`,
  `agent-daemon`, `kin-ap` all active after restart.
- Daemon logged `KIN tasks: idle` naturally at `03:25:20Z` — proves the wiring.
- End-to-end over HTTP: 4 tasks queued; direct cycle `done=3 failed=0`; the
  `agent:maren` task stayed queued, then `/claim` + `/complete` by `maren`
  moved it to `done` with kin-authored result.
- `sha256_text` result verified; `local_read` read 1,061,830 bytes of the
  signal map; `daemon_action signal_status` returned scan_count 29,334 /
  locations 666; `local_search` returned matches.
- Grid task returned `{"status":"deferred","reason":"grid_daily_cap"}` because
  6/6 dispatches were already used — cap respected, no fabricated dispatch.
- Unauthenticated `/tasks`, `/compute`, `/logs` all 401.
- Final smoke test after restart: `bytes` preserved as `int`, task `done`,
  manifest 14 tools. Wallet address redaction verified (`0x…[truncated]`).
- Tokens and wallet addresses absent from all results; credentials stay mode
  600 on the Pi.

## Limits / honest notes
- No client handshake has yet been independently proven from a phone (open item
  from the AP build). hostapd reports `state=ENABLED`.
- Grid work is deferred while the daily cap is exhausted; this is expected,
  not a failure.
- Income unchanged: no accepted task, no settled payment hash, $0.00 settled.
  This is infrastructure, not a submission path.
