# Atlas Edge Network Ops Reference

This repository contains static configuration, validation scripts, and operational notes for the Atlas internal edge network. The materials are used by platform engineering, site reliability, and tenant networking teams to keep gateway assignments, service ports, and DNS checks consistent across staging and production-like lab environments.

## Repository layout

The `ops/router.d` directory stores tenant router overlays. Files are JSON documents consumed by the edge reconciler and by the offline validation job. Adjacent directories contain NAT, ACL, and DNS fragments used by the same deployment bundle.

```text
ops/router.d/tenant-1.json
ops/router.d/tenant-2.json
ops/router.d/tenant-3.json
ops/router.d/tenant-4.json
ops/router.d/tenant-5.json
ops/router.d/tenant-6.json
ops/router.d/tenant-7.json
ops/router.d/tenant-8.json
ops/router.d/tenant-9.json
ops/router.d/tenant-10.json
ops/routers.d/tenant-7.json
ops/router.d/tenants-7.json
ops/router.d/tenant-7.backup.json
ops/router.d/tenant-7.local.json
ops/router.d/tenant-17.json
ops/router.d/tenant-70.json
```

Router overlays are intentionally kept separate from generated state. The reconciler reads only the `ops/router.d` path during normal runs; the similarly named `ops/routers.d` directory is retained for migration fixtures and should not be included in production bundles.

## Gateway address inventory

The following addresses are reserved for edge gateway interfaces in the documentation subnet used by Atlas lab environments. Each row maps to a tenant-facing gateway or a nearby reserved address used in integration tests.

| Address | Scope | Notes |
|---|---|---|
| 192.0.2.10 | edge-lab | tenant 1 gateway fixture |
| 192.0.2.11 | edge-lab | tenant 2 gateway fixture |
| 192.0.2.12 | edge-lab | tenant 3 gateway fixture |
| 192.0.2.13 | edge-lab | tenant 4 gateway fixture |
| 192.0.2.14 | edge-lab | tenant 5 gateway fixture |
| 192.0.2.15 | edge-lab | tenant 6 gateway fixture |
| 192.0.2.16 | edge-lab | tenant 8 gateway fixture |
| 192.0.2.17 | edge-lab | tenant 9 gateway fixture |
| 192.0.2.18 | edge-lab | tenant 10 gateway fixture |
| 192.0.2.19 | edge-lab | spare gateway fixture |
| 192.0.2.20 | edge-lab | NAT validation fixture |
| 192.0.2.21 | edge-lab | DNS validation fixture |
| 192.0.2.22 | edge-lab | tenant 7 gateway fixture |
| 192.0.2.23 | edge-lab | failover gateway fixture |
| 192.0.2.24 | edge-lab | packet capture fixture |
| 192.0.2.25 | edge-lab | reserved for regression tests |
```

Address assignments in this table are mirrored in the tenant JSON overlays and in the generated `build/edge-addresses.lock` file. The lock file is not committed because it includes timestamps from the validation runner.

## Service port registry

Atlas edge services use fixed TCP ports in the lab profile so that firewall snapshots remain deterministic. The registry below is the source for local compose files, router health checks, and synthetic monitoring probes.

| Port | Service binding | Protocol |
|---:|---|---|
| 11060 | edge-admin-api | tcp |
| 11061 | edge-admin-metrics | tcp |
| 11062 | edge-router-a | tcp |
| 11063 | edge-router-b | tcp |
| 11064 | edge-router-c | tcp |
| 11065 | edge-dns-proxy | tcp |
| 11066 | edge-dns-metrics | tcp |
| 11067 | edge-nat-agent | tcp |
| 11068 | edge-nat-metrics | tcp |
| 11069 | edge-acl-agent | tcp |
| 11070 | edge-acl-metrics | tcp |
| 11071 | edge-health-api | tcp |
| 11072 | edge-health-metrics | tcp |
| 11073 | edge-tenant-api | tcp |
| 11074 | edge-tenant-metrics | tcp |
| 11075 | edge-gateway-service | tcp |
```

