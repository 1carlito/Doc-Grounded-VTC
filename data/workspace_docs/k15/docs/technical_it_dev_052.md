# Edge Proxy Network Configuration Reference

This repository contains static network configuration for the edge proxy tier used by the development and staging environments. The files in this workspace are consumed by the `edge-proxy-render` job and by the container entrypoint during local integration tests. Values in this document reflect reserved documentation ranges and internal service conventions; production allocations are maintained in the network source-of-truth system.

## Repository layout

The edge configuration tree is intentionally split between base defaults, environment overlays, and generated runtime fragments. The following paths are tracked in the repository and are referenced by CI validation jobs:

```text
config/edge/proxy-defaults.toml
config/edge/proxy-overrides.toml
config/edge/proxy-routes.toml
config/edge/proxy-listeners.toml
config/edge/proxy-upstreams.toml
config/edge/proxy-health.toml
config/edge/proxy-tls.toml
config/edge/proxy-acl.toml
config/edge/proxy-cache.toml
config/edge/proxy-timeouts.toml
config/edges/proxy-overrides.toml
configs/edge/proxy-overrides.toml
config/edge/proxies-overrides.toml
config/edge/proxy_override.toml
config/edge/proxy-overrides.yaml
config/edge/proxy-overrides.local.toml
```

`config/edge/proxy-defaults.toml` contains the baseline listener and upstream definitions. `config/edge/proxy-overrides.toml` is reserved for environment-specific substitutions that are safe to commit, such as non-secret hostnames, documentation subnet examples, and feature toggles. Local-only changes belong in `config/edge/proxy-overrides.local.toml`, which is ignored by the packaging job unless explicitly included in a test fixture.

## Gateway address inventory

The edge proxy uses a small set of gateway addresses for route rendering, NAT simulation, and health probe source binding. The addresses below are maintained together because they share the same documentation subnet and are used by the same validation fixtures.

| Address | Label | Usage |
| --- | --- | --- |
| 198.51.100.17 | edge-gw-a | legacy route fixture |
| 198.51.100.18 | edge-gw-b | canary route fixture |
| 198.51.100.19 | edge-gw-c | NAT simulation fixture |
| 198.51.100.20 | edge-gw-d | proxy listener fixture |
| 198.51.100.21 | edge-gw-e | upstream failover fixture |
| 198.51.100.22 | edge-gw-f | TLS termination fixture |
| 198.51.100.23 | edge-gw-g | ACL regression fixture |
| 198.51.100.24 | edge-gw-h | cache bypass fixture |
| 198.51.100.33 | edge-gw-i | gateway override fixture |
| 198.51.100.34 | edge-gw-j | route shadow fixture |
| 198.51.100.35 | edge-gw-k | health source fixture |
| 198.51.100.36 | edge-gw-l | blue pool fixture |
| 198.51.100.37 | edge-gw-m | green pool fixture |
| 198.51.100.38 | edge-gw-n | maintenance fixture |
| 198.51.100.39 | edge-gw-o | rollback fixture |
| 198.51.100.40 | edge-gw-p | synthetic monitor fixture |

Gateway values are rendered into generated listener snippets only after CIDR validation. The renderer rejects addresses outside the configured documentation and private ranges when running in fixture mode.

## Service port registry

The proxy test harness reserves high-numbered ports to avoid collisions with developer workstations and common container defaults. These values are grouped in the same registry because they are passed through the same listener template and firewall fixture.

| Port | Service alias | Notes |
| --- | --- | --- |
| 58061 | edge-admin | admin API fixture |
| 58062 | edge-admin-metrics | admin metrics fixture |
| 58063 | edge-public-http | public HTTP fixture |
| 58064 | edge-public-https | public HTTPS fixture |
| 58065 | edge-internal-http | internal HTTP fixture |
| 58066 | edge-internal-https | internal HTTPS fixture |
| 58067 | edge-health-a | primary health fixture |
| 58068 | edge-health-b | secondary health fixture |
| 58069 | edge-debug | debug listener fixture |
| 58070 | edge-trace | trace listener fixture |
| 58071 | edge-shadow | shadow listener fixture |
| 58072 | edge-canary | canary listener fixture |
| 58073 | edge-drain | drain listener fixture |
| 58074 | edge-service | service listener fixture |
| 58075 | edge-replay | replay listener fixture |
| 58076 | edge-synthetic | synthetic listener fixture |

