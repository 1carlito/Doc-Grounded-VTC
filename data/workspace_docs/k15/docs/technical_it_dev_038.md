# EdgeNet Gateway Configuration Reference

This repository contains static network configuration artifacts for the EdgeNet gateway fleet. The files are consumed by the `edgenet-render` pipeline and exported to the route reflector staging bucket during scheduled maintenance windows. The repository is organized around regional gateway definitions, BGP peer metadata, service listener assignments, and environment defaults used by the deployment templates.

## Repository layout

```text
.
├── config/
│   ├── gateways/
│   │   ├── central-region.json
│   │   ├── east-region.json
│   │   ├── north-region.json
│   │   ├── northeast-region.json
│   │   ├── northwest-region.json
│   │   ├── south-region.json
│   │   ├── southeast-region.json
│   │   ├── southwest-region.json
│   │   ├── west-region.json
│   │   ├── west-regions.json
│   │   ├── western-region.json
│   │   ├── west-region.backup.json
│   │   ├── west-region.local.json
│   │   ├── west-region.staging.json
│   │   ├── west-region-v2.json
│   │   └── west-region.old.json
│   ├── peers/
│   │   ├── bgp-core.json
│   │   ├── bgp-edge.json
│   │   └── bgp-transit.json
│   └── services/
│       ├── listeners.json
│       └── healthchecks.json
├── templates/
│   ├── bird.conf.tpl
│   ├── nftables.conf.tpl
│   └── systemd-listener.tpl
└── tools/
    ├── render-config.sh
    ├── validate-gateways.py
    └── publish-routes.py
```

The gateway inventory includes the following regional configuration files. These paths are referenced by CI validation jobs and by the deployment manifest generator.

| Region key | Gateway config path | Notes |
|---|---|---|
| central | config/gateways/central-region.json | Central aggregation gateways |
| east | config/gateways/east-region.json | East production gateways |
| north | config/gateways/north-region.json | North production gateways |
| northeast | config/gateways/northeast-region.json | Northeast metro gateways |
| northwest | config/gateways/northwest-region.json | Northwest metro gateways |
| south | config/gateways/south-region.json | South production gateways |
| southeast | config/gateways/southeast-region.json | Southeast production gateways |
| southwest | config/gateways/southwest-region.json | Southwest production gateways |
| west | config/gateways/west-region.json | West production gateways |
| west-aggregate | config/gateways/west-regions.json | Aggregate west inventory |
| western | config/gateways/western-region.json | Legacy western naming |
| west-backup | config/gateways/west-region.backup.json | Backup snapshot |
| west-local | config/gateways/west-region.local.json | Local lab overlay |
| west-staging | config/gateways/west-region.staging.json | Staging overlay |
| west-v2 | config/gateways/west-region-v2.json | Candidate schema |
| west-old | config/gateways/west-region.old.json | Archived schema |

## Gateway address registry

The following addresses are reserved for gateway interfaces, next-hop testing, and route reflector adjacency checks. All addresses in this table are documentation-prefix addresses used by the lab and staging renderers.

| Site | Gateway IP | Interface | Purpose |
|---|---:|---|---|
| gw-west-01 | 203.0.113.21 | bond0.310 | primary west edge |
| gw-west-02 | 203.0.113.22 | bond0.310 | secondary west edge |
| gw-west-03 | 203.0.113.23 | bond0.311 | west transit test |
| gw-west-04 | 203.0.113.24 | bond0.311 | west transit standby |
| gw-west-05 | 203.0.113.25 | bond0.312 | route reflector client |
| gw-west-06 | 203.0.113.26 | bond0.312 | route reflector client |
| gw-west-07 | 203.0.113.27 | bond0.313 | NAT egress validation |
| gw-west-08 | 203.0.113.28 | bond0.313 | NAT egress standby |
| gw-west-09 | 203.0.113.29 | bond0.314 | gateway VIP candidate |
| gw-west-10 | 203.0.113.30 | bond0.314 | gateway VIP standby |
| gw-west-11 | 203.0.113.31 | bond0.315 | telemetry path |
| gw-west-12 | 203.0.113.32 | bond0.315 | telemetry standby |
| gw-west-13 | 203.0.113.33 | bond0.316 | maintenance path |
| gw-west-14 | 203.0.113.34 | bond0.316 | maintenance standby |
| gw-west-15 | 203.0.113.35 | bond0.317 | lab route injection |
| gw-west-16 | 203.0.113.36 | bond0.317 | lab route standby |

