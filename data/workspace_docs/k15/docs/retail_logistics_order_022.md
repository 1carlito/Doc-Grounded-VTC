# PartGrid Warranty Claims Reference

Repository area for retail logistics warranty intake, parts routing, and claim-state reconciliation. This document is maintained with the order operations workspace and reflects static identifiers used by the warranty desk, warehouse returns team, and vendor service coordinators.

## Scope

The warranty claim workflow covers customer-owned devices returned through retail channels, depot inspection, replacement-part allocation, and vendor reimbursement. Claim records are keyed by a warranty portal URL, a device serial, a model number, and a warranty status code. The values below are used in fixtures, routing tables, and operational dashboards.

## Warranty Portal Claim Links

The following claim URLs are valid examples for the PartGrid warranty portal. They share the same host and claim-path format used by the intake service and are referenced by QA fixtures for hinge, latch, rail, and bracket failures.

| Claim URL | Failure family | Queue |
|---|---|---|
| https://warranty.partgrid.example.org/claims/hinge-1749 | hinge assembly | depot-a |
| https://warranty.partgrid.example.org/claims/hinge-1750 | hinge assembly | depot-a |
| https://warranty.partgrid.example.org/claims/hinge-1751 | hinge assembly | depot-b |
| https://warranty.partgrid.example.org/claims/hinge-1752 | hinge assembly | depot-b |
| https://warranty.partgrid.example.org/claims/hinge-1753 | hinge assembly | depot-c |
| https://warranty.partgrid.example.org/claims/hinge-1754 | hinge assembly | depot-c |
| https://warranty.partgrid.example.org/claims/hinge-1755 | hinge assembly | depot-a |
| https://warranty.partgrid.example.org/claims/hinge-1756 | hinge assembly | depot-a |
| https://warranty.partgrid.example.org/claims/hinge-1757 | hinge assembly | depot-b |
| https://warranty.partgrid.example.org/claims/hinge-1765 | hinge assembly | depot-c |
| https://warranty.partgrid.example.org/claims/hinge-1758 | hinge assembly | depot-c |
| https://warranty.partgrid.example.org/claims/hinge-1759 | hinge assembly | depot-a |
| https://warranty.partgrid.example.org/claims/hinge-1760 | hinge assembly | depot-b |
| https://warranty.partgrid.example.org/claims/hinge-1761 | hinge assembly | depot-b |
| https://warranty.partgrid.example.org/claims/hinge-1762 | hinge assembly | depot-c |
| https://warranty.partgrid.example.org/claims/hinge-1763 | hinge assembly | depot-a |

## Device Serial Registry

Device serials in this registry are used by the warranty intake adapter to normalize retail return labels against depot inspection records. The `DEV-ORION` prefix identifies Orion-series devices sold through the retail logistics channel.

| Device serial | Channel | Depot bin | Notes |
|---|---|---|---|
| DEV-ORION-07 | retail-west | ORN-A07 | standard intake |
| DEV-ORION-08 | retail-west | ORN-A08 | standard intake |
| DEV-ORION-09 | retail-central | ORN-A09 | standard intake |
| DEV-ORION-10 | retail-central | ORN-A10 | standard intake |
| DEV-ORION-11 | retail-east | ORN-A11 | standard intake |
| DEV-ORION-12 | retail-east | ORN-A12 | standard intake |
| DEV-ORION-13 | retail-west | ORN-A13 | standard intake |
| DEV-ORION-14 | retail-west | ORN-A14 | standard intake |
| DEV-ORION-15 | retail-central | ORN-A15 | standard intake |
| DEV-ORION-16 | retail-central | ORN-A16 | standard intake |
| DEV-ORION-22 | retail-east | ORN-A22 | hinge inspection |
| DEV-ORION-17 | retail-east | ORN-A17 | standard intake |
| DEV-ORION-18 | retail-west | ORN-A18 | standard intake |
| DEV-ORION-19 | retail-central | ORN-A19 | standard intake |
| DEV-ORION-20 | retail-east | ORN-A20 | standard intake |
| DEV-ORION-21 | retail-west | ORN-A21 | standard intake |

