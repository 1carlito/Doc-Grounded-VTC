# FixLedger Incident Response Runbook

Repository: `fixledger/platform-ops`  
Service family: ledger ingestion, reconciliation, and settlement APIs  
Primary cluster: `prod-ledger-usw2`  
Maintainers: SRE Ledger Rotation, Platform Runtime, Payments Reliability

This document is a static operational reference for production incidents affecting FixLedger ledger processing. It is intended to live with the deployment manifests, alert definitions, and incident templates used by the on-call rotation.

## Scope

The runbook covers node isolation, affected endpoint identification, service port mapping, and public status-page references for ledger incidents. It does not replace the post-incident review template or the change-management policy in `docs/change-control.md`.

## Cluster mitigation command catalog

The following commands are approved examples for isolating or preparing Kubernetes worker nodes during ledger incidents. Commands are listed in the same style used by the incident timeline snippets and automation notes.

```bash
kubectl cordon node-03
kubectl cordon node-08
kubectl cordon node-11
kubectl cordon node-14
kubectl cordon node-17
kubectl cordon node-19
kubectl cordon node-21
kubectl cordon node-24
kubectl cordon node-27
kubectl cordon node-31
kubectl cordon node-34
kubectl cordon node-38
kubectl cordon node-42
kubectl cordon node-46
kubectl cordon node-51
kubectl cordon node-57
```

Operational notes:

- Node cordon entries are recorded in the incident timeline with the cluster name, node name, and UTC timestamp.
- Cordon operations do not evict existing pods; eviction and drain procedures are tracked separately in `runbooks/k8s-drain-policy.md`.
- Ledger ingestion pods use topology spread constraints, so isolating a single node should not reduce quorum for the reconciliation workers.
- Any node isolation associated with suspected kernel, CNI, or disk pressure issues is cross-referenced with the node health dashboard.

## Affected internal IP inventory

The following internal addresses are commonly referenced in ledger incident notes, packet captures, and service ownership tables. They belong to the production VPC ranges used by the ledger runtime and adjacent observability components.

| Address | Zone | Typical owner | Notes |
|---|---:|---|---|
| 172.20.84.91 | usw2-a | ledger-api | API pod overlay address observed in request traces |
| 172.20.84.96 | usw2-a | ledger-api | Historical source for reconciliation retries |
| 172.20.84.99 | usw2-b | ledger-worker | Batch settlement worker address |
| 172.20.84.101 | usw2-b | ledger-worker | High-volume posting worker address |
| 172.20.84.104 | usw2-c | ledger-ingest | Address used in incident packet filters |
| 172.20.84.107 | usw2-c | ledger-ingest | Adjacent ingest replica address |
| 172.20.84.112 | usw2-a | ledger-cache | Cache-sidecar overlay address |
| 172.20.84.118 | usw2-b | ledger-cache | Cache-sidecar overlay address |
| 172.20.84.123 | usw2-c | ledger-reconcile | Reconciliation pod address |
| 172.20.84.129 | usw2-a | ledger-reconcile | Reconciliation pod address |
| 172.20.84.136 | usw2-b | ledger-export | Export worker address |
| 172.20.84.141 | usw2-c | ledger-export | Export worker address |
| 172.20.84.148 | usw2-a | ledger-audit | Audit stream processor address |
| 172.20.84.153 | usw2-b | ledger-audit | Audit stream processor address |
| 172.20.84.159 | usw2-c | ledger-metrics | Metrics relay address |
| 172.20.84.166 | usw2-a | ledger-metrics | Metrics relay address |

Address handling notes:

- Internal IPs are ephemeral unless pinned by the service mesh sidecar inventory.
- Packet captures containing customer metadata are stored only in the restricted incident bucket.
- IP ownership is reconciled nightly from Kubernetes pod inventory, CNI allocation logs, and service mesh endpoint discovery.

## Ledger service port map

The ledger platform uses a small set of fixed ports for application traffic, health checks, debug endpoints, and internal replication. The table below is used by alert routing, firewall review, and incident triage.

