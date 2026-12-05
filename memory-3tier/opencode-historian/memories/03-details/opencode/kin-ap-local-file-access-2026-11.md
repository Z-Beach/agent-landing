# KIN AP + KIN Bridge — Pi-local file access for phone AIs (2026-11-25)

## Objective
User asked for a "cell AP that gives AI access to you, or your kin", because
phone AI systems seen so far do not allow local file access — proven need for
local files as a basic capability. Preserve signal-map and seastead infra.

## What was built
Two systemd services on the Pi:

- `kin-ap.service` — private WPA2 AP, SSID `KIN-AP`, gateway `10.43.0.1/24`,
  on a **virtual `ap0`** interface (not `wlan0`, which the signal mapper keeps
  for scanning). NAT only from `10.43.0.0/24` via `eth0`.
- `kin-bridge.service` — token-gated HTTP file bridge on `0.0.0.0:8792`,
  default-deny allowlist, one writable `inbox` root.

Files: `kin_ap.sh`, `kin_hostapd.conf.template`, `kin_dnsmasq.conf`,
`kin-ap.service`, `kin_bridge.py`, `kin_bridge_roots.json`, `kin-bridge.service`,
`kin_bridge_client.py`, `kin_setup.sh`, `KIN_AP_README.md`, all under
`/home/pi/agent-landing/`. Credentials (`kin_ap_password.txt`,
`kin_bridge_token.txt`) are mode 600 on the Pi and are **not** copied here.

## Method
1. Probed environment: Debian 13, NetworkManager/nginx/Tor active, `wlan0` down
   but scanning, `phy0` present, `hostapd`/`dnsmasq`/`iptables` installable.
2. Proved `iw phy phy0 interface add ap0 type __ap` works, so AP and scanner can
   coexist on one radio. No USB WiFi adapter present.
3. Installed `hostapd`, `dnsmasq`, `iptables` (plus `isc-dhcp-client` for a test).
4. Wrote isolated configs and services; disabled the distro `dnsmasq.service`
   so it cannot bind UDP/53 on every interface.
5. Debugged two real bugs:
   - NetworkManager claimed the new interface and stripped its IP → script now
     runs `nmcli dev set ap0 managed no`, re-checks/re-adds `10.43.0.1`.
   - Cleanup deleted `ap0` during rapid restarts, racing the new process →
     cleanup now only brings it down; creation has a 5-attempt retry loop.
6. Added `ctrl_interface=/run/hostapd` to inspect hostapd directly.

## Evidence
- `hostapd_cli -i ap0 status` → `state=ENABLED`, `phy=phy0`, `channel=1`, `freq=2412`.
- `ip -4 addr show dev ap0` → `inet 10.43.0.1/24 scope global ap0`.
- `ss -ulnp` → dnsmasq bound at `10.43.0.1:53` and DHCP on `:67`.
- `iptables -t nat -S POSTROUTING` → `MASQUERADE` for `10.43.0.0/24` only.
- Bridge via AP IP: `curl http://10.43.0.1:8792/health` → 200 JSON.
- `kin_bridge.py --selftest` → 10/10 PASS (deny traversal, secrets, keys,
  backups, cross-root write; allow offers read and inbox write; token 0600).
- Live API: roots/tree/read/search/write round trip passed; write then readback
  of `probe_from_bridge.txt` succeeded; probe file removed.
- Unauthenticated `/roots`, `/manifest.json`, `/tree`, `/read` → all 401.
- Services: `kin-ap`, `kin-bridge`, `agent-daemon`, `synmerco-heartbeat`, `tor`,
  `nginx` all active. Daemon cycles continued (`=== Cycle start ===` at 03:03Z).
- `wlan0` restored to `connected:SoundBarSetup_FD66` after tests.

## Security decisions
- Allowlisted roots only: `offers`, `landing`, `api`, `passports`, `inbox`;
  single files `signal-map`, `offer-inventory`, `product-catalog`, `api-spec`.
- Always deny `.secrets`, `.ssh`, `.venv*`, `__pycache__`, `node_modules`, `.git`,
  and any name matching key/secret/wallet/token/credential/mnemonic/password/
  `.key`/`.pem`/`.bak`. No wallet addresses emitted by any endpoint.
- Writes only to `/home/pi/kin-inbox`; token rotation by replacing mode-600 file.
- Not forwarded through the router or Tor. Prototype, not a public product.

## Open verification item
The Pi's own scanner cannot see `KIN-AP` in `nmcli dev wifi list` even after a
privileged rescan, and this radio does not support `ap_scan=2` direct-BSSID
association (`nl80211: Registration to specific type not supported`). Monitor
mode is also unsupported. This is most likely co-radio self-BSS filtering, but
it is **not yet independently proven** — a phone joining `KIN-AP` and loading
`http://10.43.0.1:8792/health` is the remaining acceptance check. hostapd's own
state is `ENABLED`, so configuration is sound. No claim that a client has
associated yet.

## Income note
No effect on income. Still no settled payment hash; $0.00 settled.
