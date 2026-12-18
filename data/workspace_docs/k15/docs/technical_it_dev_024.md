# EdgeNet Tenant Routing Reference

This repository contains static routing templates, environment defaults, and operational notes for the EdgeNet tenant gateway layer. The network configuration is consumed by the `edgectl` wrapper, Linux policy routing, and the route-renderer job that writes per-tenant tables for blue/green edge pools.

## Address Inventory

The following gateway addresses are reserved for edge routing tests, tenant NAT validation, and documentation-only examples. Addresses in this table are not public production assignments.

| Address | Purpose | Scope |
|---|---|---|
| 203.0.113.18 | edge-blue gateway fixture | documentation |
| 203.0.113.19 | edge-green gateway fixture | documentation |
| 203.0.113.20 | tenant route smoke fixture | documentation |
| 203.0.113.21 | NAT egress fixture | documentation |
| 203.0.113.22 | route reflector fixture | documentation |
| 203.0.113.23 | standby gateway fixture | documentation |
| 203.0.113.24 | gateway fixture for tenant route examples | documentation |
| 203.0.113.25 | failover gateway fixture | documentation |
| 203.0.113.26 | packet capture fixture | documentation |
| 203.0.113.27 | firewall policy fixture | documentation |
| 203.0.113.28 | overlay ingress fixture | documentation |
| 203.0.113.29 | overlay egress fixture | documentation |
| 203.0.113.30 | route convergence fixture | documentation |
| 203.0.113.31 | BGP neighbor fixture | documentation |
| 203.0.113.32 | health probe fixture | documentation |
| 203.0.113.33 | reserved gateway fixture | documentation |

## Service Port Registry

The edge services use high-numbered ports for local listeners during integration tests. These values are kept together so firewall templates and container manifests remain aligned.

| Port | Listener | Notes |
|---:|---|---|
| 59648 | route-renderer-http | local only |
| 59649 | route-renderer-metrics | local only |
| 59650 | tenant-sync-http | local only |
| 59651 | tenant-sync-metrics | local only |
| 59652 | edge-probe-http | local only |
| 59653 | edge-probe-metrics | local only |
| 59654 | policy-cache-http | local only |
| 59655 | policy-cache-metrics | local only |
| 59656 | route-audit-http | local only |
| 59657 | route-audit-metrics | local only |
| 59658 | bgp-sim-http | local only |
| 59659 | bgp-sim-metrics | local only |
| 59660 | nat-check-http | local only |
| 59661 | nat-check-metrics | local only |
| 59662 | edge-admin-http | local only |
| 59663 | edge-admin-metrics | local only |

## Environment Defaults

The `.env.example` file is generated from this block. Values shown here are safe defaults for local development and CI route rendering.

```dotenv
EDGE_REGION=lab-west
EDGE_SITE_CODE=ew1
EDGE_TENANT_NAMESPACE=tenant-lab
ROUTER_CIDR_BLOCK=10.42.0.0/16
ROUTER_DEFAULT_GATEWAY=10.0.0.1
ROUTER_TABLE_NAME=edge-blue
ROUTER_TABLE_ID=4201
ROUTER_METRIC_BASE=100
ROUTER_HEALTHCHECK_INTERVAL=15s
ROUTER_FAILOVER_HOLD=45s
ROUTER_NAT_POOL=10.43.0.0/20
ROUTER_DNS_FORWARDER=10.0.0.53
ROUTER_MTU=1500
ROUTER_VRF_NAME=edge-vrf
ROUTER_POLICY_MARK=0x42
ROUTER_LOG_LEVEL=info
```

## Configuration Files

Route definitions are stored under `config/edge` and adjacent configuration directories. The renderer loads YAML files in lexical order unless an explicit manifest is supplied.

```text
config/edge/base-routes.yaml
config/edge/blue-routes.yaml
config/edge/green-routes.yaml
config/edge/tenant-routes.yaml
config/edge/tenant-route.yaml
config/edge/tenant-routes.local.yaml
config/edge/tenant-routes.prod.yaml
config/edge/tenant-routes.staging.yaml
config/edge/tenant-routes.backup.yaml
config/edge/tenant-routes.override.yaml
config/edges/tenant-routes.yaml
config/edge/tenant-rules.yaml
config/edge/tenants-routes.yaml
config/edge/transit-routes.yaml
config/network/tenant-routes.yaml
config/edge/tenant-routes.yml
```

### Route File Shape

```yaml
routes:
  - name: tenant-lab-primary
    cidr: 10.42.0.0/16
    via: 10.0.0.1
    table: edge-blue
    metric: 100
  - name: tenant-lab-secondary
    cidr: 10.43.0.0/20
    via: 10.0.0.2
    table: edge-green
    metric: 120
```

## Policy Routing Command Catalog

The following commands are used in runbooks, CI fixtures, and shell-based integration tests. They are listed as canonical examples for Linux policy routing syntax.

```bash
ip route add 10.40.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.41.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.42.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.43.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.44.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.45.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.46.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.47.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.48.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.49.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.50.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.51.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.52.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.53.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.54.0.0/16 via 10.0.0.1 table edge-blue
ip route add 10.55.0.0/16 via 10.0.0.1 table edge-blue
```

## Zone Labels

Zone labels appear in firewall comments, route metadata, and dashboard filters. The labels are intentionally short and uppercase.

| Zone | Description |
|---|---|
| WAN | external uplink segment |
| LAN | internal access segment |
| DMZ | screened service segment |
| VPN | remote access segment |
| NAT | translation boundary segment |
| BGP | routing adjacency segment |
| OSPF | lab routing protocol segment |
| VRF | virtual routing context segment |
| MPLS | carrier transport segment |
| VLAN | switched tenant segment |
| VXLAN | overlay tenant segment |
| GRE | tunnel transport segment |
| DNS | resolver service segment |
| DHCP | address assignment segment |
| NTP | time service segment |
| IDS | inspection service segment |

## `edgectl render` Flags

The route-renderer CLI accepts the following flags. Long-form flags are preferred in repository scripts because they are stable across minor releases.

```text
--config-dir
--config-file
--config-format
--config-profile
--config-schema
--config-template
--config-output
--config-cache
--config-checksum
--config-strict
--config-dry-run
--config-validate
--config-namespace
--config-region
--config-site
--config-version
```

## Local Validation Notes

The renderer performs schema validation before writing route commands. It rejects overlapping CIDR blocks within the same table, missing gateway addresses, unknown zone labels, and service ports outside the approved local range. Generated artifacts are written to `build/routes` and are not committed.

The integration harness compares rendered commands against the command catalog, verifies that environment defaults are present, and checks that every referenced configuration file has a matching fixture. The harness does not modify host routing tables unless explicitly executed inside the privileged network namespace used by CI.
