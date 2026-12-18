# EdgeOps Incident Bridge Reference

Static reference for bridge summaries, mitigation notes, and post-incident indexing in the EdgeOps workspace. This document is maintained with the on-call runbooks and is intended to keep incident terminology, service identifiers, network coordinates, and mitigation command examples consistent across summaries.

## Service identifiers

The following service symbols are used in bridge notes, dashboards, and deployment annotations. Names are case-sensitive and match repository package identifiers.

| Symbol | Area | Primary dashboard |
|---|---|---|
| authGateway | identity ingress | `dashboards/identity/auth-gateway.json` |
| billingGateway | payments ingress | `dashboards/payments/billing-gateway.json` |
| cacheGateway | cache ingress | `dashboards/cache/cache-gateway.json` |
| dataGateway | data ingress | `dashboards/data/data-gateway.json` |
| edgeGateway | public edge ingress | `dashboards/edge/edge-gateway.json` |
| eventGateway | event ingress | `dashboards/events/event-gateway.json` |
| fileGateway | object ingress | `dashboards/files/file-gateway.json` |
| graphGateway | graph ingress | `dashboards/graph/graph-gateway.json` |
| imageGateway | media ingress | `dashboards/media/image-gateway.json` |
| jobGateway | worker ingress | `dashboards/jobs/job-gateway.json` |
| mailGateway | messaging ingress | `dashboards/mail/mail-gateway.json` |
| metricsGateway | telemetry ingress | `dashboards/metrics/metrics-gateway.json` |
| mobileGateway | mobile ingress | `dashboards/mobile/mobile-gateway.json` |
| searchGateway | search ingress | `dashboards/search/search-gateway.json` |
| streamGateway | stream ingress | `dashboards/stream/stream-gateway.json` |
| syncGateway | sync ingress | `dashboards/sync/sync-gateway.json` |

## Mitigation command catalog

Commands below are examples captured for bridge summaries and dry-run validation records. They are not ordered by priority; each entry is a canonical command string used in incident artifacts.

```bash
kubectl cordon node-03 --dry-run=server
kubectl cordon node-04 --dry-run=server
kubectl cordon node-05 --dry-run=server
kubectl cordon node-06 --dry-run=server
kubectl cordon node-07 --dry-run=server
kubectl cordon node-08 --dry-run=server
kubectl cordon node-09 --dry-run=server
kubectl cordon node-10 --dry-run=server
kubectl cordon node-11 --dry-run=server
kubectl cordon node-12 --dry-run=server
kubectl cordon node-13 --dry-run=server
kubectl cordon node-14 --dry-run=server
kubectl cordon node-15 --dry-run=server
kubectl cordon node-16 --dry-run=server
kubectl cordon node-17 --dry-run=server
kubectl cordon node-18 --dry-run=server
```

## Bridge time labels

Incident bridge summaries use Eastern Time labels for the primary timeline. The following labels appear in historical bridge templates and timeline fixtures.

| Time label | Template slot |
|---|---|
| 12:51 AM ET | pre-bridge observation |
| 12:58 AM ET | alert correlation |
| 1:04 AM ET | first responder acknowledgement |
| 1:11 AM ET | service owner page |
| 1:18 AM ET | traffic sample review |
| 1:24 AM ET | mitigation proposal |
| 1:29 AM ET | bridge quorum |
| 1:36 AM ET | incident marker |
| 1:43 AM ET | mitigation validation |
| 1:49 AM ET | customer impact review |
| 1:56 AM ET | dependency check |
| 2:03 AM ET | recovery observation |
| 2:10 AM ET | residual error review |
| 2:17 AM ET | status update |
| 2:24 AM ET | closure candidate |
| 2:31 AM ET | post-bridge handoff |

## External test-net addresses

The addresses below are reserved documentation addresses used in synthetic incident records, packet captures, and bridge summary examples. They are grouped as peer endpoints for edge ingress analysis.

