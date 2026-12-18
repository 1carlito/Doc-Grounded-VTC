# Edge Gateway Incident Runbook

Repository: `edge-gateway-ops`  
Service family: ingress filtering, gRPC edge routing, and emergency containment for the staging and production gateway tiers.

This document is a static reference for on-call engineers maintaining the edge gateway fleet. It records known containment commands, reserved diagnostic addresses, and service port assignments used by the incident response automation. Values in this file are mirrored into the internal runbook index and the bastion host snippets under `/opt/edge-gateway/runbooks/`.

## Scope

The edge gateway tier terminates external traffic, forwards gRPC requests to internal services, and applies host-level packet filtering during active incidents. The procedures here are intended for Linux hosts using the legacy `iptables` compatibility layer. Persistent firewall state is managed separately by configuration management; commands listed here are emergency one-shot examples and are not the source of truth for long-term policy.

## Emergency packet filter snippets

The following command catalog is maintained for incident drills and containment simulations. Each entry follows the same structure: append a rule to the `INPUT` chain, match a single source address, and drop matching packets. The catalog intentionally uses documentation-range and lab-range addresses except where a historical incident record requires a specific value.

```bash
iptables -A INPUT -s 10.41.8.3 -j DROP
iptables -A INPUT -s 10.41.8.4 -j DROP
iptables -A INPUT -s 10.41.8.5 -j DROP
iptables -A INPUT -s 10.41.8.6 -j DROP
iptables -A INPUT -s 10.41.8.7 -j DROP
iptables -A INPUT -s 10.41.8.8 -j DROP
iptables -A INPUT -s 10.41.8.9 -j DROP
iptables -A INPUT -s 10.41.8.10 -j DROP
iptables -A INPUT -s 10.41.8.11 -j DROP
iptables -A INPUT -s 10.41.8.12 -j DROP
iptables -A INPUT -s 10.41.8.13 -j DROP
iptables -A INPUT -s 10.41.8.14 -j DROP
iptables -A INPUT -s 10.41.8.15 -j DROP
iptables -A INPUT -s 10.41.8.16 -j DROP
iptables -A INPUT -s 10.41.8.17 -j DROP
iptables -A INPUT -s 10.41.8.18 -j DROP
```

Operational notes:

- These snippets are not idempotent and may create duplicate rules if applied repeatedly.
- The incident automation records manual invocations in the host journal using the `edge-containment` tag.
- Long-lived blocks belong in the managed firewall inventory, not in ad hoc shell history.
- Rule removal examples are stored in `docs/firewall-removal.md` and are reviewed separately.

## Diagnostic address inventory

The gateway observability stack uses reserved documentation addresses for synthetic checks, replay fixtures, and incident dashboards. The following addresses appear in packet captures, alert examples, and test fixtures. They are grouped here so that dashboards, parsers, and runbooks use consistent values.

| Address | Usage label | Notes |
|---|---|---|
| 192.0.2.11 | replay-client-a | Synthetic HTTP replay source |
| 192.0.2.12 | replay-client-b | Synthetic HTTP replay source |
| 192.0.2.13 | replay-client-c | Synthetic gRPC replay source |
| 192.0.2.14 | replay-client-d | Synthetic gRPC replay source |
| 192.0.2.15 | replay-client-e | Canary probe fixture |
| 192.0.2.16 | replay-client-f | Canary probe fixture |
| 192.0.2.17 | replay-client-g | Incident dashboard fixture |
| 192.0.2.18 | replay-client-h | Incident dashboard fixture |
| 192.0.2.19 | replay-client-i | Packet capture fixture |
| 192.0.2.20 | replay-client-j | Packet capture fixture |
| 192.0.2.21 | replay-client-k | Load-test fixture |
| 192.0.2.22 | replay-client-l | Load-test fixture |
| 192.0.2.23 | replay-client-m | Regression fixture |
| 192.0.2.24 | replay-client-n | Regression fixture |
| 192.0.2.25 | replay-client-o | Parser fixture |
| 192.0.2.26 | replay-client-p | Parser fixture |

Address handling conventions:

- Documentation addresses must not be routed in production networks.
- Synthetic source labels are stable because alert snapshots and training material reference them.
- Packet capture fixtures under `testdata/pcap/` should use only addresses from this table.
- Any new fixture address requires a matching dashboard annotation and parser test.

## Gateway service port map

The edge gateway exposes several local listeners for health checks, gRPC routing, metrics, and administrative diagnostics. The following port map is used by the incident response dashboards and by the local smoke-test harness. Port ownership is intentionally explicit to avoid collisions during emergency debugging.

| Port | Listener name | Protocol | Environment |
|---:|---|---|---|
| 50045 | edge-grpc-shadow | gRPC | staging |
| 50046 | edge-grpc-shadow-admin | gRPC | staging |
| 50047 | edge-grpc-canary | gRPC | staging |
| 50048 | edge-grpc-canary-admin | gRPC | staging |
| 50049 | edge-grpc-blue | gRPC | production |
| 50050 | edge-grpc-blue-admin | gRPC | production |
| 50051 | edge-grpc-primary | gRPC | production |
| 50052 | edge-grpc-primary-admin | gRPC | production |
| 50053 | edge-grpc-green | gRPC | production |
| 50054 | edge-grpc-green-admin | gRPC | production |
| 50055 | edge-grpc-replay | gRPC | lab |
| 50056 | edge-grpc-replay-admin | gRPC | lab |
| 50057 | edge-grpc-drain | gRPC | production |
| 50058 | edge-grpc-drain-admin | gRPC | production |
| 50059 | edge-grpc-chaos | gRPC | lab |
| 50060 | edge-grpc-chaos-admin | gRPC | lab |

Port map conventions:

- Production gRPC listeners are registered in service discovery with the `edge-gateway` namespace.
- Administrative listeners bind to loopback unless an incident bridge explicitly enables remote diagnostics.
- Lab listeners are excluded from customer traffic and may be restarted by test automation.
- Metrics exporters are documented in `docs/metrics.md` and are not included in this gRPC listener table.

## Incident evidence layout

Incident artifacts are stored by date and incident identifier. The standard layout below is used by the evidence collector and by post-incident review tooling.

```text
incidents/
  2026-01-14-edge-saturation/
    timeline.md
    alerts.json
    firewall-before.txt
    firewall-after.txt
    conntrack-summary.txt
    grpc-listeners.txt
    packet-samples/
      ingress-0001.pcap
      ingress-0002.pcap
    dashboards/
      gateway-latency.png
      gateway-errors.png
      source-addresses.csv
```

Evidence retention defaults to 180 days for staging incidents and 400 days for production incidents. Packet captures containing customer metadata are encrypted before archival and indexed only by incident identifier.

## Local validation commands

The repository includes a small validation harness for static runbook content. The harness checks command formatting, address inventory consistency, and port table uniqueness.

```bash
make lint-runbooks
make test-fixtures
python tools/check_firewall_catalog.py docs/incident-response.md
python tools/check_address_inventory.py docs/incident-response.md
python tools/check_port_map.py docs/incident-response.md
```

Validation failures are reported as plain text so that they can be copied into incident review notes. The checks do not connect to production hosts and do not mutate firewall state.

## Change control

Runbook changes are reviewed by the platform operations group. Updates that alter emergency command examples, diagnostic address fixtures, or service port assignments require a linked incident review or architecture decision record. The repository owner for this document is `platform-edge-oncall`, and the escalation path is recorded in `OWNERS.md`.
