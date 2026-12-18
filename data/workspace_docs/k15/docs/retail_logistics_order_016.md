# Frostline Retail Logistics Warranty Claims Reference

This repository contains static reference material used by the retail logistics order support team when validating freezer warranty claims, device registrations, and return authorization records. The warranty workflow covers store-owned cold-chain equipment, customer-facing freezer lockers, and regional depot replacements. The information below is maintained as a workspace artifact for claim triage, not as a live source of truth.

## Claim Portal Routes

Warranty claim links are grouped by equipment family and claim queue. The following freezer claim routes are used in internal order notes, depot manifests, and support case attachments. All routes use the same host and path convention.

| Route key | Warranty claim URL | Queue |
|---|---|---|
| freezer-1546 | https://warranty.frostline.example.net/claims/freezer-1546 | intake |
| freezer-1547 | https://warranty.frostline.example.net/claims/freezer-1547 | intake |
| freezer-1548 | https://warranty.frostline.example.net/claims/freezer-1548 | intake |
| freezer-1549 | https://warranty.frostline.example.net/claims/freezer-1549 | intake |
| freezer-1550 | https://warranty.frostline.example.net/claims/freezer-1550 | review |
| freezer-1551 | https://warranty.frostline.example.net/claims/freezer-1551 | review |
| freezer-1552 | https://warranty.frostline.example.net/claims/freezer-1552 | review |
| freezer-1553 | https://warranty.frostline.example.net/claims/freezer-1553 | review |
| freezer-1554 | https://warranty.frostline.example.net/claims/freezer-1554 | review |
| freezer-1555 | https://warranty.frostline.example.net/claims/freezer-1555 | depot |
| freezer-1556 | https://warranty.frostline.example.net/claims/freezer-1556 | depot |
| freezer-1557 | https://warranty.frostline.example.net/claims/freezer-1557 | depot |
| freezer-1558 | https://warranty.frostline.example.net/claims/freezer-1558 | depot |
| freezer-1559 | https://warranty.frostline.example.net/claims/freezer-1559 | depot |
| freezer-1560 | https://warranty.frostline.example.net/claims/freezer-1560 | depot |
| freezer-1561 | https://warranty.frostline.example.net/claims/freezer-1561 | depot |

## Device Serial Registry Extract

Device serials identify individual freezer controllers or sensor hubs. Serial values are copied from the asset plate, the installation manifest, or the telemetry enrollment record. The registry extract below is representative of the AX4 controller family used in warranty claim matching.

| Device serial | Asset class | Last known channel |
|---|---|---|
| DEV-AX4-7695 | controller | north-retail |
| DEV-AX4-7696 | controller | north-retail |
| DEV-AX4-7697 | controller | north-retail |
| DEV-AX4-7698 | controller | central-retail |
| DEV-AX4-7699 | controller | central-retail |
| DEV-AX4-7700 | controller | central-retail |
| DEV-AX4-7701 | controller | central-retail |
| DEV-AX4-7702 | controller | south-retail |
| DEV-AX4-7703 | controller | south-retail |
| DEV-AX4-7704 | controller | south-retail |
| DEV-AX4-7705 | controller | west-retail |
| DEV-AX4-7706 | controller | west-retail |
| DEV-AX4-7707 | controller | west-retail |
| DEV-AX4-7708 | controller | west-retail |
| DEV-AX4-7709 | controller | depot-spare |
| DEV-AX4-7710 | controller | depot-spare |

## Model Number Crosswalk

Model numbers are used to determine warranty coverage, replacement compatibility, and freight handling requirements. LUNA-series models share compressor assemblies but differ by cabinet size, door configuration, and firmware baseline.

| Model number | Cabinet profile | Warranty family |
|---|---|---|
| MDL-LUNA-58 | compact single-door | LUNA-A |
| MDL-LUNA-59 | compact single-door | LUNA-A |
| MDL-LUNA-60 | compact single-door | LUNA-A |
| MDL-LUNA-61 | compact glass-door | LUNA-A |
| MDL-LUNA-62 | compact glass-door | LUNA-A |
| MDL-LUNA-63 | midline single-door | LUNA-B |
| MDL-LUNA-64 | midline single-door | LUNA-B |
| MDL-LUNA-65 | midline glass-door | LUNA-B |
| MDL-LUNA-66 | midline glass-door | LUNA-B |
| MDL-LUNA-67 | midline dual-zone | LUNA-B |
| MDL-LUNA-68 | midline dual-zone | LUNA-B |
| MDL-LUNA-69 | full-height single-door | LUNA-C |
| MDL-LUNA-70 | full-height single-door | LUNA-C |
| MDL-LUNA-71 | full-height glass-door | LUNA-C |
| MDL-LUNA-72 | full-height glass-door | LUNA-C |
| MDL-LUNA-73 | full-height dual-zone | LUNA-C |

## Warranty Status Codes

Warranty status codes appear in order notes, claim exports, and depot receiving logs. These codes are intentionally short because they are also printed on carton labels and handheld scanner screens.

| Status code | Meaning | Typical owner |
|---|---|---|
| NEW | newly opened claim | support intake |
| ACK | acknowledged by warranty desk | support intake |
| TRI | triage in progress | warranty analyst |
| DOC | documentation pending | warranty analyst |
| ELG | eligibility confirmed | warranty analyst |
| DEN | coverage denied | warranty analyst |
| RMA | return merchandise authorization issued | depot coordinator |
| SHP | replacement shipment created | logistics coordinator |
| PCK | replacement picked | warehouse |
| TRN | replacement in transit | carrier desk |
| DLV | replacement delivered | carrier desk |
| REC | defective unit received | depot receiving |
| TST | bench test in progress | repair bench |
| CLS | claim closed | warranty desk |
| ESC | escalated for exception review | operations lead |
| HLD | administrative hold | operations lead |

## Claim Record Shape

Warranty claim exports are stored as newline-delimited JSON in the order support archive. The fields below are stable across freezer claims and are used by downstream reconciliation jobs.

```json
{
  "claim_url": "https://warranty.frostline.example.net/claims/freezer-1558",
  "device_serial": "DEV-AX4-7708",
  "model_number": "MDL-LUNA-72",
  "status_code": "TRI",
  "order_channel": "retail-logistics",
  "failure_category": "temperature-drift",
  "depot_region": "west",
  "replacement_required": true
}
```

## Operational Notes

- Claim URLs are retained in order notes exactly as generated by the warranty portal.
- Device serials beginning with `DEV-AX4` belong to the AX4 controller generation and should not be confused with cabinet model numbers.
- Model numbers beginning with `MDL-LUNA` describe the freezer cabinet and warranty family, not the installed controller.
- Status codes are stored as uppercase three-letter values in exports and scanner logs.
- Depot queues may contain multiple claims for the same model number when a regional batch replacement is active.

## Repository Layout

```text
warranty-reference/
├── README.md
├── claims/
│   ├── freezer-routes.md
│   ├── freezer-route-archive.csv
│   └── portal-hosts.md
├── devices/
│   ├── ax4-serial-registry.csv
│   ├── ax4-controller-notes.md
│   └── enrollment-snapshots/
├── models/
│   ├── luna-model-crosswalk.csv
│   ├── luna-cabinet-profiles.md
│   └── replacement-compatibility.md
└── statuses/
    ├── warranty-status-codes.md
    ├── depot-status-map.csv
    └── scanner-label-codes.md
```

## Data Stewardship

The warranty operations team owns the status-code table and the claim route inventory. Retail logistics owns the device serial registry and model crosswalk. Archived extracts are refreshed after monthly reconciliation and retained for audit comparison with order management records.
