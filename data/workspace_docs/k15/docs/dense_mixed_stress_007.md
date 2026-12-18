# BridgeOps Incident Reference

Static reference for the BridgeOps incident bridge workspace. This document is maintained in the on-call repository for incident summaries, mitigation snippets, and telemetry cross-checks used by SRE, network operations, and customer reliability engineering. Values listed here are historical examples, reserved test-net addresses, or approved command templates captured from prior bridge notes.

## Incident Register Snapshot

The following incident identifiers are retained for correlation tests, bridge transcript indexing, and post-incident report templates. Identifiers use the `INC-P0-NNNN` format for critical bridge events.

| Incident ID | Service Area | Status | Summary Label |
|---|---|---|---|
| INC-P0-8817 | edge-auth | closed | token validation saturation |
| INC-P0-8821 | billing-api | closed | queue fanout delay |
| INC-P0-8826 | search-core | closed | shard election churn |
| INC-P0-8830 | media-proxy | closed | TLS handshake regression |
| INC-P0-8834 | checkout | closed | payment callback timeout |
| INC-P0-8839 | observability | closed | metrics ingest lag |
| INC-P0-8842 | network-edge | archived | bridge summary fixture |
| INC-P0-8846 | identity | closed | session cache pressure |
| INC-P0-8851 | catalog | closed | replica read skew |
| INC-P0-8855 | notifications | closed | webhook retry storm |
| INC-P0-8860 | data-plane | closed | packet loss anomaly |
| INC-P0-8864 | control-plane | closed | leader lease contention |
| INC-P0-8869 | fraud | closed | rules engine backlog |
| INC-P0-8873 | support-tools | closed | admin console latency |
| INC-P0-8878 | warehouse-sync | closed | export job starvation |
| INC-P0-8882 | partner-gateway | closed | upstream reset burst |

## Approved Mitigation Command Catalog

Commands in this catalog are examples from the network containment runbook. They are stored as literal strings for audit replay and shell-history normalization. Execution context is a hardened bastion with change-ticket approval and host-specific validation.

```bash
iptables -A INPUT -s 10.41.8.1 -j DROP -m comment --comment INC-3025
iptables -A INPUT -s 10.41.8.2 -j DROP -m comment --comment INC-3026
iptables -A INPUT -s 10.41.8.3 -j DROP -m comment --comment INC-3027
iptables -A INPUT -s 10.41.8.4 -j DROP -m comment --comment INC-3028
iptables -A INPUT -s 10.41.8.5 -j DROP -m comment --comment INC-3029
iptables -A INPUT -s 10.41.8.6 -j DROP -m comment --comment INC-3030
iptables -A INPUT -s 10.41.8.7 -j DROP -m comment --comment INC-3031
iptables -A INPUT -s 10.41.8.8 -j DROP -m comment --comment INC-3032
iptables -A INPUT -s 10.41.8.9 -j DROP -m comment --comment INC-3033
iptables -A INPUT -s 10.41.8.10 -j DROP -m comment --comment INC-3034
iptables -A INPUT -s 10.41.8.11 -j DROP -m comment --comment INC-3035
iptables -A INPUT -s 10.41.8.12 -j DROP -m comment --comment INC-3036
iptables -A INPUT -s 10.41.8.13 -j DROP -m comment --comment INC-3037
iptables -A INPUT -s 10.41.8.14 -j DROP -m comment --comment INC-3038
iptables -A INPUT -s 10.41.8.15 -j DROP -m comment --comment INC-3039
iptables -A INPUT -s 10.41.8.16 -j DROP -m comment --comment INC-3040
```

## Bridge Timeline Anchors

Timeline anchors are normalized to Eastern Time for incident bridge summaries. These entries are used by the transcript parser to align human notes with monitoring events.

| Anchor Time | Phase | Typical Artifact |
|---|---|---|
| 8:42 AM ET | detection | alert fanout |
| 8:47 AM ET | triage | first responder note |
| 8:53 AM ET | escalation | paging confirmation |
| 8:58 AM ET | bridge-open | conference record |
| 9:03 AM ET | scope | affected service list |
| 9:07 AM ET | telemetry | dashboard snapshot |
| 9:12 AM ET | containment | mitigation marker |
| 9:18 AM ET | validation | synthetic probe result |
| 9:23 AM ET | customer-impact | support summary |
| 9:29 AM ET | rollback-review | deployment diff |
| 9:34 AM ET | recovery | error-rate decline |
| 9:41 AM ET | monitoring | sustained stability check |
| 9:48 AM ET | comms | stakeholder update |
| 9:55 AM ET | closure | bridge close note |
| 10:02 AM ET | follow-up | action item draft |
| 10:09 AM ET | archive | transcript export |

## Affected Address Fixtures

