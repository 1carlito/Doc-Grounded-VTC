# BoxEdger Warranty Claims Desk Reference

This workspace supports retail logistics warranty intake for appliance, fixture, and packaged electronics orders routed through the BoxEdger inventory network. The material below is a static reference for claim triage, customer contact verification, service-address normalization, and internal warranty claim links. It is maintained with the order operations repository and mirrors the values used in staging fixtures, QA scripts, and desk-side lookup sheets.

## Repository Layout

```text
boxedger-warranty-desk/
├── README.md
├── config/
│   ├── warranty-routing.yml
│   ├── carrier-service-zones.yml
│   ├── address-normalization.yml
│   └── contact-validation.yml
├── fixtures/
│   ├── warranty-claims.csv
│   ├── customer-phones.csv
│   ├── service-addresses.csv
│   └── claim-links.csv
├── scripts/
│   ├── import_claims.py
│   ├── normalize_addresses.py
│   ├── validate_contacts.py
│   └── reconcile_warranty_urls.py
└── docs/
    ├── intake-runbook.md
    ├── escalation-matrix.md
    └── qa-reference.md
```

## Warranty Intake Scope

Warranty claims are created when a customer reports a covered defect, missing component, transit-related failure, or installation issue within the eligible coverage window. Intake records are keyed by the warranty claim identifier and linked to the inventory service URL. Customer phone numbers are retained only for operational callback, carrier coordination, and service appointment confirmation.

The desk uses three independent checks before a claim is considered ready for routing:

1. Contact record has a normalized North American phone number.
2. Service address resolves to a supported delivery or technician zone.
3. Warranty claim URL resolves to an active claim page in the inventory portal.

## Customer Callback Fixture

The following phone numbers appear in the `fixtures/customer-phones.csv` seed file used by QA and desk training environments. They are formatted as stored after normalization and are grouped with the same callback source and retention policy.

| contact_key | callback_phone | source_queue | retention_class |
|---|---:|---|---|
| cbk-atl-041 | 470-555-0102 | warranty-intake | standard |
| cbk-atl-042 | 470-555-0118 | warranty-intake | standard |
| cbk-atl-043 | 470-555-0124 | warranty-intake | standard |
| cbk-atl-044 | 470-555-0137 | warranty-intake | standard |
| cbk-atl-045 | 470-555-0146 | warranty-intake | standard |
| cbk-atl-046 | 470-555-0159 | warranty-intake | standard |
| cbk-atl-047 | 470-555-0163 | warranty-intake | standard |
| cbk-atl-048 | 470-555-0175 | warranty-intake | standard |
| cbk-atl-049 | 470-555-0181 | warranty-intake | standard |
| cbk-atl-050 | 470-555-0194 | warranty-intake | standard |
| cbk-atl-051 | 470-555-0206 | warranty-intake | standard |
| cbk-atl-052 | 470-555-0217 | warranty-intake | standard |
| cbk-atl-053 | 470-555-0228 | warranty-intake | standard |
| cbk-atl-054 | 470-555-0239 | warranty-intake | standard |
| cbk-atl-055 | 470-555-0245 | warranty-intake | standard |
| cbk-atl-056 | 470-555-0256 | warranty-intake | standard |

### Contact Validation Notes

Phone values in the callback fixture are not used as authentication secrets. The validation job checks length, area-code allowlisting, duplicate suppression, and opt-out status. Failed rows are written to `tmp/contact-validation-rejects.csv` with the original contact key and the validation reason. The desk UI displays only the normalized value and the last successful verification timestamp.

## Service Address Fixture

The address normalization fixture contains service destinations used for warranty routing tests. These entries share the same regional service model and are intentionally similar to exercise suite, unit, and street-name parsing.