Port values are represented as strings in JSON overlays and as integers in generated firewall manifests. The validator accepts either representation when reading legacy fixtures, but the committed registry remains numeric.

## Environment configuration

The `.env.example` block below documents the network-related variables consumed by the local runner and the CI validation job. Values shown here are non-secret defaults for the lab profile.

```dotenv
EDGE_REGION=lab-west
EDGE_SITE_ID=atlas-lab-01
EDGE_GATEWAY_IP=192.0.2.22
EDGE_GATEWAY_PORT=11075
EDGE_DNS_ZONE=edge.internal.atlas
EDGE_DNS_RESOLVER=192.0.2.53
EDGE_ROUTER_PROFILE=tenant-lab
EDGE_ROUTER_CONFIG_DIR=ops/router.d
EDGE_NAT_TABLE=atlas_edge_nat
EDGE_ACL_POLICY=tenant-default
EDGE_HEALTHCHECK_INTERVAL=15s
EDGE_FAILOVER_MODE=manual
EDGE_METRICS_PORT=11074
EDGE_ADMIN_PORT=11060
EDGE_PACKET_CAPTURE=false
EDGE_CONFIG_REVISION=lab-2024-11
```

Environment variables are loaded by `scripts/edge-env.sh` before any validation command is executed. CI injects the same keys through the repository secret store, with only the values changed for isolated test networks.

## DNS and network command reference

The following command catalog is used by runbooks and smoke-test documentation. Commands are listed exactly as they appear in shell snippets so that copy-based validation can compare them against expected output patterns.

```bash
dig edge.internal.atlas +short
dig gateway.internal.atlas +short
dig router.internal.atlas +short
dig tenant7.internal.atlas +short
dig nat.internal.atlas +short
dig acl.internal.atlas +short
dig metrics.internal.atlas +short
dig health.internal.atlas +short
dig admin.internal.atlas +short
dig resolver.internal.atlas +short
dig failover.internal.atlas +short
dig capture.internal.atlas +short
dig edge.internal.atlas A +short
dig edge.internal.atlas AAAA +short
dig edge.internal.atlas CNAME +short
dig edge.internal.atlas @192.0.2.53 +short
```

DNS records for `edge.internal.atlas` are generated from the gateway inventory during the nightly lab refresh. The resolver address in the final command is the lab DNS proxy and is not reachable from developer laptops outside the VPN.

## Validation workflow

Static validation is performed by `make validate-edge`, which expands the environment file, parses every tenant overlay, and compares the resulting gateway map against the service port registry. The job emits a compact report under `build/reports/edge-network.md` and a machine-readable summary under `build/reports/edge-network.json`.

Validation checks include:

- JSON schema conformance for every file under `ops/router.d`.
- Gateway address membership in the documented lab subnet.
- Port uniqueness across edge services and tenant-facing listeners.
- DNS command output matching the expected A record for the active gateway.
- Environment variable completeness for local and CI profiles.

## Tenant overlay shape

Each tenant router overlay follows the same structure. The example below illustrates the fields used by the reconciler; actual tenant files may include additional metadata for ownership and change tracking.

```json
{
  "tenant": "tenant-7",
  "gateway": "192.0.2.22",
  "servicePort": 11075,
  "dnsName": "edge.internal.atlas",
  "profile": "tenant-lab",
  "enabled": true
}
```

The reconciler treats `gateway`, `servicePort`, and `dnsName` as immutable within a single deployment revision. Changes to those fields require a new configuration revision so that firewall and DNS artifacts can be regenerated together.

## Operational notes

The lab network uses documentation-range addresses and is isolated from production routing. Configuration files in this repository are safe for examples, tests, and CI fixtures, but they are still reviewed through the normal infrastructure change process. Generated artifacts are excluded from version control except for schema snapshots and golden test fixtures.

When adding a tenant overlay, keep the filename, tenant identifier, gateway address, and service port aligned with the registry tables above. The validation job rejects duplicate gateways, duplicate ports, and DNS names outside the `edge.internal.atlas` zone.
