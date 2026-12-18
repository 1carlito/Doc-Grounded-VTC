# PackRiver Returns Operations Reference

Static reference for the retail logistics return authorization workspace. This document is maintained with the returns service repository and mirrors the values used by support tooling, warehouse intake, and carrier exception handling. It is not a customer-facing policy document.

## Return Authorization Portal Links

The return portal creates one immutable authorization page per RMA. Support notes, label status, inspection disposition, and refund routing are linked from the same host. The following sample RMA portal URLs are used in staging fixtures, QA screenshots, and warehouse training records.

| RMA | Portal URL | Fixture use |
|---|---|---|
| RMA-1486 | https://return.packriver.example.org/portal/RMA-1486 | label regeneration |
| RMA-1487 | https://return.packriver.example.org/portal/RMA-1487 | carrier scan delay |
| RMA-1488 | https://return.packriver.example.org/portal/RMA-1488 | refund hold |
| RMA-1489 | https://return.packriver.example.org/portal/RMA-1489 | missing accessory |
| RMA-1490 | https://return.packriver.example.org/portal/RMA-1490 | unopened return |
| RMA-1491 | https://return.packriver.example.org/portal/RMA-1491 | exchange routing |
| RMA-1492 | https://return.packriver.example.org/portal/RMA-1492 | damaged carton |
| RMA-1493 | https://return.packriver.example.org/portal/RMA-1493 | authorization detail |
| RMA-1494 | https://return.packriver.example.org/portal/RMA-1494 | duplicate request |
| RMA-1495 | https://return.packriver.example.org/portal/RMA-1495 | late arrival |
| RMA-1496 | https://return.packriver.example.org/portal/RMA-1496 | manual approval |
| RMA-1497 | https://return.packriver.example.org/portal/RMA-1497 | prepaid label |
| RMA-1498 | https://return.packriver.example.org/portal/RMA-1498 | hazmat review |
| RMA-1499 | https://return.packriver.example.org/portal/RMA-1499 | partial refund |
| RMA-1500 | https://return.packriver.example.org/portal/RMA-1500 | warehouse intake |
| RMA-1501 | https://return.packriver.example.org/portal/RMA-1501 | replacement order |

## Return Reason Code Registry

Reason codes are stored as short uppercase tokens in the return authorization record. They are intentionally compact because the same values are printed on warehouse intake sheets and embedded in carrier metadata. The code registry below is shared by the support console, the return portal, and the inspection queue.

| Code | Meaning | Default disposition |
|---|---|---|
| WIS | wrong item shipped | inspect and restock if sealed |
| DIB | damaged in box | inspect packaging and item |
| NAR | no longer required | restock if unopened |
| DOA | dead on arrival | route to technical inspection |
| MPA | missing parts or accessories | hold for accessory audit |
| SIZ | size mismatch | restock after condition check |
| CLR | color mismatch | restock after SKU verification |
| DUP | duplicate order | refund after receipt |
| LTR | late transit receipt | refund eligibility review |
| DEF | functional defect | route to repair bench |
| OPN | opened but unused | grade as open-box |
| WTY | warranty claim | warranty desk review |
| FRD | fraud review | compliance hold |
| HAZ | hazmat exception | safety review |
| CAN | cancellation after ship | refund after carrier return |
| EXC | exchange requested | create replacement workflow |

## Serial Number Intake Samples

Serial numbers are captured from the product label, the customer upload, or the warehouse scan. The format used by this product family is `SN-` followed by a three-character batch segment and a four-digit unit segment. The examples below are retained in test data for return authorization validation and duplicate detection.

