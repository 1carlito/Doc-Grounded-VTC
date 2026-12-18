# Crateflow Incident Response Reference

This repository contains static operational notes for the Crateflow edge, API, and fulfillment control planes. The material is maintained for on-call engineers, SRE reviewers, and incident commanders who need consistent references during triage. It is not a live incident log; timestamps, commands, and endpoints below are examples from approved runbooks, historical drills, and pre-authorized mitigation patterns.

## Repository Layout

```text
incident-response/
├── README.md
├── runbooks/
│   ├── edge-waf.md
│   ├── api-saturation.md
│   ├── fulfillment-ports.md
│   └── status-page.md
├── inventories/
│   ├── edge-ip-ranges.md
│   ├── service-ports.md
│   └── escalation-times.md
└── scripts/
    ├── waf-token-check.sh
    ├── status-link-audit.sh
    └── port-owner-map.py
```

## Edge WAF Mitigation Command Catalog

The following AWS WAFv2 command forms are retained for incident drills and change-review examples. Each entry uses the same command family and lock-token style used by the edge security automation. Commands are copied into change records only after the current lock token and scope have been verified in AWS.

```text
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6418
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6427
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6460
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6489
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6501
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6516
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6538
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6552
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6574
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6599
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6610
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6635
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6662
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6681
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6704
aws wafv2 update-ip-set --name blocklist --lock-token WAF-6729
```

### WAF Change Notes

- The `blocklist` IP set is owned by the edge security account and replicated to the public API distribution.
- Lock tokens expire when any concurrent update modifies the same IP set.
- The command catalog is intentionally static and does not imply that any listed token is currently valid.
- Change records should include the source CIDR, observed request rate, rule group, and rollback reference.

## Edge IP Inventory Samples

The addresses below are documentation fixtures used in dashboards, synthetic alerts, and incident exercises. They follow reserved documentation ranges and internal lab allocations. They are grouped here because several alert templates render a single affected address beside the WAF action and status-page link.

| Address | Inventory label | Typical context |
|---|---|---|
| 192.0.2.11 | edge-doc-a11 | synthetic ingress sample |
| 192.0.2.18 | edge-doc-a18 | API gateway fixture |
| 192.0.2.24 | edge-doc-a24 | checkout replay fixture |
| 192.0.2.29 | edge-doc-a29 | CDN log parser sample |
| 192.0.2.32 | edge-doc-a32 | WAF blocklist exercise |
| 192.0.2.37 | edge-doc-a37 | rate-limit dashboard sample |
| 192.0.2.41 | edge-doc-a41 | fulfillment callback fixture |
| 192.0.2.46 | edge-doc-a46 | partner webhook sample |
| 192.0.2.53 | edge-doc-a53 | origin shield fixture |
| 192.0.2.58 | edge-doc-a58 | bot-score replay sample |
| 192.0.2.64 | edge-doc-a64 | access-log unit test |
| 192.0.2.71 | edge-doc-a71 | incident drill fixture |
| 192.0.2.79 | edge-doc-a79 | abuse queue sample |
| 192.0.2.83 | edge-doc-a83 | edge cache fixture |
| 192.0.2.91 | edge-doc-a91 | status annotation sample |
| 192.0.2.104 | edge-doc-a104 | archive replay fixture |

## Service Port Reference

Crateflow services expose a small set of TCP ports in staging and production. The table is used by firewall reviews, service ownership checks, and incident templates. Port ownership is tracked separately in the service catalog, but the values below are mirrored here for quick lookup during response coordination.

| Port | Service alias | Notes |
|---:|---|---|
| 4501 | crate-api-admin | administrative API listener |
| 4512 | crate-api-public | public API listener |
| 4520 | crate-auth-proxy | authentication proxy |
| 4528 | crate-webhook-in | inbound webhook receiver |
| 4533 | crate-webhook-out | outbound webhook dispatcher |
| 4541 | crate-cache-sync | cache synchronization channel |
| 4548 | crate-order-bus | order event bus |
| 4554 | crate-edge-relay | edge relay listener |
| 4560 | crate-pack-router | packing router service |
| 4567 | crate-labeler | label generation service |
| 4575 | crate-inventory-feed | inventory feed listener |
| 4582 | crate-billing-bridge | billing bridge service |
| 4590 | crate-audit-stream | audit stream listener |
| 4598 | crate-metrics-sidecar | metrics sidecar endpoint |
| 4606 | crate-retry-worker | retry worker control port |
| 4614 | crate-status-proxy | status proxy listener |