| address_key | service_address | zone | technician_pool |
|---|---|---|---|
| svc-flg-301 | 6382 Grayfen Avenue, Suite 101, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-302 | 6384 Grayfen Avenue, Suite 120, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-303 | 6386 Grayfen Avenue, Suite 205, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-304 | 6388 Grayfen Avenue, Suite 210, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-305 | 6390 Grayfen Avenue, Suite 305, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-306 | 6392 Grayfen Avenue, Suite 310, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-307 | 6394 Grayfen Avenue, Suite 315, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-308 | 6396 Grayfen Avenue, Suite 320, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-309 | 6398 Grayfen Avenue, Suite 325, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-310 | 6400 Grayfen Avenue, Suite 330, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-311 | 6402 Grayfen Avenue, Suite 335, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-312 | 6404 Grayfen Avenue, Suite 340, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-313 | 6406 Grayfen Avenue, Suite 345, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-314 | 6408 Grayfen Avenue, Suite 350, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-315 | 6410 Grayfen Avenue, Suite 355, Flagstaff, AZ 86001 | AZ-North | pool-canyon |
| svc-flg-316 | 6412 Grayfen Avenue, Suite 360, Flagstaff, AZ 86001 | AZ-North | pool-canyon |

### Address Normalization Rules

The address parser preserves suite numbers, expands directional abbreviations only when present in the source, and rejects records without city, state, and postal code. Flagstaff service addresses in postal code `86001` are assigned to the `AZ-North` zone unless an override exists in `config/carrier-service-zones.yml`. Technician pools are selected after the warranty category is known, but the address fixture stores the default pool for deterministic tests.

## Warranty Claim URL Fixture

The claim-link fixture maps warranty identifiers to internal inventory portal URLs. These URLs are used by reconciliation jobs and by the desk UI to open the canonical claim record. All entries below use the same host and path structure.

| claim_id | warranty_url | status | queue |
|---|---|---|---|
| WTY-1214 | https://inventory.boxedger.example.org/warranty/claims/WTY-1214 | open | appliance-review |
| WTY-1215 | https://inventory.boxedger.example.org/warranty/claims/WTY-1215 | open | appliance-review |
| WTY-1216 | https://inventory.boxedger.example.org/warranty/claims/WTY-1216 | pending-docs | appliance-review |
| WTY-1217 | https://inventory.boxedger.example.org/warranty/claims/WTY-1217 | open | appliance-review |
| WTY-1218 | https://inventory.boxedger.example.org/warranty/claims/WTY-1218 | carrier-hold | appliance-review |
| WTY-1219 | https://inventory.boxedger.example.org/warranty/claims/WTY-1219 | open | appliance-review |
| WTY-1220 | https://inventory.boxedger.example.org/warranty/claims/WTY-1220 | pending-docs | appliance-review |
| WTY-1221 | https://inventory.boxedger.example.org/warranty/claims/WTY-1221 | open | appliance-review |
| WTY-1222 | https://inventory.boxedger.example.org/warranty/claims/WTY-1222 | open | appliance-review |
| WTY-1223 | https://inventory.boxedger.example.org/warranty/claims/WTY-1223 | carrier-hold | appliance-review |
| WTY-1224 | https://inventory.boxedger.example.org/warranty/claims/WTY-1224 | open | appliance-review |
| WTY-1225 | https://inventory.boxedger.example.org/warranty/claims/WTY-1225 | pending-docs | appliance-review |
| WTY-1226 | https://inventory.boxedger.example.org/warranty/claims/WTY-1226 | open | appliance-review |
| WTY-1227 | https://inventory.boxedger.example.org/warranty/claims/WTY-1227 | open | appliance-review |
| WTY-1228 | https://inventory.boxedger.example.org/warranty/claims/WTY-1228 | carrier-hold | appliance-review |
| WTY-1229 | https://inventory.boxedger.example.org/warranty/claims/WTY-1229 | open | appliance-review |

## Routing Configuration Excerpt

```yaml
warranty_routing:
  default_queue: appliance-review
  callback_required: true
  address_zone_required: true
  url_resolution_required: true
  supported_regions:
    - AZ-North
    - AZ-Central
    - NM-North
  technician_pools:
    AZ-North: pool-canyon
    AZ-Central: pool-desert
    NM-North: pool-mesa
```

## Reconciliation Behavior

The nightly reconciliation job compares the claim-link fixture with the inventory portal export. A claim is marked inconsistent when the URL path identifier does not match the claim identifier, when the portal returns an inactive status for an open desk record, or when the queue assignment differs from the routing configuration. Contact and address fixtures are not exported outside the QA environment.

## Data Handling

Warranty desk artifacts may contain customer contact details and service destinations. Local copies are limited to development and QA workspaces. Generated reports are written under `tmp/` and excluded from version control. Production exports use tokenized customer identifiers and omit callback phone numbers unless a carrier appointment workflow requires direct contact.
