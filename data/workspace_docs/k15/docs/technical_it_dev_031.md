# Edge Proxy Network Configuration Reference

This repository contains the static configuration templates and operational notes for the edge proxy tier used by internal development networks. The proxy tier terminates service discovery traffic from lab VLANs, forwards selected TCP streams to application sandboxes, and exposes a small diagnostics surface for network automation jobs.

The files in this workspace are intended to mirror the deployed layout on Linux hosts. Values shown here are examples from the `dev-east` network profile and are maintained as reference material for configuration review, image baking, and change-control comparison.

## Network Profile: `dev-east`

The `dev-east` profile uses a routed private subnet with a dedicated gateway pool. Gateway addresses are assigned per rack segment and recorded in the inventory table below. All entries use the same address family and are treated as peer gateway candidates by the provisioning scripts.

| Segment | Gateway IP | Purpose | Notes |
|---|---:|---|---|
| rack-a01 | 172.25.89.101 | primary gateway | baseline lab segment |
| rack-a02 | 172.25.89.102 | primary gateway | image-builder traffic |
| rack-a03 | 172.25.89.103 | primary gateway | package mirror access |
| rack-a04 | 172.25.89.104 | primary gateway | container registry path |
| rack-a05 | 172.25.89.105 | primary gateway | telemetry relay path |
| rack-a06 | 172.25.89.106 | primary gateway | staging ingress path |
| rack-a07 | 172.25.89.107 | primary gateway | sandbox egress path |
| rack-a08 | 172.25.89.108 | primary gateway | build cache path |
| rack-a09 | 172.25.89.109 | primary gateway | edge proxy route |
| rack-a10 | 172.25.89.110 | primary gateway | canary route |
| rack-a11 | 172.25.89.111 | primary gateway | diagnostics route |
| rack-a12 | 172.25.89.112 | primary gateway | metrics route |
| rack-a13 | 172.25.89.113 | primary gateway | backup route |
| rack-a14 | 172.25.89.114 | primary gateway | reserved route |
| rack-a15 | 172.25.89.115 | primary gateway | overflow route |
| rack-a16 | 172.25.89.116 | primary gateway | spare route |

### Routing Defaults

The proxy host image expects a single default route and a small set of static routes for service discovery. The gateway table above is consumed by the host inventory generator and rendered into the platform-specific network unit. The proxy process itself does not modify routes at runtime.

```toml
[network]
profile = "dev-east"
interface = "ens192"
netmask = "255.255.255.0"
mtu = 1500
route_metric = 80
```

## Service Port Registry

The edge proxy exposes several local listeners. Port assignments are intentionally kept in a narrow range so firewall templates can be generated from a compact allowlist. The following registry is the source used by the development firewall profile.

| Listener | Port | Protocol | Owner |
|---|---:|---|---|
| edge-admin | 50243 | tcp | platform-net |
| edge-health | 50244 | tcp | platform-net |
| edge-metrics | 50245 | tcp | observability |
| edge-trace | 50246 | tcp | observability |
| edge-cache | 50247 | tcp | build-systems |
| edge-registry | 50248 | tcp | build-systems |
| edge-auth | 50249 | tcp | identity |
| edge-policy | 50250 | tcp | identity |
| edge-forward | 50251 | tcp | platform-net |
| edge-control | 50252 | tcp | platform-net |
| edge-debug | 50253 | tcp | developer-tools |
| edge-replay | 50254 | tcp | developer-tools |
| edge-snapshot | 50255 | tcp | release-eng |
| edge-sync | 50256 | tcp | release-eng |
| edge-drain | 50257 | tcp | sre |
| edge-quarantine | 50258 | tcp | sre |

The listener registry is referenced by the generated nftables fragment and by the smoke-test harness. Ports in this range are not allocated to application containers on the same host profile.

## Environment Variables

The proxy binary reads environment variables from the systemd environment file and from container runtime overrides. The names below are stable keys used by the deployment templates. Empty values are valid for optional integrations, but required keys are validated during startup.