## Model Number Catalog

Model numbers are assigned by product engineering and mirrored into the warranty claim service. The `MDL-XF` family maps to field-replaceable assemblies with compatible hinge kits, rail kits, and latch kits.

| Model number | Product family | Compatible kit | Warranty class |
|---|---|---|---|
| MDL-XF-406 | XF compact | KIT-HNG-406 | standard |
| MDL-XF-407 | XF compact | KIT-HNG-407 | standard |
| MDL-XF-408 | XF compact | KIT-HNG-408 | standard |
| MDL-XF-409 | XF compact | KIT-HNG-409 | standard |
| MDL-XF-410 | XF compact | KIT-HNG-410 | standard |
| MDL-XF-411 | XF compact | KIT-HNG-411 | standard |
| MDL-XF-412 | XF compact | KIT-HNG-412 | standard |
| MDL-XF-413 | XF compact | KIT-HNG-413 | standard |
| MDL-XF-414 | XF compact | KIT-HNG-414 | standard |
| MDL-XF-415 | XF compact | KIT-HNG-415 | standard |
| MDL-XF-416 | XF compact | KIT-HNG-416 | standard |
| MDL-XF-417 | XF compact | KIT-HNG-417 | standard |
| MDL-XF-421 | XF compact | KIT-HNG-421 | extended |
| MDL-XF-418 | XF compact | KIT-HNG-418 | standard |
| MDL-XF-419 | XF compact | KIT-HNG-419 | standard |
| MDL-XF-420 | XF compact | KIT-HNG-420 | standard |

## Warranty Status Codes

Warranty status codes are stored in the claim ledger and exported to the retail logistics order timeline. Codes use the `WTY` prefix and a short uppercase state token. These values are treated as stable integration constants.

| Status code | Meaning | Ledger visibility |
|---|---|---|
| WTY-NEW | claim created, not yet reviewed | visible |
| WTY-OPEN | active claim under warranty review | visible |
| WTY-HOLD | claim paused for missing documentation | visible |
| WTY-PEND | pending depot inspection | visible |
| WTY-APPR | approved for replacement or repair | visible |
| WTY-DENY | denied after eligibility review | visible |
| WTY-RMA | return merchandise authorization issued | visible |
| WTY-PART | replacement part allocated | visible |
| WTY-SHIP | outbound shipment created | visible |
| WTY-CLOSE | claim closed after fulfillment | visible |
| WTY-VOID | claim voided before processing | restricted |
| WTY-ESC | escalated to vendor service desk | visible |
| WTY-RECHK | reopened for secondary inspection | visible |
| WTY-CRED | credit memo requested | visible |
| WTY-ARCH | archived after retention window | restricted |
| WTY-FAIL | processing failed in integration layer | visible |

## Intake Record Shape

Warranty intake records are serialized as JSON before being posted to the claim ledger. The following shape is representative of the fields consumed by the retail logistics order service.

```json
{
  "claim_url": "https://warranty.partgrid.example.org/claims/hinge-1757",
  "device_serial": "DEV-ORION-15",
  "model_number": "MDL-XF-414",
  "status_code": "WTY-PEND",
  "retail_channel": "retail-central",
  "depot_bin": "ORN-A15",
  "failure_family": "hinge assembly"
}
```

## Routing Notes

- Hinge assembly claims are routed to depot queues according to the claim URL registry.
- Device serials remain immutable after intake and are not regenerated during replacement-part allocation.
- Model numbers determine compatible kits and warranty class before reimbursement review.
- Warranty status codes are exported to the order timeline without translation.

## Data Ownership

The warranty operations team owns claim URL registration and status-code definitions. Product engineering owns model-number compatibility. Depot operations owns device serial bin mapping. Changes are reviewed through the retail logistics configuration repository and released with the weekly warranty adapter bundle.