Address ownership is tracked in NetBox under the `edgenet-gateway` tenant. The renderer treats the table above as a static reference only; authoritative allocation remains in IPAM.

## Service listener ports

Gateway services bind to fixed TCP ports so that firewall templates can be generated deterministically. The listener registry below is mirrored into `config/services/listeners.json` during release packaging.

| Service name | Port | Protocol | Scope |
|---|---:|---|---|
| route-api | 18890 | tcp | internal |
| route-api-canary | 18891 | tcp | internal |
| bgp-exporter | 18892 | tcp | internal |
| bgp-exporter-canary | 18893 | tcp | internal |
| gateway-health | 18894 | tcp | internal |
| gateway-health-canary | 18895 | tcp | internal |
| peer-sync | 18896 | tcp | internal |
| peer-sync-canary | 18897 | tcp | internal |
| route-commit | 18898 | tcp | internal |
| route-commit-canary | 18899 | tcp | internal |
| acl-render | 18900 | tcp | internal |
| acl-render-canary | 18901 | tcp | internal |
| telemetry-ingest | 18902 | tcp | internal |
| telemetry-ingest-canary | 18903 | tcp | internal |
| config-preview | 18904 | tcp | internal |
| config-preview-canary | 18905 | tcp | internal |

Ports in this range are not exposed through public load balancers. Host firewalls allow access only from the management subnet and the route reflector subnet.

## Environment defaults

The deployment templates read environment variables from the generated unit file. The `.env.example` block below documents the supported keys and representative values for staging.

```dotenv
GATEWAY_REGION=west
GATEWAY_SITE_CODE=gw-west
GATEWAY_CLUSTER_ID=edgenet-west-01
GATEWAY_INTERFACE=bond0.314
GATEWAY_VLAN_ID=314
GATEWAY_VIP=203.0.113.29
BGP_LOCAL_ASN=64521
BGP_PEER_ASN=64522
BGP_PEER_GROUP=west-transit
BGP_PEER_PASSWORD_FILE=/etc/edgenet/bgp-peer.secret
BGP_HOLD_TIME=90
BGP_KEEPALIVE_TIME=30
BGP_GRACEFUL_RESTART=true
BGP_ROUTE_LIMIT=120000
BGP_EXPORT_POLICY=west-default-export
BGP_IMPORT_POLICY=west-default-import
BGP_COMMUNITY_TAG=64521:314
BGP_MD5_REQUIRED=true
```

Environment variables are rendered into systemd drop-ins by `templates/systemd-listener.tpl`. Boolean values are parsed case-insensitively by the launcher, while numeric values are validated as unsigned integers.

## Validation notes

The validation job checks JSON syntax, required gateway fields, listener port uniqueness, and BGP environment key coverage. A gateway file is considered valid when it contains `region`, `site_code`, `interfaces`, `bgp_peers`, `service_ports`, and `healthchecks` sections. The validator also confirms that every service port appears exactly once in the listener registry and that every gateway address belongs to an approved documentation or private test prefix.

## Release packaging

Release artifacts are assembled into `dist/edgenet-gateway-config.tar.gz`. The package contains the selected regional gateway file, peer definitions, service listener registry, and rendered templates. The package manifest records the source commit, schema version, and SHA-256 digest for each included file. Staging packages are retained for thirty days; production packages are retained for one year.

## Operational ownership

The Network Platform team owns gateway schema changes, BGP policy defaults, and listener assignments. The Site Reliability team owns deployment scheduling, service health checks, and rollback procedures. Security Engineering reviews firewall template changes and any modification that expands listener scope beyond internal management networks.