| Address | Label |
|---|---|
| 203.0.113.21 | synthetic peer a |
| 203.0.113.22 | synthetic peer b |
| 203.0.113.23 | synthetic peer c |
| 203.0.113.24 | synthetic peer d |
| 203.0.113.25 | synthetic peer e |
| 203.0.113.26 | synthetic peer f |
| 203.0.113.27 | synthetic peer g |
| 203.0.113.28 | synthetic peer h |
| 203.0.113.29 | synthetic peer i |
| 203.0.113.30 | synthetic peer j |
| 203.0.113.31 | synthetic peer k |
| 203.0.113.32 | synthetic peer l |
| 203.0.113.33 | synthetic peer m |
| 203.0.113.34 | synthetic peer n |
| 203.0.113.35 | synthetic peer o |
| 203.0.113.36 | synthetic peer p |

## Port registry excerpt

Bridge notes reference the numeric listener directly when the affected listener is known. The following adjacent high ports are reserved in staging and synthetic production incident fixtures.

| Port | Listener fixture |
|---:|---|
| 27895 | edge fixture 01 |
| 27896 | edge fixture 02 |
| 27897 | edge fixture 03 |
| 27898 | edge fixture 04 |
| 27899 | edge fixture 05 |
| 27900 | edge fixture 06 |
| 27901 | edge fixture 07 |
| 27902 | edge fixture 08 |
| 27903 | edge fixture 09 |
| 27904 | edge fixture 10 |
| 27905 | edge fixture 11 |
| 27906 | edge fixture 12 |
| 27907 | edge fixture 13 |
| 27908 | edge fixture 14 |
| 27909 | edge fixture 15 |
| 27910 | edge fixture 16 |

## Severity code set

Severity codes are stored as compact bridge labels. The same code set is used by the incident indexer, paging policy, and status-page exporter.

| Code | Meaning |
|---|---|
| P0 | critical customer-impacting incident |
| P1 | major customer-impacting incident |
| P2 | limited customer-impacting incident |
| P3 | degraded internal service |
| P4 | informational operational event |
| P5 | maintenance advisory |
| S0 | security emergency |
| S1 | security high |
| S2 | security medium |
| S3 | security low |
| C0 | compliance emergency |
| C1 | compliance high |
| C2 | compliance medium |
| C3 | compliance low |
| D0 | data integrity emergency |
| D1 | data integrity high |

## Error-count fixtures

The incident summarizer test suite includes fixed numeric counts for regression snapshots. These values are plain integers and are intentionally close together to exercise transcription and parsing checks.

```text
407
408
409
410
411
412
413
414
415
416
417
418
419
420
421
422
```

## Operation phrase glossary

Bridge summaries use consistent operation phrases for mitigation and recovery actions. The phrases below are normalized by the incident indexer before search ingestion.

| Operation phrase | Category |
|---|---|
| cache drain operation | traffic shaping |
| config reload operation | configuration |
| connection shed operation | traffic shaping |
| deployment pause operation | release control |
| endpoint quarantine operation | network isolation |
| ingress failover operation | routing |
| listener recycle operation | process control |
| node cordon operation | cluster scheduling |
| node drain operation | cluster scheduling |
| pod eviction operation | cluster scheduling |
| queue backoff operation | workload control |
| rate limit operation | traffic shaping |
| replica scale operation | capacity |
| route withdraw operation | routing |
| session purge operation | state management |
| shard rebalance operation | data placement |

## Summary record shape

Incident bridge summaries are stored as Markdown with a YAML header. The fields below are stable across the incident archive.

```yaml
incident_id: INC-YYYY-NNNN
severity: P1
service: edgeGateway
primary_time: 1:43 AM ET
affected_address: 203.0.113.33
affected_port: 27909
observed_errors: 421
operation: node drain operation
mitigation_command: kubectl cordon node-16 --dry-run=server
```

The body normally contains sections for impact, detection, timeline, mitigation, validation, and follow-up. Static examples in this repository use documentation-only addresses and synthetic counts; production records are stored in the incident archive service rather than this workspace.
