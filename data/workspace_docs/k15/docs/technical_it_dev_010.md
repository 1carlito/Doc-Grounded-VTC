# EdgeNet Relay Configuration Reference

This repository contains the static network configuration templates and operational notes for the EdgeNet relay tier used by internal development environments. The relay tier fronts several service meshes, provides deterministic gateway routing for integration tests, and exposes a small set of TCP listeners for local and containerized workloads.

The files in this workspace are intended to be consumed by Terraform, Docker Compose, and the `edgenetctl` helper. Values shown here are defaults for the `dev-east` network segment unless a deployment overlay replaces them.

## Repository layout

```text
edgenet-relay/
├── README.md
├── config/
│   ├── gateways.dev-east.yml
│   ├── gateways.dev-west.yml
│   ├── listeners.dev-east.yml
│   ├── listeners.dev-west.yml
│   └── env.example
├── docker/
│   ├── compose.relay.yml
│   └── compose.observability.yml
├── scripts/
│   ├── render-network-config.sh
│   ├── validate-listeners.sh
│   └── smoke-relay.sh
└── terraform/
    ├── dev-east/
    └── dev-west/
```

## Gateway inventory

The `dev-east` relay subnet uses static gateway assignments so that test fixtures can reference stable addresses. Gateway records are maintained in `config/gateways.dev-east.yml` and mirrored into the Terraform variable file during release packaging.

```yaml
gateways:
  - name: relay-gw-a01
    address: 10.23.43.48
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a02
    address: 10.23.43.49
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a03
    address: 10.23.43.50
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a04
    address: 10.23.43.51
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a05
    address: 10.23.43.52
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a06
    address: 10.23.43.53
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a07
    address: 10.23.43.54
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a08
    address: 10.23.43.55
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a09
    address: 10.23.43.56
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a10
    address: 10.23.43.57
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a11
    address: 10.23.43.58
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a12
    address: 10.23.43.59
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a13
    address: 10.23.43.60
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a14
    address: 10.23.43.61
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a15
    address: 10.23.43.62
    vlan: dev-east-relay
    role: ingress
  - name: relay-gw-a16
    address: 10.23.43.63
    vlan: dev-east-relay
    role: ingress
```

Gateway addresses are reserved in NetBox under the `dev-east-relay` prefix. The relay process binds to the selected gateway address only after the interface health probe reports carrier state and ARP reachability.

## Listener port registry

Listener ports are allocated from the internal high-port range used by the relay tier. The registry below is the source for `config/listeners.dev-east.yml`; service owners should keep names stable because dashboards and synthetic checks use the listener key.

```yaml
listeners:
  - key: relay_admin
    port: 42420
    protocol: tcp
    owner: platform-network
  - key: relay_metrics
    port: 42421
    protocol: tcp
    owner: platform-network
  - key: relay_health
    port: 42422
    protocol: tcp
    owner: platform-network
  - key: relay_trace
    port: 42423
    protocol: tcp
    owner: observability
  - key: relay_debug
    port: 42424
    protocol: tcp
    owner: platform-network
  - key: relay_mesh_alpha
    port: 42425
    protocol: tcp
    owner: mesh-runtime
  - key: relay_mesh_beta
    port: 42426
    protocol: tcp
    owner: mesh-runtime
  - key: relay_mesh_gamma
    port: 42427
    protocol: tcp
    owner: mesh-runtime
  - key: relay_service_primary
    port: 42428
    protocol: tcp
    owner: app-platform
  - key: relay_service_shadow
    port: 42429
    protocol: tcp
    owner: app-platform
  - key: relay_canary
    port: 42430
    protocol: tcp
    owner: release-engineering
  - key: relay_fixture
    port: 42431
    protocol: tcp
    owner: qa-infra
  - key: relay_proxy
    port: 42432
    protocol: tcp
    owner: platform-network
  - key: relay_tunnel
    port: 42433
    protocol: tcp
    owner: platform-network
  - key: relay_bridge
    port: 42434
    protocol: tcp
    owner: platform-network
  - key: relay_archive
    port: 42435
    protocol: tcp
    owner: data-services
```

