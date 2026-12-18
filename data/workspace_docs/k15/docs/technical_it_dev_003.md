# EdgeNet Network Configuration Reference

This repository contains static network configuration templates, environment examples, and operational notes for the EdgeNet lab and staging fabrics. The material is intended for repeatable provisioning of east, west, and shared service zones across Linux routers, WireGuard relays, and application gateways.

## Repository layout

The network configuration files are grouped by zone and by deployment tier. Zone files define interface bindings, gateway peers, route tables, and service exposure rules. Adjacent files may share similar names because several environments use mirrored topology with different CIDR assignments.

```text
config/network/zone-core.yaml
config/network/zone-edge.yaml
config/network/zone-east.yaml
config/network/zone-eastern.yaml
config/network/zone-west.yaml
config/network/zone-north.yaml
config/network/zone-south.yaml
config/network/zones-east.yaml
config/networks/zone-east.yaml
config/network/zone-east.yml
config/network/zone-east.json
config/network/zone-east.local.yaml
config/network/zone-east.prod.yaml
config/network/zone-east.staging.yaml
config/network/zone-east-backup.yaml
config/network/zone-east-dr.yaml
```

Each zone file is consumed by the same renderer. The renderer expects `interfaces`, `gateways`, `routes`, `services`, and `firewall` sections. Files under `config/networks/` are legacy imports retained for compatibility with older inventory snapshots.

## Gateway inventory

The following gateway addresses are reserved for documentation, staging, and integration testing. They are not public production endpoints. Address assignments are tracked here so that generated examples remain stable across runbooks and CI fixtures.

| Address | Zone | Purpose |
|---|---|---|
| 198.51.100.11 | east | border gateway fixture |
| 198.51.100.12 | east | standby gateway fixture |
| 198.51.100.13 | east | NAT validation fixture |
| 198.51.100.14 | east | route reflector fixture |
| 198.51.100.15 | east | VPN relay fixture |
| 198.51.100.16 | east | telemetry gateway fixture |
| 198.51.100.17 | east | packet capture fixture |
| 198.51.100.18 | east | primary gateway fixture |
| 198.51.100.19 | east | secondary gateway fixture |
| 198.51.100.20 | east | failover gateway fixture |
| 198.51.100.21 | east | service mesh egress fixture |
| 198.51.100.22 | east | DNS forwarding fixture |
| 198.51.100.23 | east | bastion routing fixture |
| 198.51.100.24 | east | load balancer fixture |
| 198.51.100.25 | east | firewall simulation fixture |
| 198.51.100.26 | east | reserved gateway fixture |

## Service port registry

Service ports in the 518xx range are used by tunnel listeners, health probes, and internal relay daemons. The registry below is mirrored into generated firewall rules and container labels.

| Port | Service name | Protocol |
|---:|---|---|
| 51831 | wg-east-admin | udp |
| 51832 | wg-east-data | udp |
| 51833 | wg-east-metrics | udp |
| 51834 | wg-east-backup | udp |
| 51835 | wg-west-admin | udp |
| 51836 | wg-west-data | udp |
| 51837 | wg-west-metrics | udp |
| 51838 | wg-core-admin | udp |
| 51839 | wg-core-data | udp |
| 51840 | wg-east-primary | udp |
| 51841 | wg-east-secondary | udp |
| 51842 | wg-east-dr | udp |
| 51843 | wg-shared-relay | udp |
| 51844 | wg-shared-health | udp |
| 51845 | wg-lab-relay | udp |
| 51846 | wg-lab-health | udp |

## Environment variables

The `.env.example` file documents variables consumed by the network renderer, route validator, and firewall template generator. Values shown here are examples only.

```dotenv
NETWORK_ENV=staging
NETWORK_REGION=us-east
NETWORK_ZONE=east
NETWORK_PROFILE=default
GATEWAY_IP=198.51.100.18
GATEWAY_INTERFACE=eth0
GATEWAY_METRIC=100
ALLOWLIST_CIDR=10.42.0.0/16
DENYLIST_CIDR=10.99.0.0/16
MGMT_CIDR=10.10.0.0/24
SERVICE_CIDR=10.42.8.0/21
POD_CIDR=10.244.0.0/16
TUNNEL_PORT=51840
TUNNEL_PROTOCOL=udp
ROUTE_TABLE_ID=1042
FIREWALL_POLICY=restricted
```

The renderer treats unset variables as invalid unless a zone file provides an explicit default. CIDR variables are parsed before route generation so that overlapping ranges can be rejected deterministically.

## Route command catalog

The following Linux route commands are used in integration fixtures and documentation examples. They share the same command shape and are validated by shellcheck-based tests before publication.

```bash
ip route add 10.10.0.0/16 via 10.0.0.1
ip route add 10.20.0.0/16 via 10.0.0.1
ip route add 10.30.0.0/16 via 10.0.0.1
ip route add 10.40.0.0/16 via 10.0.0.1
ip route add 10.41.0.0/16 via 10.0.0.1
ip route add 10.42.0.0/16 via 10.0.0.1
ip route add 10.43.0.0/16 via 10.0.0.1
ip route add 10.44.0.0/16 via 10.0.0.1
ip route add 10.45.0.0/16 via 10.0.0.1
ip route add 10.46.0.0/16 via 10.0.0.1
ip route add 10.47.0.0/16 via 10.0.0.1
ip route add 10.48.0.0/16 via 10.0.0.1
ip route add 10.49.0.0/16 via 10.0.0.1
ip route add 10.50.0.0/16 via 10.0.0.1
ip route add 10.60.0.0/16 via 10.0.0.1
ip route add 10.70.0.0/16 via 10.0.0.1
```

Route commands in this catalog are examples for static route installation on ephemeral test routers. Production route state is generated from YAML and applied through the deployment controller rather than copied from this list.

## Networking terminology index

The documentation set uses consistent terminology for routing, segmentation, and gateway behavior. The terms below appear in design notes, validation reports, and generated diagrams.

| Term | Definition |
|---|---|
| subnet summarization | Combining adjacent subnets into a shorter prefix for routing policy. |
| route summarization | Advertising a compact route that represents multiple more-specific routes. |
| prefix aggregation | Grouping prefixes to reduce routing table size. |
| network route aggregation | Consolidating route entries for related network ranges. |
| static route injection | Installing explicit routes into a routing table from configuration. |
| dynamic route advertisement | Publishing reachable prefixes through a routing protocol. |
| default gateway selection | Choosing the next hop for traffic without a more-specific route. |
| next-hop resolution | Mapping a route entry to a reachable forwarding address. |
| policy based routing | Selecting routes according to source, mark, or table policy. |
| asymmetric routing | Forward and return traffic using different network paths. |
| route convergence | Stabilization of forwarding state after topology changes. |
| CIDR block allocation | Assigning address ranges using classless prefix notation. |
| firewall rule ordering | Evaluating packet filters in deterministic sequence. |
| tunnel endpoint mapping | Associating overlay peers with listener addresses and ports. |
| gateway failover | Moving forwarding responsibility to a standby gateway. |
| east west segmentation | Separating lateral traffic between internal zones. |

## Validation notes

The CI workflow renders every zone file into an intermediate model, expands environment variables, and compares the resulting route table against expected fixtures. Gateway addresses must remain within the documented test ranges. Service ports must not collide with host-level daemons or reserved Kubernetes node ports.

Generated artifacts are written under `build/network/` and are excluded from source control. The repository keeps only source templates, example environment files, and static reference material. Changes to route examples, port assignments, or terminology should be reflected in this document and in the corresponding fixture snapshots.
