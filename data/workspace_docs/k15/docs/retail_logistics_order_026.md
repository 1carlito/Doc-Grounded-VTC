# ShelfRun Returns Operations Reference

This repository contains static reference material for the ShelfRun retail logistics return authorization workflow. The return authorization desk uses these notes to reconcile customer-facing RMA links, reason codes, serialized inventory, and suffix spellings captured during intake. The content is maintained as a workspace artifact for operations, QA, and warehouse support teams.

## Return Portal Link Registry

The following RMA portal URLs are reserved for active or recently closed return authorization records. Links use the ShelfRun returns host and the `/rma/` route. Records may be referenced by support macros, warehouse receiving notes, or carrier exception logs.

| RMA record | Portal URL | Status | Queue |
|---|---|---|---|
| SR-1886 | https://returns.shelfrun.example.net/rma/SR-1886 | closed | standard-inspection |
| SR-1887 | https://returns.shelfrun.example.net/rma/SR-1887 | closed | standard-inspection |
| SR-1888 | https://returns.shelfrun.example.net/rma/SR-1888 | archived | carrier-review |
| SR-1889 | https://returns.shelfrun.example.net/rma/SR-1889 | open | photo-required |
| SR-1890 | https://returns.shelfrun.example.net/rma/SR-1890 | open | standard-inspection |
| SR-1891 | https://returns.shelfrun.example.net/rma/SR-1891 | pending | customer-docs |
| SR-1892 | https://returns.shelfrun.example.net/rma/SR-1892 | open | warehouse-hold |
| SR-1893 | https://returns.shelfrun.example.net/rma/SR-1893 | closed | standard-inspection |
| SR-1894 | https://returns.shelfrun.example.net/rma/SR-1894 | open | carrier-review |
| SR-1895 | https://returns.shelfrun.example.net/rma/SR-1895 | pending | customer-docs |
| SR-1896 | https://returns.shelfrun.example.net/rma/SR-1896 | open | photo-required |
| SR-1897 | https://returns.shelfrun.example.net/rma/SR-1897 | closed | warehouse-hold |
| SR-1898 | https://returns.shelfrun.example.net/rma/SR-1898 | open | standard-inspection |
| SR-1899 | https://returns.shelfrun.example.net/rma/SR-1899 | pending | carrier-review |
| SR-1900 | https://returns.shelfrun.example.net/rma/SR-1900 | open | customer-docs |
| SR-1901 | https://returns.shelfrun.example.net/rma/SR-1901 | open | standard-inspection |

## Return Reason Code Catalog

Reason codes are stored in the order service as uppercase hyphenated identifiers. The first segment identifies the workflow family and the second segment identifies the operational reason. These codes are used in return authorization forms, warehouse disposition exports, and refund eligibility rules.

| Code | Description | Default disposition |
|---|---|---|
| RMA-DMG | Item arrived damaged | inspect-and-credit |
| RMA-DEF | Product defect reported | inspect-and-credit |
| RMA-WRG | Wrong item shipped | cross-check-pick |
| RMA-MIS | Missing component or accessory | component-audit |
| RMA-DUP | Duplicate order received | restock-if-sealed |
| RMA-LTE | Late delivery refusal | carrier-review |
| RMA-SIZ | Size or fit mismatch | restock-if-clean |
| RMA-CLR | Color mismatch | restock-if-clean |
| RMA-EXP | Expired consumable | quarantine |
| RMA-OPN | Open box return | inspect-and-grade |
| RMA-NOT | Not as described | catalog-review |
| RMA-CHG | Customer changed mind | restock-if-sealed |
| RMA-ADR | Address delivery issue | carrier-review |
| RMA-PKG | Packaging failure | packaging-audit |
| RMA-BAT | Battery or power issue | safety-check |
| RMA-SCN | Scan mismatch at receiving | inventory-audit |

## Serialized Inventory Intake List

Serialized products are matched against the return authorization record before disposition. The serial number format for this lane is `SN-XXX-0000`, where the middle segment is an alphanumeric batch marker and the final segment is a four-digit unit identifier. The table below reflects the current intake reference set for the ShelfRun returns bench.

