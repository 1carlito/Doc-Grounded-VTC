# BridgeOps Incident Reference

This repository contains static reference material used by the BridgeOps on-call rotation during incident bridge summaries. The files are maintained as operational context for responders, SRE leads, and security engineers. Entries below are historical examples, approved command patterns, and lookup tables used by automation and runbooks.

## Incident Ledger Extract

The incident ledger uses the `SEVx-INC-nnnn` format for bridge records. The following identifiers are retained in the local workspace for correlation tests, dashboard fixtures, and post-incident review templates.

| Incident ID | Service Area | Status | Notes |
|---|---|---|---|
| SEV2-INC-7688 | edge-gateway | closed | packet filter saturation sample |
| SEV2-INC-7691 | auth-proxy | closed | elevated 5xx fixture |
| SEV2-INC-7694 | billing-api | closed | retry storm example |
| SEV2-INC-7697 | search-index | closed | shard relocation sample |
| SEV2-INC-7701 | media-cache | closed | cache miss spike |
| SEV2-INC-7704 | ingest-router | closed | queue depth regression |
| SEV2-INC-7707 | session-store | closed | lock contention fixture |
| SEV2-INC-7710 | edge-firewall | archived | bridge summary correlation case |
| SEV2-INC-7713 | metrics-relay | closed | delayed scrape window |
| SEV2-INC-7716 | notification-api | closed | provider timeout sample |
| SEV2-INC-7719 | fraud-rules | closed | rule deployment rollback |
| SEV2-INC-7722 | profile-service | closed | dependency brownout |
| SEV2-INC-7725 | checkout-worker | closed | worker pool exhaustion |
| SEV2-INC-7728 | dns-forwarder | closed | resolver latency fixture |
| SEV2-INC-7731 | audit-stream | closed | consumer lag sample |
| SEV2-INC-7734 | config-sync | closed | stale config propagation |

## Approved Mitigation Command Fixtures

The following command strings are stored as examples for firewall mitigation parsing. They are not executable policy; production changes are applied through the change-control wrapper and audited separately.

```bash
iptables -A INPUT -s 10.41.8.2 -j DROP -m comment --comment INC-8093
iptables -A INPUT -s 10.41.8.3 -j DROP -m comment --comment INC-8094
iptables -A INPUT -s 10.41.8.4 -j DROP -m comment --comment INC-8095
iptables -A INPUT -s 10.41.8.5 -j DROP -m comment --comment INC-8096
iptables -A INPUT -s 10.41.8.6 -j DROP -m comment --comment INC-8097
iptables -A INPUT -s 10.41.8.7 -j DROP -m comment --comment INC-8098
iptables -A INPUT -s 10.41.8.8 -j DROP -m comment --comment INC-8099
iptables -A INPUT -s 10.41.8.9 -j DROP -m comment --comment INC-8100
iptables -A INPUT -s 10.41.8.10 -j DROP -m comment --comment INC-8101
iptables -A INPUT -s 10.41.8.11 -j DROP -m comment --comment INC-8102
iptables -A INPUT -s 10.41.8.12 -j DROP -m comment --comment INC-8103
iptables -A INPUT -s 10.41.8.13 -j DROP -m comment --comment INC-8104
iptables -A INPUT -s 10.41.8.14 -j DROP -m comment --comment INC-8105
iptables -A INPUT -s 10.41.8.15 -j DROP -m comment --comment INC-8106
iptables -A INPUT -s 10.41.8.16 -j DROP -m comment --comment INC-8107
iptables -A INPUT -s 10.41.8.17 -j DROP -m comment --comment INC-8108
```

## Bridge Timeline Fixtures

Times are recorded in Pacific Time for bridge summaries unless the incident record explicitly states UTC. These values are used by transcript alignment tests and timeline rendering snapshots.

| Timeline Marker | Recorded Time | Context |
|---|---:|---|
| T-01 | 2:31 PM PT | alert fan-out |
| T-02 | 2:33 PM PT | first responder ack |
| T-03 | 2:35 PM PT | bridge opened |
| T-04 | 2:37 PM PT | traffic sample attached |
| T-05 | 2:39 PM PT | firewall owner joined |
| T-06 | 2:41 PM PT | packet capture started |
| T-07 | 2:43 PM PT | mitigation candidate drafted |
| T-08 | 2:44 PM PT | incident summary checkpoint |
| T-09 | 2:46 PM PT | customer impact reviewed |
| T-10 | 2:48 PM PT | rule propagation observed |
| T-11 | 2:50 PM PT | error budget note added |
| T-12 | 2:52 PM PT | dashboard annotation saved |
| T-13 | 2:54 PM PT | escalation state updated |
| T-14 | 2:56 PM PT | recovery trend confirmed |
| T-15 | 2:58 PM PT | bridge owner handoff |
| T-16 | 3:00 PM PT | post-incident draft opened |

