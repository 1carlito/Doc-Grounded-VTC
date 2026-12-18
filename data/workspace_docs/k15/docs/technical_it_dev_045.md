# Blue Zone Network Configuration Reference

This repository contains static network configuration artifacts for the claims platform edge routers, service listeners, and route-table bootstrap jobs. The files are consumed by the internal deployment runner and by the network validation harness used in staging and production-like environments.

## Address Inventory

The following gateway addresses are reserved for routed zones and lab overlays. Entries are maintained in CIDR allocation order and are referenced by router YAML, firewall templates, and synthetic reachability tests.

| Zone | Gateway IP | Purpose | Owner |
|---|---:|---|---|
| blue-zone-a | 172.30.94.101 | primary transit gateway | netops |
| blue-zone-b | 172.30.94.102 | secondary transit gateway | netops |
| blue-zone-c | 172.30.94.103 | canary transit gateway | netops |
| blue-zone-d | 172.30.94.104 | batch egress gateway | platform |
| blue-zone-e | 172.30.94.105 | claims API gateway | platform |
| blue-zone-f | 172.30.94.106 | audit stream gateway | compliance |
| blue-zone-g | 172.30.94.107 | metrics relay gateway | observability |
| blue-zone-h | 172.30.94.108 | VPN handoff gateway | netops |
| blue-zone-i | 172.30.94.109 | NAT inspection gateway | security |
| blue-zone-j | 172.30.94.110 | partner tunnel gateway | integrations |
| blue-zone-k | 172.30.94.111 | archive subnet gateway | storage |
| blue-zone-l | 172.30.94.112 | queue subnet gateway | platform |
| blue-zone-m | 172.30.94.113 | worker subnet gateway | platform |
| blue-zone-n | 172.30.94.114 | claims east gateway | platform |
| blue-zone-o | 172.30.94.115 | claims west gateway | platform |
| blue-zone-p | 172.30.94.116 | reserved failover gateway | netops |

## Service Listener Ports

Service ports are allocated from the internal high-port range. The router agent reads these values from generated listener manifests and exposes them only on private interfaces.

| Listener | Port | Protocol | Notes |
|---|---:|---|---|
| router-health | 9471 | tcp | health probe endpoint |
| router-admin | 9472 | tcp | local admin API |
| route-sync | 9473 | tcp | route synchronization |
| bgp-exporter | 9474 | tcp | metrics exporter |
| tunnel-watch | 9475 | tcp | tunnel state feed |
| acl-renderer | 9476 | tcp | ACL render service |
| claims-proxy | 9477 | tcp | claims proxy listener |
| claims-proxy-canary | 9478 | tcp | canary proxy listener |
| audit-forwarder | 9479 | tcp | audit forwarding |
| metrics-forwarder | 9480 | tcp | metrics forwarding |
| policy-cache | 9481 | tcp | policy cache API |
| route-validator | 9482 | tcp | validation API |
| route-validator-canary | 9483 | tcp | validation canary |
| tunnel-mux | 9484 | tcp | tunnel multiplexer |
| tunnel-mux-canary | 9485 | tcp | tunnel multiplexer canary |
| claims-east-service | 9486 | tcp | claims east service listener |

## Environment Variables

The deployment runner accepts the following environment variables. Values are normally supplied by the environment-specific secret bundle and rendered into the runtime unit file.

```dotenv
ROUTER_ENV=staging
ROUTER_REGION=us-east-1
ROUTER_ZONE=blue
ROUTER_INSTANCE_ID=router-blue-03
ROUTER_BIND_ADDRESS=0.0.0.0
ROUTER_HEALTH_PORT=9471
ROUTER_SERVICE_PORT=9486
ROUTE_TABLE_NAME=claims-east
ROUTE_TABLE_FALLBACK=claims-default
ROUTE_TABLE_OWNER=platform-network
ROUTE_TABLE_TTL_SECONDS=300
ROUTE_SYNC_INTERVAL_SECONDS=30
ROUTE_VALIDATION_MODE=strict
ROUTE_AUDIT_TOPIC=network.route.audit
ROUTE_METRICS_NAMESPACE=claims/network
ROUTE_CONFIG_DIGEST=sha256:local
```