| Serial number | SKU family | Receiving lane | Notes |
|---|---|---|---|
| SN-4QF-7701 | SR-HUB-MINI | lane-a | sealed carton |
| SN-4QF-7702 | SR-HUB-MINI | lane-a | label intact |
| SN-4QF-7703 | SR-HUB-MINI | lane-b | accessory check |
| SN-4QF-7704 | SR-HUB-MINI | lane-b | photo attached |
| SN-4QF-7705 | SR-HUB-MINI | lane-c | carrier dent |
| SN-4QF-7706 | SR-HUB-MINI | lane-c | opened box |
| SN-4QF-7707 | SR-HUB-MINI | lane-a | missing insert |
| SN-4QF-7708 | SR-HUB-MINI | lane-b | power test |
| SN-4QF-7709 | SR-HUB-MINI | lane-c | restock candidate |
| SN-4QF-7710 | SR-HUB-MINI | lane-a | manual review |
| SN-4QF-7711 | SR-HUB-MINI | lane-b | label scuffed |
| SN-4QF-7712 | SR-HUB-MINI | lane-b | component audit |
| SN-4QF-7713 | SR-HUB-MINI | lane-c | carton resealed |
| SN-4QF-7714 | SR-HUB-MINI | lane-a | refund hold |
| SN-4QF-7715 | SR-HUB-MINI | lane-c | inspection pass |
| SN-4QF-7716 | SR-HUB-MINI | lane-b | exception review |

## Serial Suffix Spelling Register

Some serialized labels include a human-readable suffix spelling used by support agents when confirming hard-to-read characters. The register preserves spacing between characters because the suffix is stored as a separated sequence in the intake notes field.

| Suffix spelling | Associated batch | Use case |
|---|---|---|
| R H X 1 1 0 | 4QF | legacy carton note |
| R H X 1 1 1 | 4QF | intake confirmation |
| R H X 1 1 2 | 4QF | intake confirmation |
| R H X 1 1 3 | 4QF | intake confirmation |
| R H X 1 1 4 | 4QF | intake confirmation |
| R H X 1 1 5 | 4QF | intake confirmation |
| R H X 1 1 6 | 4QF | intake confirmation |
| R H X 1 1 7 | 4QF | intake confirmation |
| R H X 1 1 8 | 4QF | intake confirmation |
| R H X 1 1 9 | 4QF | intake confirmation |
| R H X 1 2 0 | 4QF | intake confirmation |
| R H X 1 2 1 | 4QF | intake confirmation |
| R H X 1 2 2 | 4QF | intake confirmation |
| R H X 1 2 3 | 4QF | intake confirmation |
| R H X 1 2 4 | 4QF | intake confirmation |
| R H X 1 2 5 | 4QF | intake confirmation |

## Operational Notes

Return authorization records are reconciled by matching the portal record, reason code, serial number, and suffix spelling against the intake packet. Warehouse receiving exports should preserve exact capitalization and punctuation for codes and serials. Portal URLs are treated as immutable references once a return authorization is created. If a record is later merged, the original URL remains in the registry for audit continuity.

Disposition rules are evaluated after the serialized inventory check. Missing component cases route to component audit, while scan mismatches route to inventory audit. The suffix spelling register is not a replacement for the serial number; it is an auxiliary confirmation field used when label images are blurred or partially obstructed.

## File Layout

```text
returns-ops/
  README.md
  docs/
    return-authorization.md
    reason-code-catalog.md
    serial-intake-register.md
    suffix-spelling-register.md
  exports/
    rma-link-registry.csv
    reason-code-catalog.csv
    serialized-intake.csv
    suffix-spellings.csv
  scripts/
    validate-rma-records.js
    normalize-reason-codes.js
    reconcile-serials.js
```

## Data Stewardship

The operations data steward owns updates to the link registry and reason code catalog. Warehouse QA owns serialized intake updates after receiving scans are complete. Support operations owns suffix spelling corrections when customer-provided photos or agent notes clarify ambiguous characters. All changes are reviewed during the daily returns reconciliation window and retained for audit traceability.