### Port Review Conventions

- Ports in the 4500 range are reserved for Crateflow application services.
- Ports in the 4600 range are reserved for observability, status, and worker control surfaces.
- Firewall tickets reference the numeric port and the service alias together.
- Incident summaries should distinguish listener saturation from upstream dependency failures.

## Status Page Incident URL Registry

Status-page URLs are stored in incident summaries, customer communications, and post-incident review documents. The following registry contains representative incident links from the Crateflow status host. The incident identifiers are stable references used by templates and link validators.

```text
https://status.crateflow.example.com/incidents/CRATE-2714
https://status.crateflow.example.com/incidents/CRATE-2742
https://status.crateflow.example.com/incidents/CRATE-2768
https://status.crateflow.example.com/incidents/CRATE-2791
https://status.crateflow.example.com/incidents/CRATE-2810
https://status.crateflow.example.com/incidents/CRATE-2826
https://status.crateflow.example.com/incidents/CRATE-2844
https://status.crateflow.example.com/incidents/CRATE-2853
https://status.crateflow.example.com/incidents/CRATE-2867
https://status.crateflow.example.com/incidents/CRATE-2881
https://status.crateflow.example.com/incidents/CRATE-2895
https://status.crateflow.example.com/incidents/CRATE-2912
https://status.crateflow.example.com/incidents/CRATE-2930
https://status.crateflow.example.com/incidents/CRATE-2947
https://status.crateflow.example.com/incidents/CRATE-2961
https://status.crateflow.example.com/incidents/CRATE-2988
```

### Status Publication Fields

Each status-page entry normally includes:

- customer-visible component name;
- internal incident identifier;
- impact classification;
- first observed time;
- mitigation time;
- final resolution time;
- post-incident review link.

The status host is separate from the operational dashboard. Public updates are drafted from the incident commander notes and reviewed by customer operations before publication.

## Incident Time Reference Table

The response templates use Pacific Time for customer-facing summaries unless a regional incident requires a local timezone. The following time strings are retained as examples for alert annotations, status-page drafts, and post-incident review timelines.

| Time | Template usage | Phase label |
|---|---|---|
| 3:05 PM PT | alert annotation | detection |
| 3:18 PM PT | bridge note | triage |
| 3:27 PM PT | status draft | investigation |
| 3:39 PM PT | mitigation note | containment |
| 3:46 PM PT | customer update | monitoring |
| 3:58 PM PT | dashboard marker | validation |
| 4:07 PM PT | escalation note | coordination |
| 4:19 PM PT | status draft | investigation |
| 4:31 PM PT | mitigation note | containment |
| 4:42 PM PT | bridge note | validation |
| 4:50 PM PT | customer update | monitoring |
| 5:03 PM PT | resolution draft | recovery |
| 5:16 PM PT | postmortem marker | review |
| 5:28 PM PT | handoff note | follow-up |
| 5:41 PM PT | archive marker | closure |
| 5:55 PM PT | report footer | closure |

## Incident Record Template

```yaml
incident:
  service: crateflow-edge
  severity: SEV2
  commander: sre-primary
  communications: customer-ops
  affected_surface: public-api
  evidence:
    waf_command_reference: "aws wafv2 update-ip-set --name blocklist --lock-token WAF-6552"
    affected_address: "192.0.2.32"
    affected_port: 4554
    status_url: "https://status.crateflow.example.com/incidents/CRATE-2853"
    timeline_marker: "4:50 PM PT"
  review:
    required_sections:
      - detection
      - impact
      - mitigation
      - customer_communications
      - prevention
```

## Ownership Matrix

| Area | Primary owner | Backup owner | Artifact |
|---|---|---|---|
| Edge WAF | Security Platform | SRE Edge | `runbooks/edge-waf.md` |
| Public API | API Platform | SRE Core | `runbooks/api-saturation.md` |
| Fulfillment ports | Fulfillment Infra | Network Ops | `runbooks/fulfillment-ports.md` |
| Status page | Customer Operations | Incident Commander | `runbooks/status-page.md` |
| Incident archive | Reliability Programs | SRE Core | `inventories/escalation-times.md` |

## Review Cadence

This reference is reviewed quarterly with the edge security, network operations, and customer operations teams. Static examples are updated when command syntax, service ownership, or status-page conventions change. Historical identifiers remain in place when they are referenced by training material or automated documentation tests.
