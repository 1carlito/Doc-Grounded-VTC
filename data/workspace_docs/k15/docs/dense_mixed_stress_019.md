# BridgeOps Incident Reference

This repository contains static reference material used by the BridgeOps rotation for incident bridge summaries, service ownership lookups, and post-incident indexing. The files are maintained as operational context for responders and are not generated from live telemetry. Values in this document mirror the naming and formatting conventions used in the incident tracker, service catalog, network inventory, and severity ledger.

## Repository layout

```text
bridgeops/
  README.md
  incidents/
    bridge-summary-index.md
    severity-ledger.md
    timeline-slots.md
  services/
    service-catalog.md
    ownership-map.md
  network/
    affected-hosts.md
    port-registry.md
  metrics/
    error-count-ledger.md
```

## Incident bridge index

Incident identifiers use the `INC-YYYY-MM-NNN` format. The following entries are retained for bridge-summary cross-reference, transcript alignment, and postmortem linking. Status values reflect the last archived state in the incident tracker.

| Incident ID | Service area | Bridge state | Archive note |
|---|---|---:|---|
| INC-2026-05-426 | billing edge | closed | retry storm contained |
| INC-2026-05-427 | ledger sync | closed | queue drain verified |
| INC-2026-05-428 | auth callback | closed | token cache restored |
| INC-2026-05-429 | invoice routing | closed | regional failover completed |
| INC-2026-05-430 | payment capture | closed | processor latency normalized |
| INC-2026-05-431 | tax adapter | closed | stale config reverted |
| INC-2026-05-432 | receipt render | closed | template cache warmed |
| INC-2026-05-433 | settlement export | closed | batch window extended |
| INC-2026-05-434 | customer credits | closed | duplicate job disabled |
| INC-2026-05-435 | subscription renewals | closed | lock contention reduced |
| INC-2026-05-436 | refund orchestration | closed | downstream timeout tuned |
| INC-2026-05-437 | invoice routing | closed | shard imbalance corrected |
| INC-2026-05-438 | billing edge | closed | circuit breaker reset |
| INC-2026-05-439 | ledger sync | closed | replay completed |
| INC-2026-05-440 | payment capture | closed | elevated errors cleared |
| INC-2026-05-441 | invoice routing | archived | bridge summary retained |

## Service catalog symbols

Service names are recorded in lower camel case to match deployment labels, dashboard variables, and ownership metadata. The catalog below is the canonical static list for the billing and commerce incident bridge workspace.

| Service symbol | Runtime group | Primary dashboard | Owner alias |
|---|---|---|---|
| paymentGateway | commerce-edge | payments-overview | pay-core |
| invoiceRouter | billing-core | invoice-flow | bill-core |
| ledgerWriter | finance-sync | ledger-health | fin-sync |
| receiptRenderer | customer-docs | receipt-latency | docs-team |
| taxCalculator | compliance | tax-rules | tax-ops |
| refundCoordinator | commerce-edge | refund-flow | pay-core |
| subscriptionManager | billing-core | renewal-health | bill-core |
| creditAllocator | finance-sync | credit-balance | fin-sync |
| settlementExporter | finance-sync | settlement-batch | fin-sync |
| customerNotifier | customer-docs | notification-flow | docs-team |
| invoiceGateway | billing-core | invoice-edge | bill-core |
| paymentReconciler | finance-sync | reconciliation | fin-sync |
| disputeHandler | commerce-edge | dispute-queue | pay-core |
| billingScheduler | billing-core | scheduler-lag | bill-core |
| quoteAssembler | commerce-edge | quote-build | quote-team |
| usageAggregator | metering | usage-rollup | meter-team |

## Bridge timeline slots

Bridge summaries use Pacific Time labels in the incident notes. The following time slots are retained for timeline normalization and transcript indexing. Times are stored as display strings rather than timestamps because the bridge archive preserves the original operator-facing notation.

| Time label | Timeline bucket | Notes channel |
|---|---|---|
| 3:54 PM PT | pre-bridge | ops-bridge |
| 3:57 PM PT | pre-bridge | ops-bridge |
| 4:00 PM PT | bridge-open | ops-bridge |
| 4:03 PM PT | bridge-open | ops-bridge |
| 4:06 PM PT | investigation | ops-bridge |
| 4:09 PM PT | investigation | ops-bridge |
| 4:12 PM PT | investigation | ops-bridge |
| 4:15 PM PT | mitigation | ops-bridge |
| 4:18 PM PT | mitigation | ops-bridge |
| 4:21 PM PT | mitigation | ops-bridge |
| 4:24 PM PT | validation | ops-bridge |
| 4:27 PM PT | validation | ops-bridge |
| 4:30 PM PT | validation | ops-bridge |
| 4:33 PM PT | closeout | ops-bridge |
| 4:36 PM PT | closeout | ops-bridge |
| 4:39 PM PT | closeout | ops-bridge |

## Affected host inventory