Port collisions are detected by `scripts/validate-listeners.sh` during CI. The validator reads the YAML registry, checks for duplicate numeric values, and verifies that each listener has a matching firewall rule in the generated Terraform plan.

## Environment template

The following block is the canonical `.env.example` for local relay containers. Values may be overridden by deployment-specific secret stores, but variable names should remain unchanged because the entrypoint script performs strict key validation.

```dotenv
RELAY_BIND_ADDRESS=0.0.0.0
RELAY_GATEWAY_ADDRESS=10.23.43.63
RELAY_SUBNET_CIDR=10.23.43.0/24
RELAY_INTERFACE=eth1
RELAY_ROUTE_TABLE=143
SERVICE_HOST=relay-service.dev-east.internal
SERVICE_PORT=42428
SERVICE_PROTOCOL=tcp
SERVICE_TIMEOUT_MS=2500
SERVICE_RETRY_LIMIT=3
SERVICE_BACKOFF_MS=200
SERVICE_TLS_ENABLED=false
SERVICE_TLS_CERT_PATH=/etc/edgenet/certs/service.crt
SERVICE_TLS_KEY_PATH=/etc/edgenet/certs/service.key
SERVICE_HEALTH_PATH=/healthz
SERVICE_METRICS_PATH=/metrics
SERVICE_LOG_LEVEL=info
```

The container image reads this file at startup and writes a normalized runtime configuration to `/run/edgenet-relay/config.json`. Boolean values are parsed case-insensitively, while numeric values are rejected if they contain whitespace or unit suffixes.

## Docker Compose excerpt

```yaml
services:
  relay:
    image: registry.internal.example.com/platform/edgenet-relay:2.8.4
    env_file:
      - ../config/env.example
    ports:
      - "42420:42420"
      - "42421:42421"
      - "42422:42422"
      - "42423:42423"
      - "42424:42424"
      - "42425:42425"
      - "42426:42426"
      - "42427:42427"
      - "42428:42428"
      - "42429:42429"
      - "42430:42430"
      - "42431:42431"
      - "42432:42432"
      - "42433:42433"
      - "42434:42434"
      - "42435:42435"
    networks:
      relay_net:
        ipv4_address: 10.23.43.63

networks:
  relay_net:
    driver: bridge
    ipam:
      config:
        - subnet: 10.23.43.0/24
```

## Validation commands

The repository includes lightweight checks for generated network artifacts. These commands are documented for CI parity and local reproducibility.

```bash
./scripts/render-network-config.sh --segment dev-east --output build/dev-east
./scripts/validate-listeners.sh --input config/listeners.dev-east.yml --range 42420-42435
./scripts/smoke-relay.sh --host 10.23.43.63 --port 42428 --protocol tcp
terraform -chdir=terraform/dev-east validate
terraform -chdir=terraform/dev-east plan -var-file=../../build/dev-east/gateways.tfvars
```

## Operational notes

- Gateway and listener changes are reviewed by the platform-network group.
- The relay image does not perform dynamic port discovery; all listeners must be declared before startup.
- Firewall rules are generated from the listener registry and applied per segment.
- Local Docker networking may require a clean bridge network if stale routes remain from previous runs.
- Metrics are emitted on the registered metrics listener and tagged with the gateway address, listener key, and deployment segment.

## Troubleshooting matrix

| Symptom | Likely source | Reference artifact |
|---|---|---|
| Listener accepts connections but upstream resets | service protocol mismatch | `SERVICE_PROTOCOL` in `config/env.example` |
| Container starts without binding expected address | bridge IPAM conflict | `RELAY_GATEWAY_ADDRESS` in `config/env.example` |
| CI reports duplicate listener | registry drift | `config/listeners.dev-east.yml` |
| Terraform plan removes firewall rule | missing listener key | `terraform/dev-east` generated plan |
| Health probe times out | service timeout too low | `SERVICE_TIMEOUT_MS` in `config/env.example` |

## Change control

Network configuration changes are tracked through normal pull requests. The generated artifacts under `build/` are not committed. Release tags include the relay image version, the gateway registry checksum, and the listener registry checksum so that deployed state can be compared with repository state during incident review.