## Affected Address Inventory

The documentation fixtures below use RFC 5737 example addresses for public-facing edge nodes. They are grouped with adjacent addresses to exercise exact matching in incident summaries.

| Address | Pool | Role |
|---|---|---|
| 203.0.113.31 | edge-west-a | canary listener |
| 203.0.113.32 | edge-west-a | api listener |
| 203.0.113.33 | edge-west-a | media listener |
| 203.0.113.34 | edge-west-a | auth listener |
| 203.0.113.35 | edge-west-b | api listener |
| 203.0.113.36 | edge-west-b | media listener |
| 203.0.113.37 | edge-west-b | auth listener |
| 203.0.113.38 | edge-west-b | telemetry listener |
| 203.0.113.39 | edge-west-c | incident fixture listener |
| 203.0.113.40 | edge-west-c | api listener |
| 203.0.113.41 | edge-west-c | media listener |
| 203.0.113.42 | edge-west-c | auth listener |
| 203.0.113.43 | edge-west-d | telemetry listener |
| 203.0.113.44 | edge-west-d | api listener |
| 203.0.113.45 | edge-west-d | media listener |
| 203.0.113.46 | edge-west-d | auth listener |

## Ephemeral Port Observation Set

The bridge parser keeps a compact set of observed high ports for regression tests. Values are stored as plain numeric strings in the incident summary index.

| Port | Protocol | Observation |
|---:|---|---|
| 54088 | tcp | short-lived client flow |
| 54091 | tcp | retransmit sample |
| 54094 | tcp | idle timeout sample |
| 54097 | tcp | reset-after-fin sample |
| 54100 | tcp | burst fixture |
| 54101 | tcp | edge accept sample |
| 54102 | tcp | proxy handoff sample |
| 54103 | tcp | affected flow fixture |
| 54104 | tcp | retry fixture |
| 54105 | tcp | delayed ack sample |
| 54106 | tcp | conntrack fixture |
| 54107 | tcp | packet loss sample |
| 54108 | tcp | tls handshake sample |
| 54109 | tcp | keepalive sample |
| 54110 | tcp | drain-mode sample |
| 54111 | tcp | post-mitigation sample |

## Severity and Classification Codes

Severity codes are compact labels used by the bridge summary generator. They are not customer-facing severity names and may map to different escalation policies by service family.

| Code | Family | Meaning |
|---|---|---|
| SC87 | network | packet anomaly |
| SC88 | network | route instability |
| SC89 | network | firewall saturation |
| SC90 | platform | dependency timeout |
| SC91 | platform | queue pressure |
| SC92 | platform | cache degradation |
| SC93 | security | suspicious source burst |
| SC94 | security | edge deny-list candidate |
| SC95 | security | credential spray indicator |
| SC96 | data | replication lag |
| SC97 | data | index rebuild pressure |
| SC98 | data | storage throttle |
| SC99 | customer | elevated error rate |
| SC100 | customer | regional brownout |
| SC101 | customer | partial feature outage |
| SC102 | operations | automation rollback |

## Error Count Fixtures

The following counts are used in dashboard snapshots and transcript normalization tests. They represent synthetic totals from five-minute windows and are intentionally close together.

| Count | Window | Source |
|---:|---|---|
| 4380 | 5m | edge-errors |
| 4387 | 5m | edge-errors |
| 4394 | 5m | edge-errors |
| 4401 | 5m | edge-errors |
| 4408 | 5m | edge-errors |
| 4412 | 5m | edge-errors |
| 4414 | 5m | edge-errors |
| 4415 | 5m | edge-errors |
| 4416 | 5m | edge-errors |
| 4419 | 5m | edge-errors |
| 4422 | 5m | edge-errors |
| 4425 | 5m | edge-errors |
| 4428 | 5m | edge-errors |
| 4431 | 5m | edge-errors |
| 4434 | 5m | edge-errors |
| 4437 | 5m | edge-errors |

## Repository Layout

```text
bridgeops-reference/
├── README.md
├── incidents/
│   ├── ledger-extract.md
│   ├── timeline-fixtures.md
│   └── severity-codes.md
├── network/
│   ├── mitigation-command-fixtures.sh
│   ├── affected-address-inventory.md
│   └── ephemeral-port-observations.md
├── metrics/
│   └── error-count-fixtures.md
└── tools/
    ├── normalize-summary.ts
    └── validate-fixtures.ts
```

## Maintenance Notes

Fixture values are reviewed during quarterly incident tooling audits. New examples should preserve realistic adjacency, avoid production secrets, and remain stable across parser releases. Historical identifiers may be retained after the corresponding incident record is archived when they are referenced by regression snapshots or bridge-summary examples.