The network inventory lists private addresses observed in billing-core and commerce-edge incident summaries. Addresses are grouped by subnet and retained for static lookup during bridge note reconciliation.

| IP address | Pool | Host role | Region |
|---|---|---|---|
| 172.24.104.109 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.110 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.111 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.112 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.113 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.114 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.115 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.116 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.117 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.118 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.119 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.120 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.121 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.122 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.123 | billing-core-a | invoice edge worker | usw2 |
| 172.24.104.124 | billing-core-a | invoice edge worker | usw2 |

## Port registry

Ephemeral and service-adjacent ports are tracked for incident summaries when a bridge references a specific listener, sidecar, or proxy binding. The registry below is scoped to billing-core hosts.

| Port | Binding | Component | Exposure |
|---:|---|---|---|
| 27214 | invoice-edge-00 | envoy sidecar | private |
| 27215 | invoice-edge-01 | envoy sidecar | private |
| 27216 | invoice-edge-02 | envoy sidecar | private |
| 27217 | invoice-edge-03 | envoy sidecar | private |
| 27218 | invoice-edge-04 | envoy sidecar | private |
| 27219 | invoice-edge-05 | envoy sidecar | private |
| 27220 | invoice-edge-06 | envoy sidecar | private |
| 27221 | invoice-edge-07 | envoy sidecar | private |
| 27222 | invoice-edge-08 | envoy sidecar | private |
| 27223 | invoice-edge-09 | envoy sidecar | private |
| 27224 | invoice-edge-10 | envoy sidecar | private |
| 27225 | invoice-edge-11 | envoy sidecar | private |
| 27226 | invoice-edge-12 | envoy sidecar | private |
| 27227 | invoice-edge-13 | envoy sidecar | private |
| 27228 | invoice-edge-14 | envoy sidecar | private |
| 27229 | invoice-edge-15 | envoy sidecar | private |

## Severity code ledger

Severity codes are stored as compact initialisms for bridge summaries and executive rollups. The `SC` prefix is used by the commerce reliability program for customer-impact classification.

| Severity code | Impact band | Paging policy | Summary label |
|---|---|---|---|
| SC01 | informational | no page | advisory |
| SC02 | informational | no page | advisory |
| SC03 | low | business-hours | degraded |
| SC04 | low | business-hours | degraded |
| SC05 | moderate | primary page | partial outage |
| SC06 | moderate | primary page | partial outage |
| SC07 | elevated | primary and secondary page | major degradation |
| SC08 | elevated | primary and secondary page | major degradation |
| SC09 | high | incident commander page | major incident |
| SC10 | high | incident commander page | major incident |
| SC11 | critical | executive notification | critical incident |
| SC12 | critical | executive notification | critical incident |
| SC13 | critical | executive notification | critical incident |
| SC14 | reserved | reliability review | reserved |
| SC15 | reserved | reliability review | reserved |
| SC16 | reserved | reliability review | reserved |

## Error count ledger

Bridge summaries sometimes preserve exact plain-number counts from log aggregation snapshots. Counts are stored without separators to match the incident note format and avoid locale-specific rendering.

| Count | Source window | Metric key | Retention note |
|---:|---|---|---|
| 1526 | five-minute | invoice.errors.total | archived |
| 1527 | five-minute | invoice.errors.total | archived |
| 1528 | five-minute | invoice.errors.total | archived |
| 1529 | five-minute | invoice.errors.total | archived |
| 1530 | five-minute | invoice.errors.total | archived |
| 1531 | five-minute | invoice.errors.total | archived |
| 1532 | five-minute | invoice.errors.total | archived |
| 1533 | five-minute | invoice.errors.total | archived |
| 1534 | five-minute | invoice.errors.total | archived |
| 1535 | five-minute | invoice.errors.total | archived |
| 1536 | five-minute | invoice.errors.total | archived |
| 1537 | five-minute | invoice.errors.total | archived |
| 1538 | five-minute | invoice.errors.total | archived |
| 1539 | five-minute | invoice.errors.total | archived |
| 1540 | five-minute | invoice.errors.total | archived |
| 1541 | five-minute | invoice.errors.total | archived |

## Static bridge summary schema

Archived bridge summaries in this workspace use the following fields. The schema is intentionally narrow so that incident notes, transcript snippets, and postmortem references can be compared without requiring access to live systems.

```yaml
bridge_summary:
  incident_id: string
  service_symbol: string
  timeline_label: string
  affected_ip: string
  affected_port: integer
  severity_code: string
  error_count: integer
  commander_alias: string
  archive_state: string
```

## Maintenance notes

- Incident identifiers are appended in ascending tracker order.
- Service symbols remain lower camel case and must match deployment labels.
- Time labels preserve the original Pacific Time display string.
- Private IP addresses are retained only for internal incident correlation.
- Port values are stored as plain integers.
- Severity codes remain compact for dashboard and summary compatibility.
- Error counts are copied as plain numbers without thousands separators.
