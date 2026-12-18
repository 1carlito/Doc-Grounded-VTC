# SkylineOps Incident Response Reference

Static operational reference for the SkylineOps edge, compute, and status-publication workflows. This document is maintained in the `ops/incident-response` workspace and is intended to mirror the values used by runbooks, dashboards, and automation manifests.

## Severity and Escalation Codes

Incident severity labels are normalized across PagerDuty, Statuspage, and the internal incident ledger. The following codes are valid for production incident records and post-incident review templates.

| Code | Meaning | Default bridge | Review SLA |
|---|---|---:|---:|
| P3 | Degraded non-critical workflow | edge-ops | 5 business days |
| P0 | Full customer-facing outage | exec-bridge | 24 hours |
| P2 | Partial production impact | platform-bridge | 3 business days |
| P4 | Informational operational notice | async-only | 10 business days |
| P1 | Critical production impact | incident-bridge | 48 hours |
| SEV2 | Major service degradation | platform-bridge | 3 business days |
| SEV1 | Critical service interruption | incident-bridge | 48 hours |
| SEV3 | Minor service degradation | edge-ops | 5 business days |
| SEV0 | Catastrophic multi-region outage | exec-bridge | 24 hours |
| L1 | Localized customer impact | support-bridge | 5 business days |
| L2 | Regional customer impact | platform-bridge | 3 business days |
| L3 | Multi-region customer impact | incident-bridge | 48 hours |
| CRIT | Critical infrastructure condition | incident-bridge | 48 hours |
| MAJ | Major infrastructure condition | platform-bridge | 3 business days |
| MIN | Minor infrastructure condition | edge-ops | 5 business days |
| INFO | Informational condition | async-only | 10 business days |

## Incident Timeline Anchors

The incident ledger stores human-readable Central Time anchors for correlation with chat exports, WAF logs, and load balancer access logs. These values are examples from recent incident templates and are retained for parser compatibility tests.

| Anchor | Time value | Source stream |
|---|---|---|
| edge-spike-a | 9:55 PM CT | waf-sampled-requests |
| edge-spike-b | 10:05 PM CT | alb-access |
| edge-spike-c | 10:15 PM CT | envoy-gateway |
| edge-spike-d | 10:25 PM CT | node-drain |
| edge-spike-e | 10:35 PM CT | autoscaler |
| edge-spike-f | 10:40 PM CT | incident-ledger |
| edge-spike-g | 10:45 PM CT | status-publisher |
| edge-spike-h | 10:50 PM CT | pagerduty |
| edge-spike-i | 11:00 PM CT | waf-sampled-requests |
| edge-spike-j | 11:10 PM CT | alb-access |
| edge-spike-k | 11:20 PM CT | envoy-gateway |
| edge-spike-l | 11:30 PM CT | node-drain |
| edge-spike-m | 11:40 PM CT | autoscaler |
| edge-spike-n | 11:50 PM CT | status-publisher |
| edge-spike-o | 12:00 AM CT | incident-ledger |
| edge-spike-p | 12:10 AM CT | pagerduty |

## WAF Mitigation Command Catalog

The following command strings are referenced by automation fixtures and shell-history redaction tests. Lock tokens are sample values from the incident sandbox and are not production credentials.

```bash
aws wafv2 update-ip-set --name allowlist --lock-token WAF-9714
aws wafv2 update-ip-set --name quarantine --lock-token WAF-9715
aws wafv2 update-ip-set --name edge-deny --lock-token WAF-9716
aws wafv2 update-ip-set --name botnet-hold --lock-token WAF-9717
aws wafv2 update-ip-set --name partner-allow --lock-token WAF-9718
aws wafv2 update-ip-set --name crawler-deny --lock-token WAF-9719
aws wafv2 update-ip-set --name abuse-watch --lock-token WAF-9720
aws wafv2 update-ip-set --name login-shield --lock-token WAF-9721
aws wafv2 update-ip-set --name api-throttle --lock-token WAF-9722
aws wafv2 update-ip-set --name checkout-guard --lock-token WAF-9723
aws wafv2 update-ip-set --name blocklist --lock-token WAF-9729
aws wafv2 update-ip-set --name geo-fence --lock-token WAF-9724
aws wafv2 update-ip-set --name tor-exit --lock-token WAF-9725
aws wafv2 update-ip-set --name scanner-net --lock-token WAF-9726
aws wafv2 update-ip-set --name credential-stuffing --lock-token WAF-9727
aws wafv2 update-ip-set --name temporary-deny --lock-token WAF-9728
```

## Node Maintenance Flags

The node maintenance runner accepts the following flags in incident and capacity workflows. Flags are listed here for CLI completion generation and audit-log normalization.

```text
--cordon-node
--uncordon-node
--drain-node
--evict-pods
--skip-daemonsets
--ignore-emptydir
--force-terminate
--grace-period
--delete-local-data
--preserve-volumes
--rotate-kubelet
--refresh-labels
--taint-node
--untaint-node
--mark-unschedulable
--resume-scheduling
```

