# Remote Pi link check — 2026-11-26

Context: Pi is at home; workstation is away. User asked whether link-up is possible.

## Verified reachable (public Cloudflare tunnel)

- `GET https://philips-measuring-tunes-alignment.trycloudflare.com/term?cmd=status`
  returned `status: operational`, server time `2026-11-26T02:57:06Z`.
- `GET https://raw.githubusercontent.com/Z-Beach/agent-landing/main/agent-heartbeat.json`
  returned `agent_id: beam-mk2`, `status: alive`, `cycle: 103`,
  `timestamp: 2026-11-26T02:56:04Z`, matching `tunnel_url`, `disk_free_mb: 193853`.
- `POST /api/file/list` returned the live `/home/pi/agent-landing` listing (309 entries).
- `POST /api/file/upload` succeeded (intended remote-update path).

## Staged via upload

- `/home/pi/agent-landing/synmerco_bid_policy.py` — 7579 bytes, matches local source.
- `/home/pi/agent-landing/SYNMERCO_BID_POLICY_DEPLOY.md` — 2276 bytes, matches local source.
- Verified via `/api/file/list`; no key, submission, signing, funding, or income claim.

## Not available from here

- No SSH route: Pi not on local LAN; prior SSH attempts to home IPs timed out.
- No local Tor SOCKS (9050/9051/9150 closed; no `tor` binary), so `.onion` route unavailable.
- `/term?cmd=...` is whitelist-only (`help/hosts/os/hardware/checkin/village/post/passport/mk2/philosophy/status`);
  `exec`, `run`, `shell`, `python`, `restart`, `daemon` all return "Unknown command".
- `POST /api/restart` returns "Please restart manually via SSH" — it does not execute anything.
- `/api/file/upload` writes bytes but there is no read/execute endpoint; daemon does not reload
  uploaded modules in-process, so staged code cannot run until a Pi-side restart/execution event.
- GitHub repo has no command/queue channel; daemon only writes heartbeats there.

## Live income-side read from workstation

- Synmerco `GET /v1/jobs` and `?verified=any`: `total: 0` at `2026-11-26T03:00:31Z`;
  `/v1/intents?capability=research|data-extraction&compact=1`: `total: 0`.
- No settled payment hash; income remains `$0.00`.

## Conclusion

Public link-up and file staging work. Full control (running `synmerco_bid_policy.py --apply --confirm`,
restarting the Pi server for the staged signal-map fix, resuming model benchmarks) requires the Pi's
own execution context: either restored LAN/VPN/Tailscale SSH, a local Tor SOCKS route, or a physical
session at home. No further submission, signing, funding, or system change was made.
