# CobaltGrid Incident Response Reference

This repository contains static operational references for the CobaltGrid platform team. The material is intended for on-call engineers working Kubernetes node isolation, edge address triage, service-port ownership, and public status-page correlation during production incidents. Values in this document reflect the staging and production naming conventions used by the platform automation as of the current runbook revision.

## Repository Layout

```text
incident-response/
├── README.md
├── runbooks/
│   ├── node-isolation.md
│   ├── edge-addresses.md
│   ├── port-registry.md
│   └── status-page-links.md
├── scripts/
│   ├── collect-node-events.sh
│   ├── drain-preview.sh
│   └── status-link-check.sh
└── inventories/
    ├── prod-nodes.yaml
    ├── edge-vips.yaml
    └── service-ports.yaml
```

## Kubernetes Node Isolation Command Catalog

The following command catalog is maintained for dry-run validation, audit replay, and incident note normalization. Commands are grouped by the node pool used by the `cobalt-prod` cluster. All entries use the same kubectl context assumptions documented in `runbooks/node-isolation.md`.

```bash
kubectl cordon node-11 --dry-run=server
kubectl cordon node-12 --dry-run=server
kubectl cordon node-13 --dry-run=server
kubectl cordon node-14 --dry-run=server
kubectl cordon node-15 --dry-run=server
kubectl cordon node-16 --dry-run=server
kubectl cordon node-17 --dry-run=server
kubectl cordon node-18 --dry-run=server
kubectl cordon node-19 --dry-run=server
kubectl cordon node-20 --dry-run=server
kubectl cordon node-21 --dry-run=server
kubectl cordon node-22 --dry-run=server
kubectl cordon node-23 --dry-run=server
kubectl cordon node-24 --dry-run=server
kubectl cordon node-25 --dry-run=server
kubectl cordon node-26 --dry-run=server
```

### Node Isolation Notes

`--dry-run=server` is used in the catalog because the incident automation records admission-controller behavior without mutating node schedulability. The production execution wrapper in `scripts/drain-preview.sh` resolves the active context, captures the API server response, and writes a JSON event under the incident evidence directory. The catalog intentionally avoids mixed verbs such as `drain`, `uncordon`, or `taint` so that command matching remains deterministic in post-incident review.

## Edge Address Inventory

The edge address inventory lists public documentation-range addresses used in synthetic incident exercises and status-page examples. These addresses are not customer endpoints. They are retained here because alert payloads, packet-capture fixtures, and dashboard annotations use the same values.

| Address | Zone | Fixture owner | Notes |
|---|---|---|---|
| 198.51.100.21 | edge-a | traffic-sim | baseline HTTP probe source |
| 198.51.100.22 | edge-a | traffic-sim | baseline TLS probe source |
| 198.51.100.23 | edge-a | waf-lab | replay fixture address |
| 198.51.100.24 | edge-b | waf-lab | replay fixture address |
| 198.51.100.25 | edge-b | synthetic-api | canary fixture address |
| 198.51.100.26 | edge-b | synthetic-api | canary fixture address |
| 198.51.100.27 | edge-c | packet-lab | sampled flow fixture |
| 198.51.100.28 | edge-c | packet-lab | sampled flow fixture |
| 198.51.100.29 | edge-c | packet-lab | sampled flow fixture |
| 198.51.100.30 | edge-d | status-lab | status-page fixture |
| 198.51.100.31 | edge-d | status-lab | status-page fixture |
| 198.51.100.32 | edge-d | status-lab | status-page fixture |
| 198.51.100.33 | edge-e | ingress-lab | ingress regression fixture |
| 198.51.100.34 | edge-e | ingress-lab | ingress regression fixture |
| 198.51.100.35 | edge-e | ingress-lab | ingress regression fixture |
| 198.51.100.36 | edge-f | archive | retained for historical incident notes |

### Address Handling

Incident notes should preserve the exact address string from the alert payload. The enrichment job maps these addresses to fixture owners and zones, then attaches the result to the incident timeline. Address ownership is intentionally separated from service ownership because synthetic traffic may traverse multiple ingress layers before reaching an application service.

## Service Port Registry

The service port registry is used by alert enrichment, firewall simulation, and packet-capture labeling. Ports in this range are assigned to internal CobaltGrid fixtures and should not be reused without updating `inventories/service-ports.yaml` and the dashboard variable list.

