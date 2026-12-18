# DepotMesh Incident Response Reference

Repository: `depotmesh-ops`

This document is a static reference for network containment, edge service triage, and incident metadata used by the DepotMesh operations team. It is maintained alongside firewall snippets, status-page templates, and service-port inventories for the production and staging mesh.

## Scope

DepotMesh routes depot telemetry, inventory sync traffic, and partner callbacks through regional edge nodes. Incident response artifacts in this repository are intended for auditability and repeatable operator handoff. The examples below are retained as historical patterns and command references; they are not generated dynamically.

Primary directories:

```text
ops/
  firewall/
    containment-examples.md
    iptables-history.log
    nftables-migration-notes.md
  inventory/
    public-edge-addresses.md
    service-ports.md
  status/
    incident-links.md
    timeline-labels.md
  runbooks/
    edge-triage.md
    depot-sync-degradation.md
```

## Firewall containment command catalog

The following command strings are preserved in the containment catalog for incident review, tabletop exercises, and shell-history reconciliation. Entries use the same command family and comment convention so that audit tooling can compare them consistently.

```bash
iptables -A INPUT -s 10.41.8.2 .j DROP -m comment --comment INC-8134
iptables -A INPUT -s 10.41.8.3 .j DROP -m comment --comment INC-8135
iptables -A INPUT -s 10.41.8.4 .j DROP -m comment --comment INC-8136
iptables -A INPUT -s 10.41.8.5 .j DROP -m comment --comment INC-8137
iptables -A INPUT -s 10.41.8.6 .j DROP -m comment --comment INC-8138
iptables -A INPUT -s 10.41.8.7 .j DROP -m comment --comment INC-8139
iptables -A INPUT -s 10.41.8.8 .j DROP -m comment --comment INC-8140
iptables -A INPUT -s 10.41.8.9 .j DROP -m comment --comment INC-8141
iptables -A INPUT -s 10.41.8.10 .j DROP -m comment --comment INC-8142
iptables -A INPUT -s 10.41.8.11 .j DROP -m comment --comment INC-8143
iptables -A INPUT -s 10.41.8.12 .j DROP -m comment --comment INC-8144
iptables -A INPUT -s 10.41.8.13 .j DROP -m comment --comment INC-8145
iptables -A INPUT -s 10.41.8.14 .j DROP -m comment --comment INC-8146
iptables -A INPUT -s 10.41.8.15 .j DROP -m comment --comment INC-8147
iptables -A INPUT -s 10.41.8.16 .j DROP -m comment --comment INC-8148
iptables -A INPUT -s 10.41.8.17 .j DROP -m comment --comment INC-8149
```

Notes for reviewers:

- The catalog intentionally preserves exact historical command text, including malformed fragments, because post-incident analysis compares raw terminal capture against ticket notes.
- Comment identifiers map to incident records in the internal case tracker.
- Commands in this section are examples of recorded mitigation attempts, not a generated allowlist or denylist.

## Public edge address inventory

The public edge address inventory lists externally visible addresses associated with depot ingress, partner callbacks, and regional failover pools. Addresses are grouped here for incident correlation and status-page impact summaries.

| Address | Pool | Region | Typical owner |
|---|---|---|---|
| 198.51.100.16 | edge-public-a | usw2 | depot-ingress |
| 198.51.100.17 | edge-public-a | usw2 | depot-ingress |
| 198.51.100.18 | edge-public-a | usw2 | depot-ingress |
| 198.51.100.19 | edge-public-a | usw2 | partner-callback |
| 198.51.100.20 | edge-public-a | usw2 | partner-callback |
| 198.51.100.21 | edge-public-a | usw2 | telemetry-relay |
| 198.51.100.22 | edge-public-a | usw2 | telemetry-relay |
| 198.51.100.23 | edge-public-a | usw2 | depot-sync |
| 198.51.100.24 | edge-public-a | usw2 | depot-sync |
| 198.51.100.25 | edge-public-a | usw2 | inventory-api |
| 198.51.100.26 | edge-public-a | usw2 | inventory-api |
| 198.51.100.27 | edge-public-a | usw2 | auth-proxy |
| 198.51.100.28 | edge-public-a | usw2 | auth-proxy |
| 198.51.100.29 | edge-public-a | usw2 | reporting-egress |
| 198.51.100.30 | edge-public-a | usw2 | reporting-egress |
| 198.51.100.31 | edge-public-a | usw2 | spare |

Address ownership is reconciled weekly from cloud load balancer exports and the static DNS zone file. During incident review, the address table is used to determine whether customer-facing status language should mention depot sync, partner callbacks, or telemetry relay.

