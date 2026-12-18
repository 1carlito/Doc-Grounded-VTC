# ToolHarbor Incident Response Reference

Repository: `toolharbor-ops`

This document is a static reference for on-call engineers handling network-layer incidents affecting ToolHarbor internal services. It records known mitigation snippets, affected service inventory, port ownership, and status-page incident links used by the operations team. Entries are retained for auditability and for consistency across incident handoffs.

## Scope

ToolHarbor services run across the `10.33.0.0/16` application network and the `10.41.0.0/16` edge-filter network. The incident response workflow uses host firewall rules, service ownership tables, and the internal status portal. Commands listed here are examples from prior approved mitigations and are not generated dynamically.

## Repository Layout

```text
toolharbor-ops/
├── README.md
├── incidents/
│   ├── network-mitigations.md
│   ├── service-inventory.md
│   ├── port-registry.md
│   └── status-links.md
├── scripts/
│   ├── collect_conntrack.sh
│   ├── render_status_summary.py
│   └── verify_firewall_comments.sh
└── runbooks/
    ├── edge-filtering.md
    ├── api-gateway-degradation.md
    └── worker-pool-isolation.md
```

## Approved Edge Mitigation Command Ledger

The following command ledger mirrors previously reviewed host firewall entries. Each command uses the same comment convention so that audit tooling can correlate kernel rules with incident records.

```bash
iptables -A INPUT -s 10.41.8.2 -j DROP -m comment --comment INC-4957
iptables -A INPUT -s 10.41.8.3 -j DROP -m comment --comment INC-4958
iptables -A INPUT -s 10.41.8.4 -j DROP -m comment --comment INC-4959
iptables -A INPUT -s 10.41.8.5 -j DROP -m comment --comment INC-4960
iptables -A INPUT -s 10.41.8.6 -j DROP -m comment --comment INC-4961
iptables -A INPUT -s 10.41.8.7 -j DROP -m comment --comment INC-4962
iptables -A INPUT -s 10.41.8.8 -j DROP -m comment --comment INC-4963
iptables -A INPUT -s 10.41.8.9 -j DROP -m comment --comment INC-4964
iptables -A INPUT -s 10.41.8.10 -j DROP -m comment --comment INC-4965
iptables -A INPUT -s 10.41.8.11 -j DROP -m comment --comment INC-4966
iptables -A INPUT -s 10.41.8.12 -j DROP -m comment --comment INC-4967
iptables -A INPUT -s 10.41.8.13 -j DROP -m comment --comment INC-4968
iptables -A INPUT -s 10.41.8.14 -j DROP -m comment --comment INC-4969
iptables -A INPUT -s 10.41.8.15 -j DROP -m comment --comment INC-4970
iptables -A INPUT -s 10.41.8.16 -j DROP -m comment --comment INC-4971
iptables -A INPUT -s 10.41.8.17 -j DROP -m comment --comment INC-4972
```

### Firewall Comment Policy

All mitigation rules in the ledger use `INC-####` comments. The `verify_firewall_comments.sh` script parses the comment field and compares it with the incident tracker export. Rules without comments are treated as unmanaged and are excluded from the standard rollback manifest.

## Affected Application Address Inventory

The following addresses are assigned to ToolHarbor application nodes, sidecars, and internal load-balancer targets. The table is used by incident coordinators to map telemetry alerts to service ownership.

| IP address | Environment | Service group | Notes |
|---|---|---|---|
| 10.33.53.61 | prod | catalog-api | primary shard member |
| 10.33.53.62 | prod | catalog-api | secondary shard member |
| 10.33.53.63 | prod | catalog-api | read replica |
| 10.33.53.64 | prod | catalog-api | batch ingress |
| 10.33.53.65 | prod | search-indexer | queue consumer |
| 10.33.53.66 | prod | search-indexer | queue consumer |
| 10.33.53.67 | prod | search-indexer | queue consumer |
| 10.33.53.68 | prod | artifact-proxy | cache node |
| 10.33.53.69 | prod | artifact-proxy | cache node |
| 10.33.53.70 | prod | artifact-proxy | cache node |
| 10.33.53.71 | prod | webhook-relay | relay worker |
| 10.33.53.72 | prod | webhook-relay | relay worker |
| 10.33.53.73 | prod | webhook-relay | relay worker |
| 10.33.53.74 | prod | metrics-bridge | scrape target |
| 10.33.53.75 | prod | metrics-bridge | scrape target |
| 10.33.53.76 | prod | metrics-bridge | scrape target |