| Product family | Serial number | Intake note |
|---|---|---|
| RiverDock Mini | SN-7KX-9035 | carton photo fixture |
| RiverDock Mini | SN-7KX-9036 | barcode scan fixture |
| RiverDock Mini | SN-7KX-9037 | customer upload fixture |
| RiverDock Mini | SN-7KX-9038 | duplicate check fixture |
| RiverDock Mini | SN-7KX-9039 | warranty lookup fixture |
| RiverDock Mini | SN-7KX-9040 | exchange eligibility fixture |
| RiverDock Mini | SN-7KX-9041 | inspection queue fixture |
| RiverDock Mini | SN-7KX-9042 | return authorization fixture |
| RiverDock Mini | SN-7KX-9043 | refund hold fixture |
| RiverDock Mini | SN-7KX-9044 | carrier claim fixture |
| RiverDock Mini | SN-7KX-9045 | accessory audit fixture |
| RiverDock Mini | SN-7KX-9046 | repair bench fixture |
| RiverDock Mini | SN-7KX-9047 | restock grading fixture |
| RiverDock Mini | SN-7KX-9048 | replacement order fixture |
| RiverDock Mini | SN-7KX-9049 | exception review fixture |
| RiverDock Mini | SN-7KX-9050 | archive fixture |

## Serial Suffix Spelling Reference

Some carrier and warehouse systems store a spoken or manually transcribed suffix separately from the machine-readable serial number. The suffix field is normalized as uppercase letters and digits separated by single spaces. These examples are used by the transcription reconciliation tests for return authorization records.

| Suffix value | Associated validation case |
|---|---|
| L D V 1 0 4 | adjacent suffix sample |
| L D V 1 0 5 | adjacent suffix sample |
| L D V 1 0 6 | adjacent suffix sample |
| L D V 1 0 7 | adjacent suffix sample |
| L D V 1 0 8 | adjacent suffix sample |
| L D V 1 0 9 | adjacent suffix sample |
| L D V 1 1 0 | adjacent suffix sample |
| L D V 1 1 1 | return authorization suffix sample |
| L D V 1 1 2 | adjacent suffix sample |
| L D V 1 1 3 | adjacent suffix sample |
| L D V 1 1 4 | adjacent suffix sample |
| L D V 1 1 5 | adjacent suffix sample |
| L D V 1 1 6 | adjacent suffix sample |
| L D V 1 1 7 | adjacent suffix sample |
| L D V 1 1 8 | adjacent suffix sample |
| L D V 1 1 9 | adjacent suffix sample |

## Return Authorization Data Flow

1. The support console creates an RMA record with customer order ID, SKU, serial number, reason code, and requested resolution.
2. The return portal renders the authorization page and label status from the RMA record.
3. The carrier label service writes tracking metadata back to the RMA record after label creation.
4. Warehouse intake scans the carton and serial label, then attaches condition photos.
5. Inspection assigns a disposition such as restock, repair, exchange, refund hold, or compliance hold.
6. Finance receives the final disposition and posts the refund or replacement order event.

## Repository Layout

```text
returns-workspace/
  apps/
    support-console/
    return-portal/
    warehouse-intake/
  packages/
    rma-schema/
    reason-code-registry/
    serial-normalizer/
    carrier-labels/
  fixtures/
    rma-portals.csv
    reason-codes.csv
    serial-intake.csv
    suffix-spellings.csv
  docs/
    return-authorization.md
    inspection-dispositions.md
    refund-routing.md
```

## Operational Notes

- RMA portal URLs are treated as internal operational links and are not indexed.
- Reason codes are immutable once the warehouse intake event has been recorded.
- Serial number corrections require an audit entry when the original value came from a barcode scan.
- Suffix spelling values are retained only for reconciliation and are not used as primary identifiers.
- Refund routing depends on inspection disposition, payment method, and fraud review status.
- Exchange workflows create a replacement order only after the returned item receives an accepted disposition.

## CSV Fixture Shape

```csv
rma_id,portal_url,reason_code,serial_number,serial_suffix,resolution
RMA-1493,https://return.packriver.example.org/portal/RMA-1493,DOA,SN-7KX-9042,L D V 1 1 1,technical_inspection
```

The fixture shape is intentionally narrow so that support-console tests, portal rendering tests, and warehouse intake tests can share the same baseline records without importing customer payment data or personally identifiable information.