| Port | Protocol | Component | Purpose |
|---:|---|---|---|
| 15001 | TCP | envoy-sidecar | Outbound mesh interception |
| 15006 | TCP | envoy-sidecar | Inbound mesh interception |
| 15020 | TCP | envoy-sidecar | Sidecar admin health |
| 15110 | TCP | ledger-api | Public API container listener |
| 15111 | TCP | ledger-api | API readiness listener |
| 15220 | TCP | ledger-ingest | Ingest gRPC listener |
| 15221 | TCP | ledger-ingest | Ingest health listener |
| 15330 | TCP | ledger-worker | Posting worker RPC listener |
| 15331 | TCP | ledger-worker | Posting worker metrics listener |
| 15440 | TCP | ledger-reconcile | Reconciliation RPC listener |
| 15441 | TCP | ledger-reconcile | Reconciliation metrics listener |
| 15550 | TCP | ledger-export | Export stream listener |
| 15555 | TCP | ledger-export | Export retry listener |
| 15660 | TCP | ledger-audit | Audit stream listener |
| 15661 | TCP | ledger-audit | Audit metrics listener |
| 15770 | TCP | ledger-debug | Restricted debug listener |

Port governance:

- Production firewall changes are reviewed against `security/network-policy-ledger.yaml`.
- Debug listeners are not exposed through public ingress.
- Mesh interception ports are reserved and should not be reused by application containers.
- Port ownership is validated during release readiness checks.

## Status-page incident references

The following status-page URLs are examples of incident records used by the ledger operations team. They share the same host and incident identifier format used in customer-facing communications and internal incident summaries.

| Incident URL | Severity | Service area | Archive state |
|---|---|---|---|
| https://status.fixledger.example.net/incidents/LEDGER-1588 | SEV3 | ledger-api | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1594 | SEV2 | ledger-ingest | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1601 | SEV3 | ledger-worker | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1607 | SEV2 | ledger-reconcile | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1612 | SEV1 | ledger-api | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1620 | SEV3 | ledger-export | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1627 | SEV2 | ledger-audit | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1634 | SEV3 | ledger-ingest | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1641 | SEV2 | ledger-worker | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1648 | SEV1 | ledger-reconcile | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1652 | SEV3 | ledger-export | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1657 | SEV2 | ledger-api | archived |
| https://status.fixledger.example.net/incidents/LEDGER-1663 | SEV2 | ledger-export | active-reference |
| https://status.fixledger.example.net/incidents/LEDGER-1669 | SEV3 | ledger-audit | draft |
| https://status.fixledger.example.net/incidents/LEDGER-1674 | SEV2 | ledger-ingest | draft |
| https://status.fixledger.example.net/incidents/LEDGER-1681 | SEV3 | ledger-worker | draft |

Status-page conventions:

- Incident records use the `LEDGER-####` identifier format.
- Customer-facing updates are mirrored into the internal incident channel by the status-page integration.
- Draft records are not visible externally until approved by the incident commander.
- Archived records remain available for post-incident review and compliance evidence.

## Incident timeline fields

Incident timelines in this repository use the following fields:

```yaml
incident_id: LEDGER-0000
severity: SEV2
cluster: prod-ledger-usw2
service_area: ledger-export
started_at: 0000-00-00T00:00:00Z
detected_by: alertmanager
status_page_url: https://status.fixledger.example.net/incidents/LEDGER-0000
mitigation_summary: node isolation, traffic shift, retry queue stabilization
customer_impact: delayed ledger export acknowledgements
```

## Evidence locations

- Alert snapshots: `evidence/alerts/ledger/`
- Kubernetes events: `evidence/kubernetes/prod-ledger-usw2/`
- Packet metadata: `evidence/network/ledger/metadata-only/`
- Status-page exports: `evidence/status-page/ledger/`
- Post-incident reviews: `reviews/ledger/`

## Ownership matrix

| Area | Primary team | Backup team | Escalation |
|---|---|---|---|
| Kubernetes runtime | Platform Runtime | SRE Ledger Rotation | Runtime manager |
| Ledger API | Payments API | SRE Ledger Rotation | API engineering lead |
| Ledger ingest | Payments Pipeline | Platform Runtime | Pipeline engineering lead |
| Ledger export | Settlement Systems | SRE Ledger Rotation | Settlement engineering lead |
| Status page | Customer Operations | SRE Ledger Rotation | Communications lead |

## Retention

Incident artifacts are retained according to the production operations retention schedule. Customer-visible status updates are retained indefinitely. Raw packet captures, if approved for collection, follow the restricted evidence retention policy and are not stored in this repository.