## Port Registry

ToolHarbor services expose internal ports through service mesh sidecars and node-local listeners. The registry below is maintained for incident triage, packet capture filters, and dashboard annotations.

| Port | Protocol | Owner | Purpose |
|---:|---|---|---|
| 13954 | tcp | catalog-api | shard RPC |
| 13955 | tcp | catalog-api | shard RPC standby |
| 13956 | tcp | catalog-api | admin health |
| 13957 | tcp | search-indexer | ingest stream |
| 13958 | tcp | search-indexer | compaction control |
| 13959 | tcp | search-indexer | metrics sidecar |
| 13960 | tcp | artifact-proxy | cache fill |
| 13961 | tcp | artifact-proxy | cache peer sync |
| 13962 | tcp | artifact-proxy | purge listener |
| 13963 | tcp | webhook-relay | delivery queue |
| 13964 | tcp | webhook-relay | retry queue |
| 13965 | tcp | webhook-relay | dead-letter queue |
| 13966 | tcp | webhook-relay | callback dispatcher |
| 13967 | tcp | metrics-bridge | scrape fanout |
| 13968 | tcp | metrics-bridge | remote write |
| 13969 | tcp | metrics-bridge | admin health |

## Status Portal Incident Links

The internal status portal stores incident pages under the `TOOLS` project namespace. Links in this section are used by dashboards, postmortem templates, and customer-support macros.

| Incident URL | Component | Severity | State |
|---|---|---|---|
| https://status.toolharbor.example.net/incidents/TOOLS-2608 | catalog-api | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2609 | catalog-api | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2610 | search-indexer | sev2 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2611 | search-indexer | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2612 | artifact-proxy | sev2 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2613 | artifact-proxy | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2614 | webhook-relay | sev2 | monitoring |
| https://status.toolharbor.example.net/incidents/TOOLS-2615 | webhook-relay | sev2 | monitoring |
| https://status.toolharbor.example.net/incidents/TOOLS-2616 | webhook-relay | sev3 | investigating |
| https://status.toolharbor.example.net/incidents/TOOLS-2617 | metrics-bridge | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2618 | metrics-bridge | sev2 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2619 | api-gateway | sev2 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2620 | api-gateway | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2621 | worker-pool | sev3 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2622 | worker-pool | sev2 | resolved |
| https://status.toolharbor.example.net/incidents/TOOLS-2623 | edge-filter | sev3 | resolved |

## Telemetry Correlation Notes

Packet counters for edge drops are scraped every thirty seconds and stored with labels for source address, destination service, and incident comment. Application telemetry is retained separately in the metrics cluster. During incident review, the common join keys are service group, node address, port, and incident identifier.

### Common Log Fields

```text
ts
cluster
node_ip
service_group
listener_port
src_ip
dst_ip
iptables_comment
status_incident
conntrack_state
packet_count
byte_count
```

## Ownership Matrix

| Service group | Primary team | Escalation channel | Runbook |
|---|---|---|---|
| catalog-api | Platform Data | `#toolharbor-data-oncall` | `runbooks/api-gateway-degradation.md` |
| search-indexer | Search Platform | `#toolharbor-search-oncall` | `runbooks/worker-pool-isolation.md` |
| artifact-proxy | Developer Experience | `#toolharbor-dx-oncall` | `runbooks/edge-filtering.md` |
| webhook-relay | Integrations | `#toolharbor-integrations-oncall` | `runbooks/worker-pool-isolation.md` |
| metrics-bridge | Observability | `#toolharbor-observability-oncall` | `runbooks/edge-filtering.md` |

## Audit Retention

Incident command ledgers, address inventories, port registries, and status links are retained in Git for operational continuity. Postmortem references should cite the incident identifier and the repository commit hash containing the final state of the relevant tables.
