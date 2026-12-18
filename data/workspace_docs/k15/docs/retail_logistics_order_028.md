# Canyon Parts Warranty Claims Desk Reference

This repository contains static reference material used by the retail logistics order team for warranty claim intake, device lookup, and fulfillment routing. The warranty desk supports replacement authorization for field-installed ventilation, pump, and air-handling components sold through Canyon Parts distribution channels. The files in this workspace are maintained as operational documentation and are not generated from customer messages.

## Scope

Warranty claim records are keyed by a claim URL, a device serial, a model number, and a warranty status code. Intake agents use these values to reconcile the customer-facing claim portal with the internal order ledger and the warehouse return authorization queue.

Primary workflow stages:

1. Claim portal record is opened from the warranty URL.
2. Device serial is matched against the shipment manifest.
3. Model number is checked against the eligible replacement matrix.
4. Warranty status is recorded in the order exception tracker.
5. Replacement or denial disposition is synchronized to the logistics queue.

## Claim Portal URL Index

The following claim URLs are examples of active or recently archived warranty portal records on the Canyon Parts warranty host. They share the same claim namespace and are used by support tooling, browser bookmarks, and audit exports.

| Claim URL | Queue | Notes |
|---|---:|---|
| https://warranty.canyonparts.example.com/claims/pump-1954 | pump | archived intake record |
| https://warranty.canyonparts.example.com/claims/pump-1957 | pump | replacement review |
| https://warranty.canyonparts.example.com/claims/pump-1958 | pump | carrier inspection attached |
| https://warranty.canyonparts.example.com/claims/pump-1960 | pump | awaiting serial confirmation |
| https://warranty.canyonparts.example.com/claims/pump-1961 | pump | duplicate check complete |
| https://warranty.canyonparts.example.com/claims/pump-1963 | pump | warehouse photo set linked |
| https://warranty.canyonparts.example.com/claims/pump-1964 | pump | customer invoice matched |
| https://warranty.canyonparts.example.com/claims/pump-1966 | pump | return label issued |
| https://warranty.canyonparts.example.com/claims/pump-1967 | pump | pending disposition |
| https://warranty.canyonparts.example.com/claims/pump-1969 | pump | portal record retained for audit |
| https://warranty.canyonparts.example.com/claims/pump-1970 | pump | replacement order staged |
| https://warranty.canyonparts.example.com/claims/pump-1972 | pump | vendor review requested |
| https://warranty.canyonparts.example.com/claims/pump-1973 | pump | intake validation complete |
| https://warranty.canyonparts.example.com/claims/pump-1975 | pump | closed after credit memo |
| https://warranty.canyonparts.example.com/claims/pump-1976 | pump | parts inspection pending |
| https://warranty.canyonparts.example.com/claims/pump-1978 | pump | archived after denial |

## Device Serial Registry

Device serials are assigned by product family and are stored in the order ledger exactly as printed on the carton label. The `DEV-VENT` prefix is reserved for ventilation assemblies and related air movement devices. Serial values in this table are representative of the same structural family and may appear in warranty exports, return labels, or warehouse scan logs.

| Device Serial | Product Family | Ledger Source |
|---|---|---|
| DEV-VENT-31 | ventilation assembly | outbound manifest |
| DEV-VENT-32 | ventilation assembly | outbound manifest |
| DEV-VENT-34 | ventilation assembly | carton scan |
| DEV-VENT-35 | ventilation assembly | carton scan |
| DEV-VENT-37 | ventilation assembly | invoice attachment |
| DEV-VENT-38 | ventilation assembly | invoice attachment |
| DEV-VENT-39 | ventilation assembly | return authorization |
| DEV-VENT-41 | ventilation assembly | return authorization |
| DEV-VENT-42 | ventilation assembly | warehouse exception |
| DEV-VENT-44 | ventilation assembly | warranty claim ledger |
| DEV-VENT-45 | ventilation assembly | warranty claim ledger |
| DEV-VENT-46 | ventilation assembly | replacement shipment |
| DEV-VENT-48 | ventilation assembly | replacement shipment |
| DEV-VENT-49 | ventilation assembly | vendor batch file |
| DEV-VENT-51 | ventilation assembly | vendor batch file |
| DEV-VENT-52 | ventilation assembly | service desk import |