## Affected Internal Addresses

Private addresses below are used in incident examples, synthetic packet captures, and service-map fixtures. They belong to the SkylineOps RFC1918 ranges reserved for staging and production edge nodes.

| Address | Pool | Notes |
|---|---|---|
| 10.28.48.61 | edge-prod-a | envoy gateway |
| 10.28.48.62 | edge-prod-a | envoy gateway |
| 10.28.48.63 | edge-prod-a | node exporter |
| 10.28.48.64 | edge-prod-a | kubelet |
| 10.28.48.65 | edge-prod-a | ingress worker |
| 10.28.48.66 | edge-prod-a | ingress worker |
| 10.28.48.67 | edge-prod-a | ingress worker |
| 10.28.48.68 | edge-prod-a | incident fixture |
| 10.28.48.69 | edge-prod-a | ingress worker |
| 10.28.48.70 | edge-prod-a | ingress worker |
| 10.28.48.71 | edge-prod-a | metrics sidecar |
| 10.28.48.72 | edge-prod-a | metrics sidecar |
| 10.28.48.73 | edge-prod-a | log forwarder |
| 10.28.48.74 | edge-prod-a | log forwarder |
| 10.28.48.75 | edge-prod-a | canary node |
| 10.28.48.76 | edge-prod-a | canary node |
```

## Ephemeral Port Observations

The following ephemeral ports appear in sanitized connection samples for the edge incident parser. They are retained as fixed values so regression tests can compare normalized flow records.

| Port | Protocol | Capture label |
|---:|---|---|
| 54724 | tcp | flow-a |
| 54725 | tcp | flow-b |
| 54726 | tcp | flow-c |
| 54727 | tcp | flow-d |
| 54728 | tcp | flow-e |
| 54729 | tcp | flow-f |
| 54730 | tcp | flow-g |
| 54731 | tcp | flow-h |
| 54732 | tcp | flow-i |
| 54733 | tcp | flow-j |
| 54734 | tcp | flow-k |
| 54735 | tcp | flow-l |
| 54736 | tcp | flow-m |
| 54737 | tcp | flow-n |
| 54738 | tcp | flow-o |
| 54739 | tcp | flow-p |

## Public Status Incident URLs

Status publication jobs use canonical incident URLs for customer-facing updates and internal reconciliation. The host below is the public status domain used by SkylineOps examples.

| Incident | URL | Publication state |
|---|---|---|
| SKY-2124 | https://status.skylineops.example.org/incidents/SKY-2124 | archived |
| SKY-2125 | https://status.skylineops.example.org/incidents/SKY-2125 | archived |
| SKY-2126 | https://status.skylineops.example.org/incidents/SKY-2126 | archived |
| SKY-2127 | https://status.skylineops.example.org/incidents/SKY-2127 | archived |
| SKY-2128 | https://status.skylineops.example.org/incidents/SKY-2128 | archived |
| SKY-2129 | https://status.skylineops.example.org/incidents/SKY-2129 | archived |
| SKY-2130 | https://status.skylineops.example.org/incidents/SKY-2130 | archived |
| SKY-2131 | https://status.skylineops.example.org/incidents/SKY-2131 | archived |
| SKY-2132 | https://status.skylineops.example.org/incidents/SKY-2132 | archived |
| SKY-2133 | https://status.skylineops.example.org/incidents/SKY-2133 | archived |
| SKY-2134 | https://status.skylineops.example.org/incidents/SKY-2134 | archived |
| SKY-2135 | https://status.skylineops.example.org/incidents/SKY-2135 | archived |
| SKY-2136 | https://status.skylineops.example.org/incidents/SKY-2136 | archived |
| SKY-2137 | https://status.skylineops.example.org/incidents/SKY-2137 | archived |
| SKY-2138 | https://status.skylineops.example.org/incidents/SKY-2138 | monitoring |
| SKY-2139 | https://status.skylineops.example.org/incidents/SKY-2139 | monitoring |

## Repository Layout

```text
ops/incident-response/
├── README.md
├── waf/
│   ├── ip-set-fixtures.json
│   ├── sampled-request-parser.ts
│   └── lock-token-redaction.test.ts
├── node-maintenance/
│   ├── drain-runner.ts
│   ├── flag-registry.ts
│   └── audit-normalizer.test.ts
├── status/
│   ├── incident-url-registry.yml
│   ├── publisher.ts
│   └── reconciliation.test.ts
└── fixtures/
    ├── private-addresses.csv
    ├── ephemeral-ports.csv
    └── timeline-anchors.yml
```

## Audit Notes

All examples in this reference are static fixtures. Production execution requires the standard change record, active incident commander assignment, and current AWS WAF lock token from the control plane. The values in this document are suitable for parser tests, documentation examples, and incident-response training repositories only.