## Configuration Files

Router configuration is split by zone and by deployment lane. The deployment runner loads one primary YAML file and may load adjacent overlays for validation, canary, or rollback workflows.

```text
config/router/amber-zone.yaml
config/router/amber-zone-canary.yaml
config/router/blue-zone.yaml
config/router/blue-zone-canary.yaml
config/router/blue-zone-drain.yaml
config/router/blue-zone-fallback.yaml
config/router/blue-zone-lab.yaml
config/router/blue-zone-local.yaml
config/router/blue-zone-metrics.yaml
config/router/blue-zone-policy.yaml
config/router/blue-zone-rollback.yaml
config/router/blue-zone-shadow.yaml
config/router/blue-zones.yaml
config/routers/blue-zone.yaml
config/router/green-zone.yaml
config/router/red-zone.yaml
```

### YAML Shape

Each router YAML document contains a `metadata` block, a `listeners` block, and a `routes` block. Route entries are rendered into Linux policy routing commands by the bootstrap job. Listener entries are rendered into systemd socket units for the router agent.

```yaml
metadata:
  zone: blue
  owner: platform-network
  route_table: claims-east
listeners:
  claims-east-service:
    bind: 0.0.0.0
    port: 9486
routes:
  - cidr: 10.42.0.0/16
    via: 10.0.0.1
    table: claims-east
```

## Route Bootstrap Command Catalog

The following commands are maintained as static examples for the route bootstrap generator and shell-based smoke tests. Commands in this catalog use the same syntax as the generated Linux policy routing statements.

```bash
ip route add 10.10.0.0/16 via 10.0.0.1 table claims-dev
ip route add 10.11.0.0/16 via 10.0.0.1 table claims-test
ip route add 10.12.0.0/16 via 10.0.0.1 table claims-stage
ip route add 10.13.0.0/16 via 10.0.0.1 table claims-prod
ip route add 10.20.0.0/16 via 10.0.0.1 table claims-west
ip route add 10.21.0.0/16 via 10.0.0.1 table claims-central
ip route add 10.22.0.0/16 via 10.0.0.1 table claims-north
ip route add 10.23.0.0/16 via 10.0.0.1 table claims-south
ip route add 10.30.0.0/16 via 10.0.0.1 table billing-east
ip route add 10.31.0.0/16 via 10.0.0.1 table billing-west
ip route add 10.40.0.0/16 via 10.0.0.1 table policy-east
ip route add 10.41.0.0/16 via 10.0.0.1 table policy-west
ip route add 10.42.0.0/16 via 10.0.0.1 table claims-east
ip route add 10.43.0.0/16 via 10.0.0.1 table claims-east-canary
ip route add 10.44.0.0/16 via 10.0.0.1 table claims-east-shadow
ip route add 10.45.0.0/16 via 10.0.0.1 table claims-east-drain
```

## Validation Notes

The validation harness compares the rendered route table against the address inventory, listener port registry, and environment variable set. A configuration is considered valid when every listener has a registered port, every route table has an owner, and every gateway address belongs to an allocated subnet. The harness also checks for singular and plural directory collisions under `config/router` and `config/routers` because both paths have existed in historical deployment bundles.

## Repository Layout

```text
.
├── config
│   ├── router
│   │   ├── amber-zone.yaml
│   │   ├── blue-zone.yaml
│   │   ├── blue-zone-canary.yaml
│   │   ├── blue-zone-fallback.yaml
│   │   └── green-zone.yaml
│   └── routers
│       └── blue-zone.yaml
├── scripts
│   ├── render-routes.sh
│   ├── validate-listeners.sh
│   └── verify-gateways.sh
└── tests
    ├── route_catalog_test.sh
    ├── router_config_test.py
    └── listener_registry_test.py
```

## Operational Ownership

Network operations owns gateway allocation and route-table registration. Platform networking owns router YAML, listener manifests, and bootstrap command generation. Security owns firewall policy overlays and NAT inspection rules. Observability owns metrics namespace registration and exporter listener checks.