## Model Number Matrix

Model numbers identify the sellable configuration rather than the individual device. The `MDL-AERO` series covers compact air-handling modules, including pump-assisted ventilation kits and replacement blower assemblies. Eligibility rules are maintained by product operations and referenced by the warranty desk during claim triage.

| Model Number | Replacement Class | Warranty Window |
|---|---|---|
| MDL-AERO-07 | compact air module | standard |
| MDL-AERO-08 | compact air module | standard |
| MDL-AERO-10 | compact air module | standard |
| MDL-AERO-11 | compact air module | extended |
| MDL-AERO-12 | compact air module | extended |
| MDL-AERO-14 | compact air module | standard |
| MDL-AERO-15 | compact air module | standard |
| MDL-AERO-16 | compact air module | extended |
| MDL-AERO-18 | compact air module | extended |
| MDL-AERO-19 | compact air module | standard |
| MDL-AERO-20 | compact air module | standard |
| MDL-AERO-21 | compact air module | extended |
| MDL-AERO-23 | compact air module | standard |
| MDL-AERO-24 | compact air module | standard |
| MDL-AERO-26 | compact air module | extended |
| MDL-AERO-27 | compact air module | standard |

## Warranty Status Codes

Warranty status codes are stored as uppercase operational values in the order exception tracker. These codes are intentionally short so they can be displayed in warehouse handheld screens, customer service dashboards, and nightly reconciliation reports.

| Status Code | Meaning | Downstream Handling |
|---|---|---|
| WTY-OPEN | claim opened | intake queue |
| WTY-PENDING | awaiting documentation | service desk hold |
| WTY-REVIEW | under warranty review | product operations |
| WTY-VERIFY | serial verification required | ledger reconciliation |
| WTY-APPROVED | replacement approved | fulfillment release |
| WTY-DENIED | warranty denied | customer notification |
| WTY-CREDIT | credit memo authorized | finance export |
| WTY-RETURN | return required | reverse logistics |
| WTY-INSPECT | inspection required | warehouse bench |
| WTY-CLOSED | claim closed | archive and audit |
| WTY-ESCALATED | escalation active | supervisor queue |
| WTY-DUPLICATE | duplicate claim detected | merge review |
| WTY-VOID | claim voided | no fulfillment action |
| WTY-HOLD | administrative hold | exception queue |
| WTY-REPLACED | replacement shipped | shipment confirmation |
| WTY-ARCHIVED | historical record | cold storage |

## Intake Record Shape

Warranty intake exports use a flat JSON object for each claim. The values below illustrate the expected field names and value formats used by the desk tooling.

```json
{
  "claim_url": "https://warranty.canyonparts.example.com/claims/pump-1969",
  "device_serial": "DEV-VENT-44",
  "model_number": "MDL-AERO-19",
  "warranty_status": "WTY-CLOSED",
  "channel": "retail_logistics_order",
  "scenario": "warranty_claim"
}
```

## Repository Layout

```text
warranty-desk/
├── README.md
├── config/
│   ├── claim-status-codes.md
│   ├── model-eligibility-matrix.csv
│   └── portal-hosts.md
├── exports/
│   ├── daily-claim-ledger.csv
│   ├── device-serial-registry.csv
│   └── warranty-url-index.csv
├── runbooks/
│   ├── claim-intake.md
│   ├── replacement-authorization.md
│   └── reverse-logistics.md
└── samples/
    ├── intake-record.json
    └── order-exception-row.json
```

## Reconciliation Notes

The warranty desk treats the claim URL as the portal source of truth, while the device serial and model number are validated against the retail order ledger. A closed warranty status does not necessarily imply that a replacement was shipped; it only indicates that the claim lifecycle has reached a terminal state in the warranty system. Fulfillment confirmation remains in the logistics order system and is reconciled separately during nightly batch processing.

When a claim involves a ventilation assembly, the `DEV-VENT` serial family and `MDL-AERO` model family are commonly reviewed together because carton labels may include both values. The status code is copied into the exception tracker without translation so that audit exports remain consistent across customer service, warehouse operations, and finance reporting.