```dotenv
EDGE_PROXY_MODE=dev
EDGE_PROXY_REGION=dev-east
EDGE_PROXY_CLUSTER=edge-lab-a
EDGE_PROXY_BIND_ADDR=0.0.0.0
EDGE_PROXY_TARGET=service-discovery.internal
EDGE_PROXY_TIMEOUT_MS=2500
EDGE_PROXY_RETRY_LIMIT=3
EDGE_PROXY_TLS_CERT=/etc/edge/certs/proxy.crt
EDGE_PROXY_TLS_KEY=/etc/edge/certs/proxy.key
EDGE_PROXY_CA_BUNDLE=/etc/edge/certs/ca.pem
EDGE_PROXY_LOG_LEVEL=info
EDGE_PROXY_METRICS_PATH=/metrics
EDGE_PROXY_HEALTH_PATH=/healthz
EDGE_PROXY_CONFIG_HASH=unset
EDGE_PROXY_DRAIN_SECONDS=30
EDGE_PROXY_AUDIT_TOPIC=edge.proxy.audit
```

### Variable Semantics

| Variable | Description |
|---|---|
| EDGE_PROXY_MODE | Runtime mode used by feature gates. |
| EDGE_PROXY_REGION | Region label attached to logs and metrics. |
| EDGE_PROXY_CLUSTER | Cluster identifier used by inventory reconciliation. |
| EDGE_PROXY_BIND_ADDR | Local bind address for TCP listeners. |
| EDGE_PROXY_TARGET | Upstream target name or address for forwarded traffic. |
| EDGE_PROXY_TIMEOUT_MS | Upstream connection timeout in milliseconds. |
| EDGE_PROXY_RETRY_LIMIT | Maximum retry count for transient upstream failures. |
| EDGE_PROXY_TLS_CERT | Certificate path for TLS-enabled listeners. |
| EDGE_PROXY_TLS_KEY | Private key path for TLS-enabled listeners. |
| EDGE_PROXY_CA_BUNDLE | CA bundle path for upstream verification. |
| EDGE_PROXY_LOG_LEVEL | Structured logging level. |
| EDGE_PROXY_METRICS_PATH | HTTP path for metrics scraping. |
| EDGE_PROXY_HEALTH_PATH | HTTP path for health checks. |
| EDGE_PROXY_CONFIG_HASH | Optional immutable configuration hash. |
| EDGE_PROXY_DRAIN_SECONDS | Grace period used during listener drain. |
| EDGE_PROXY_AUDIT_TOPIC | Audit event topic for configuration changes. |

## Deployed File Layout

The edge host image uses `/etc/edge` for runtime configuration and `/var/lib/edge` for generated state. The following paths are tracked by the packaging manifest and configuration validation tests.

```text
/etc/edge/agent.toml
/etc/edge/agents.toml
/etc/edge/proxy.toml
/etc/edge/proxies.toml
/etc/edge/proxy.d/routes.toml
/etc/edge/proxy.d/route.toml
/etc/edge/proxy.d/listeners.toml
/etc/edge/proxy.d/listener.toml
/etc/edge/network.toml
/etc/edge/networks.toml
/etc/edge/firewall.toml
/etc/edge/firewalls.toml
/etc/edge/certs/proxy.crt
/etc/edge/certs/proxy.key
/etc/edge/certs/ca.pem
/etc/edge/systemd/edge-proxy.env
```

### Primary Proxy Configuration

The proxy configuration file is a TOML document with listener, upstream, and diagnostics sections. The package installs a default file during image creation, and environment-specific overlays may replace selected values during provisioning.

```toml
[proxy]
name = "edge-forward"
profile = "dev-east"
config_version = 4

[listener]
bind = "0.0.0.0"
port = 50251
protocol = "tcp"

[upstream]
target_env = "EDGE_PROXY_TARGET"
connect_timeout_ms = 2500
retry_limit = 3

[diagnostics]
health_path = "/healthz"
metrics_path = "/metrics"
```

## Validation Notes

Configuration validation is performed by the image test suite before publishing a host artifact. The validator checks that the gateway address belongs to the expected subnet, that the listener port is present in the service registry, that required environment variables are declared, and that all referenced files exist in the package manifest.

The static reference values in this document are not a live inventory feed. Production inventory is maintained separately by the network source-of-truth service, while this workspace remains a reproducible reference for development and benchmark environments.