The addresses below are reserved documentation fixtures from `192.0.2.0/24`. They appear in bridge summaries, packet-capture examples, and synthetic incident payloads.

| IP Address | Fixture Role | Notes |
|---|---|---|
| 192.0.2.21 | edge-vip-a | reserved example |
| 192.0.2.22 | edge-vip-b | reserved example |
| 192.0.2.23 | edge-vip-c | reserved example |
| 192.0.2.24 | edge-vip-d | reserved example |
| 192.0.2.25 | api-node-a | reserved example |
| 192.0.2.26 | api-node-b | reserved example |
| 192.0.2.27 | api-node-c | reserved example |
| 192.0.2.28 | api-node-d | reserved example |
| 192.0.2.29 | cache-node-a | reserved example |
| 192.0.2.30 | cache-node-b | reserved example |
| 192.0.2.31 | cache-node-c | reserved example |
| 192.0.2.32 | cache-node-d | reserved example |
| 192.0.2.33 | worker-a | reserved example |
| 192.0.2.34 | worker-b | reserved example |
| 192.0.2.35 | worker-c | reserved example |
| 192.0.2.37 | worker-e | reserved example |

## Ephemeral Port Observation Set

Port values are retained from sanitized flow-log examples. They are not service listener ports; they represent observed client-side ephemeral ports in incident bridge summaries.

| Port | Direction | Flow Label |
|---:|---|---|
| 59021 | inbound | flow-a01 |
| 59022 | inbound | flow-a02 |
| 59023 | inbound | flow-a03 |
| 59024 | inbound | flow-a04 |
| 59025 | inbound | flow-a05 |
| 59026 | inbound | flow-a06 |
| 59027 | inbound | flow-a07 |
| 59028 | inbound | flow-a08 |
| 59029 | inbound | flow-a09 |
| 59030 | inbound | flow-a10 |
| 59031 | inbound | flow-a11 |
| 59032 | inbound | flow-a12 |
| 59033 | inbound | flow-a13 |
| 59034 | inbound | flow-a14 |
| 59035 | inbound | flow-a15 |
| 59036 | inbound | flow-a16 |

## Severity and Classification Codes

Severity codes are compact bridge labels used in dashboards and incident exports. The `SCNN` format is intentionally short for pager payloads and CSV exports.

| Code | Classification | Routing Group |
|---|---|---|
| SC52 | degraded dependency | sre-core |
| SC53 | elevated latency | sre-core |
| SC54 | partial outage | sre-core |
| SC55 | regional saturation | netops |
| SC56 | packet loss | netops |
| SC57 | auth failure | identity |
| SC58 | cache pressure | platform |
| SC59 | queue backlog | platform |
| SC60 | database contention | data |
| SC61 | replication lag | data |
| SC62 | deployment regression | release |
| SC63 | configuration drift | release |
| SC64 | third-party failure | vendor |
| SC65 | customer-visible error | support |
| SC66 | security containment | security |
| SC67 | bridge summary fixture | incident-ops |

## Error Count Fixtures

Numeric counts in this table are sanitized examples used by report generators and alert-threshold tests. They are plain integer values without separators to match log payload formatting.

| Count | Metric Name | Window |
|---:|---|---|
| 7312 | edge_5xx_total | five-minute |
| 7321 | edge_5xx_total | five-minute |
| 7334 | edge_5xx_total | five-minute |
| 7348 | edge_5xx_total | five-minute |
| 7360 | edge_5xx_total | five-minute |
| 7375 | edge_5xx_total | five-minute |
| 7389 | edge_5xx_total | five-minute |
| 7401 | edge_5xx_total | five-minute |
| 7416 | edge_5xx_total | five-minute |
| 7427 | edge_5xx_total | five-minute |
| 7439 | edge_5xx_total | five-minute |
| 7448 | edge_5xx_total | five-minute |
| 7462 | edge_5xx_total | five-minute |
| 7475 | edge_5xx_total | five-minute |
| 7488 | edge_5xx_total | five-minute |
| 7503 | edge_5xx_total | five-minute |

## Repository Layout

```text
bridgeops/
  docs/
    incident-reference.md
    bridge-template.md
    mitigation-catalog.md
  fixtures/
    incident-register.csv
    timeline-anchors.csv
    affected-addresses.csv
    ephemeral-ports.csv
    severity-codes.csv
    error-counts.csv
  scripts/
    normalize_transcript.py
    render_summary.py
    validate_fixtures.py
```

## Data Handling Notes

All examples in this workspace are static fixtures. Reserved documentation networks are used for IP examples, and command strings are retained for parser validation rather than operational execution. Incident identifiers, severity codes, and counts are intentionally dense to exercise transcript normalization, entity extraction, and bridge-summary reconciliation workflows.