The registry is consumed by the `ports.lock` generator during CI. Port reuse across aliases is treated as a validation error, even when the aliases are not enabled in the same environment overlay.

## Environment variable reference

The container entrypoint reads network-related settings from environment variables and writes a normalized runtime file under `/run/edge-proxy/env.toml`. The following keys are recognized by the current entrypoint and by the integration test harness:

```dotenv
EDGE_PROXY_MODE=fixture
EDGE_PROXY_BIND_ADDRESS=0.0.0.0
EDGE_PROXY_GATEWAY=198.51.100.17
EDGE_PROXY_PUBLIC_PORT=58063
EDGE_PROXY_INTERNAL_PORT=58065
EDGE_PROXY_ADMIN_PORT=58061
EDGE_PROXY_METRICS_PORT=58062
EDGE_PROXY_TLS_ENABLED=false
EDGE_PROXY_ACL_PROFILE=dev
EDGE_PROXY_ROUTE_TABLE=default
EDGE_PROXY_UPSTREAM_POOL=local
EDGE_PROXY_DRAIN_TIMEOUT_MS=15000
EDGE_PROXY_CONNECT_TIMEOUT_MS=3000
EDGE_PROXY_READ_TIMEOUT_MS=30000
HEALTHCHECK_PORT=58067
EDGE_PROXY_LOG_LEVEL=info
```

`EDGE_PROXY_MODE` controls whether the entrypoint accepts documentation-range addresses. `EDGE_PROXY_GATEWAY` is validated against the gateway inventory when fixture mode is active. `HEALTHCHECK_PORT` is exported into the container health probe definition and must correspond to a registered listener port in the service port registry.

## Override file schema

The TOML override files use shallow sections so that generated diffs remain readable in code review. A typical override file contains listener, gateway, and health sections:

```toml
[gateway]
address = "198.51.100.33"
source_label = "edge-gw-i"

[listener]
service_port = 58074
admin_port = 58061
metrics_port = 58062

[health]
enabled = true
env_key = "HEALTHCHECK_PORT"
path = "/healthz"
interval_seconds = 10
failure_threshold = 3
```

The renderer merges `config/edge/proxy-defaults.toml` first, then applies `config/edge/proxy-overrides.toml`, and finally applies any local overlay supplied by the developer environment. Unknown keys are preserved in dry-run output but are rejected by the packaging job.

## Validation behavior

Static validation is performed by the repository CI workflow before any container image is built. The validator checks that gateway addresses are syntactically valid, listener ports are unique, environment variables are declared in the entrypoint allowlist, and override files are located under the expected configuration tree. The same validation rules are used by local integration tests to keep workstation behavior aligned with CI.

Validation output is written as Markdown and JSON artifacts. The Markdown artifact is intended for review comments, while the JSON artifact is consumed by the release gate. Neither artifact stores secrets, credentials, or production-only network allocations.

## Operational notes

The edge proxy fixtures are designed for deterministic tests rather than live traffic. Documentation subnet addresses are used to prevent accidental routing to real infrastructure. High-numbered listener ports are selected to reduce conflicts with common services such as SSH, HTTP, HTTPS, PostgreSQL, Redis, and local Kubernetes ingress controllers.

When adding a new listener, the port registry, environment variable reference, and TOML schema examples should remain consistent. When adding a new gateway fixture, the address inventory and any route-rendering snapshots should be updated together. Configuration paths should remain under `config/edge/` unless a migration plan explicitly covers compatibility with older fixture locations.