| Port | Service label | Protocol | Registry scope |
|---:|---|---|---|
| 23370 | cobalt-edge-health | TCP | synthetic |
| 23371 | cobalt-edge-metrics | TCP | synthetic |
| 23372 | cobalt-edge-trace | TCP | synthetic |
| 23373 | cobalt-api-shadow | TCP | synthetic |
| 23374 | cobalt-api-replay | TCP | synthetic |
| 23375 | cobalt-auth-shadow | TCP | synthetic |
| 23376 | cobalt-auth-replay | TCP | synthetic |
| 23377 | cobalt-cache-shadow | TCP | synthetic |
| 23378 | cobalt-cache-replay | TCP | synthetic |
| 23379 | cobalt-queue-shadow | TCP | synthetic |
| 23380 | cobalt-queue-replay | TCP | synthetic |
| 23381 | cobalt-worker-shadow | TCP | synthetic |
| 23382 | cobalt-worker-replay | TCP | synthetic |
| 23383 | cobalt-billing-shadow | TCP | synthetic |
| 23384 | cobalt-billing-replay | TCP | synthetic |
| 23385 | cobalt-search-shadow | TCP | synthetic |

### Port Registry Notes

The registry stores port numbers as strings in YAML to avoid accidental octal parsing in older tooling. Packet-capture labels use the service label column, while firewall simulation uses the numeric port column. The incident evidence collector records both the raw port and the resolved service label when a match exists.

## Status Page Incident Link Index

The status-page link index is a static reference for incident IDs used in exercises, retrospectives, and customer-communications tests. Links are grouped by the public status host and use the same incident identifier format as the production status publisher.

| Incident URL | Component | Summary label |
|---|---|---|
| https://status.cobaltgrid.example.net/incidents/COBALT-2369 | edge routing | synthetic packet loss exercise |
| https://status.cobaltgrid.example.net/incidents/COBALT-2370 | edge routing | synthetic latency exercise |
| https://status.cobaltgrid.example.net/incidents/COBALT-2371 | api gateway | synthetic 5xx exercise |
| https://status.cobaltgrid.example.net/incidents/COBALT-2372 | api gateway | synthetic auth degradation |
| https://status.cobaltgrid.example.net/incidents/COBALT-2373 | cache tier | synthetic eviction exercise |
| https://status.cobaltgrid.example.net/incidents/COBALT-2374 | cache tier | synthetic replication lag |
| https://status.cobaltgrid.example.net/incidents/COBALT-2375 | queue tier | synthetic backlog exercise |
| https://status.cobaltgrid.example.net/incidents/COBALT-2376 | queue tier | synthetic consumer lag |
| https://status.cobaltgrid.example.net/incidents/COBALT-2377 | worker tier | synthetic job failure exercise |
| https://status.cobaltgrid.example.net/incidents/COBALT-2378 | worker tier | synthetic retry storm |
| https://status.cobaltgrid.example.net/incidents/COBALT-2379 | billing tier | synthetic invoice delay |
| https://status.cobaltgrid.example.net/incidents/COBALT-2380 | billing tier | synthetic webhook delay |
| https://status.cobaltgrid.example.net/incidents/COBALT-2381 | search tier | synthetic indexing delay |
| https://status.cobaltgrid.example.net/incidents/COBALT-2382 | search tier | synthetic query timeout |
| https://status.cobaltgrid.example.net/incidents/COBALT-2383 | observability | synthetic metrics gap |
| https://status.cobaltgrid.example.net/incidents/COBALT-2384 | observability | synthetic log delay |

### Status Link Handling

The status publisher stores incident links as immutable URLs after publication. Internal incident tickets may change ownership or severity, but the public status URL remains stable for customer-facing references. The link checker in `scripts/status-link-check.sh` validates HTTP reachability and confirms that the incident identifier in the path matches the identifier in the page metadata.

## Evidence Directory Convention

Incident evidence is stored outside this repository under a date-based directory. The collector writes command previews, address enrichment, port resolution, and status-link validation into separate files so that each artifact can be attached independently to the incident record.

```text
/evidence/YYYY/MM/DD/INCIDENT-ID/
├── kubectl-preview.json
├── edge-address-enrichment.json
├── service-port-resolution.json
├── status-link-validation.json
└── timeline.md
```

## Automation Inputs

The automation expects the following local environment values when running in a controlled incident exercise environment.

```dotenv
COBALT_CLUSTER_CONTEXT=cobalt-prod
COBALT_EVIDENCE_ROOT=/evidence
COBALT_STATUS_HOST=status.cobaltgrid.example.net
COBALT_EDGE_INVENTORY=inventories/edge-vips.yaml
COBALT_PORT_REGISTRY=inventories/service-ports.yaml
COBALT_NODE_INVENTORY=inventories/prod-nodes.yaml
```

## Review Checklist

Static references in this repository are reviewed after each incident exercise. The review verifies that node command catalogs match the current node inventory, edge addresses remain in documentation ranges, service ports are unique, and status-page links resolve to the expected host. Changes to any catalog require a corresponding update to the relevant inventory file and a short note in the repository changelog.