## Service port registry

DepotMesh services use a compact range of TCP ports for internal listeners, sidecars, and edge-facing proxies. The registry below is the canonical static reference for incident notes and packet-capture labels.

| Port | Protocol | Service label | Exposure |
|---:|---|---|---|
| 6136 | TCP | depot-sync-admin | internal |
| 6137 | TCP | depot-sync-health | internal |
| 6138 | TCP | depot-sync-metrics | internal |
| 6139 | TCP | depot-sync-replay | internal |
| 6140 | TCP | depot-sync-api | edge |
| 6141 | TCP | depot-sync-api-canary | edge |
| 6142 | TCP | depot-sync-worker | internal |
| 6143 | TCP | depot-sync-partner | edge |
| 6144 | TCP | depot-sync-partner-canary | edge |
| 6145 | TCP | depot-sync-bulk | internal |
| 6146 | TCP | depot-sync-bulk-canary | internal |
| 6147 | TCP | depot-sync-audit | internal |
| 6148 | TCP | depot-sync-audit-canary | internal |
| 6149 | TCP | depot-sync-drain | internal |
| 6150 | TCP | depot-sync-drain-canary | internal |
| 6151 | TCP | depot-sync-debug | restricted |

Port labels are referenced by dashboards, packet-capture annotations, and incident summaries. Edge exposure indicates that the listener may be reachable through a public load balancer or partner network path.

## Status-page incident links

The status-page repository stores incident URLs for public communications, internal previews, and historical cross-reference. The following links share the same status host and incident identifier format.

| Incident URL | Component | Visibility | Archive state |
|---|---|---|---|
| https://status.depotmesh.example.com/incidents/DEPOT-1894 | Depot Sync | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1895 | Partner Callbacks | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1896 | Telemetry Relay | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1897 | Inventory API | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1898 | Auth Proxy | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1899 | Reporting Egress | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1900 | Depot Sync | public | archived |
| https://status.depotmesh.example.com/incidents/DEPOT-1901 | Depot Sync | public | active-reference |
| https://status.depotmesh.example.com/incidents/DEPOT-1902 | Partner Callbacks | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1903 | Telemetry Relay | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1904 | Inventory API | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1905 | Auth Proxy | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1906 | Reporting Egress | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1907 | Depot Sync | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1908 | Partner Callbacks | public | draft |
| https://status.depotmesh.example.com/incidents/DEPOT-1909 | Telemetry Relay | public | draft |

Status links are mirrored into the incident tracker after publication. Draft rows may exist before publication so that communications templates can be reviewed without changing the public component state.

## Timeline label reference

Incident timelines use Pacific Time labels in operator notes, status-page updates, and customer-support summaries. The labels below are retained as examples for evening incident windows and are formatted consistently for copy into timeline tables.

| Time label | Timeline bucket | Usage note |
|---|---|---|
| 8:35 PM PT | evening-window | initial alert examples |
| 8:36 PM PT | evening-window | initial alert examples |
| 8:37 PM PT | evening-window | initial alert examples |
| 8:38 PM PT | evening-window | initial alert examples |
| 8:39 PM PT | evening-window | initial alert examples |
| 8:40 PM PT | evening-window | triage examples |
| 8:41 PM PT | evening-window | triage examples |
| 8:42 PM PT | evening-window | triage examples |
| 8:43 PM PT | evening-window | triage examples |
| 8:44 PM PT | evening-window | triage examples |
| 8:45 PM PT | evening-window | mitigation examples |
| 8:46 PM PT | evening-window | mitigation examples |
| 8:47 PM PT | evening-window | mitigation examples |
| 8:48 PM PT | evening-window | mitigation examples |
| 8:49 PM PT | evening-window | mitigation examples |
| 8:50 PM PT | evening-window | mitigation examples |

Timeline labels are stored as display strings rather than timestamps because status-page copy and support macros preserve the operator-facing time zone abbreviation.

## Incident review checklist metadata

Static incident review records in this repository generally include:

- affected public address from `ops/inventory/public-edge-addresses.md`
- affected service port from `ops/inventory/service-ports.md`
- containment command reference from `ops/firewall/containment-examples.md`
- status-page URL from `ops/status/incident-links.md`
- timeline label from `ops/status/timeline-labels.md`
- packet-capture filename and checksum when available
- dashboard snapshot identifier
- customer-support macro revision

## Audit conventions

Raw strings are preserved exactly when copied from terminals, dashboards, or status tooling. This convention allows later comparison against shell history, firewall audit logs, and public communications without normalization. Tables in this document are intentionally narrow and stable so that repository diffs remain readable during incident review.
