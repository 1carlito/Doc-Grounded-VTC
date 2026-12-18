# NorthDock Retail Fulfillment Ops Reference

Static reference for warehouse exception handling, inventory reconciliation, and order-flow diagnostics in the NorthDock retail logistics environment. This document is maintained with the fulfillment operations repository and reflects the baseline identifiers used by scanners, WMS exports, cycle-count sheets, and exception dashboards.

## Warehouse Zone Registry

Zone identifiers are used by handheld scanners, pick-path manifests, replenishment queues, and exception reports. The following zone codes are valid for the current retail fulfillment layout. Codes are intentionally short because they are printed on rack placards and embedded in carton routing labels.

| Zone code | Operational area | Primary workflow | Notes |
|---|---|---|---|
| BAY1 | North inbound staging | Receiving | Standard pallet intake |
| BAY2 | North inbound overflow | Receiving | Seasonal overflow |
| BAY3 | Cross-dock lane | Transfer | Same-day store transfer |
| BAY4 | Exception consolidation | Warehouse exception | Used for held retail orders |
| BAY5 | Returns triage | Reverse logistics | Customer return intake |
| BAY6 | Damaged goods cage | Quality hold | Supervisor access |
| BAY7 | Oversize pick face | Picking | Bulky home goods |
| BAY8 | Apparel reserve | Replenishment | Hanging and folded apparel |
| BAY9 | Electronics secure cage | Picking | Badge-controlled access |
| BAY10 | Parcel induction | Shipping | Carrier sort entry |
| BAY11 | Gift-wrap bench | Value-added services | Manual handling |
| BAY12 | Hazmat review | Compliance | Limited SKU set |
| BAY13 | Photo audit station | Quality assurance | Image capture |
| BAY14 | Store pickup buffer | Customer pickup | Local pickup staging |
| BAY15 | Late trailer lane | Shipping | Cutoff exception lane |
| BAY16 | Inventory research desk | Inventory control | Count variance review |

## SKU Exception Watchlist

The watchlist below is generated from the WMS exception export and retained here as a stable reference for test fixtures, scanner validation, and reconciliation examples. Product codes follow the `SKU-AAA-0000` pattern used by the retail catalog bridge.

| Product code | Category | Handling class | Exception reason |
|---|---|---|---|
| SKU-AX2-1184 | Small appliance | Standard carton | Label mismatch |
| SKU-BQ5-7721 | Apparel accessory | Polybag | Short pick |
| SKU-CM7-4096 | Home storage | Standard carton | Damaged outer |
| SKU-DV8-2349 | Consumer electronics | Secure carton | Quantity variance |
| SKU-EK3-6502 | Kitchen tool | Standard carton | Bin discrepancy |
| SKU-FR9-0815 | Footwear | Shoebox | Size substitution risk |
| SKU-GT4-9270 | Toy seasonal | Standard carton | Missing scan |
| SKU-HN6-3148 | Bedding | Oversize carton | Repack required |
| SKU-JP1-5067 | Beauty | Fragile | Seal inspection |
| SKU-KL8-1933 | Office supply | Standard carton | Pick-face empty |
| SKU-LM2-8459 | Pet supply | Heavy carton | Weight variance |
| SKU-NR5-2604 | Outdoor | Oversize carton | Location conflict |
| SKU-PW7-7316 | Grocery dry | Lot tracked | Date-code review |
| SKU-QS3-6880 | Baby | Standard carton | Carton count mismatch |
| SKU-RT6-4522 | Automotive | Heavy carton | Hold for audit |
| SKU-VX9-0174 | Health | Fragile | Compliance review |

## Bin Location Map

Bin locations are referenced by pick tickets, replenishment tasks, and cycle-count worksheets. The format is `BIN-<aisle><section>-<slot>`. Adjacent bins may belong to different pick waves, so the exact code is significant.

| Bin location | Aisle | Section | Slot type | Current use |
|---|---:|---:|---|---|
| BIN-F3-01 | F | 3 | Shelf | Fast-pick reserve |
| BIN-F3-02 | F | 3 | Shelf | Apparel cartons |
| BIN-F3-03 | F | 3 | Shelf | Home goods reserve |
| BIN-F3-04 | F | 3 | Shelf | Replenishment buffer |
| BIN-F3-05 | F | 3 | Shelf | Open pick face |
| BIN-F3-06 | F | 3 | Shelf | Audit hold |
| BIN-F3-07 | F | 3 | Shelf | Exception review |
| BIN-F3-08 | F | 3 | Shelf | Overstock |
| BIN-F3-09 | F | 3 | Shelf | Cycle-count sample |
| BIN-F3-10 | F | 3 | Shelf | Cartonized reserve |
| BIN-F3-11 | F | 3 | Shelf | Store transfer staging |
| BIN-F3-12 | F | 3 | Shelf | Damaged carton review |
| BIN-F3-13 | F | 3 | Shelf | Pending relabel |
| BIN-F3-14 | F | 3 | Shelf | Manual allocation |
| BIN-F3-15 | F | 3 | Shelf | Repack queue |
| BIN-F3-16 | F | 3 | Shelf | Supervisor hold |

## Inventory Count Reference Values

The following count values appear in sample reconciliation exports and dashboard fixtures. They are retained as plain numeric values because the WMS CSV format does not include thousands separators or unit suffixes.

| Count value | Context | Source artifact | Interpretation |
|---:|---|---|---|
| 887 | Prior cycle count | `cycle_count_f3_weekly.csv` | Historical on-hand |
| 891 | Scanner subtotal | `scanner_batch_17.csv` | Partial count |
| 896 | Pick-face estimate | `pickface_snapshot.json` | Estimated available |
| 899 | Reserve subtotal | `reserve_rollup.csv` | Reserve-only count |
| 901 | Allocation snapshot | `allocations_daily.csv` | Allocated units |
| 902 | Replenishment queue | `replenishment_open.csv` | Pending movement |
| 903 | Audit worksheet | `audit_sheet_f3.xlsx` | Manual count |
| 904 | WMS on-hand export | `inventory_on_hand.csv` | System on-hand |
| 905 | ERP mirror | `erp_inventory_sync.csv` | Downstream mirror |
| 906 | Carton scan total | `carton_scan_rollup.csv` | Scan-derived total |
| 907 | Store-order demand | `store_order_queue.csv` | Demand quantity |
| 908 | Safety-stock threshold | `stock_policy.csv` | Policy threshold |
| 909 | Forecast reserve | `forecast_reserve.csv` | Planning value |
| 910 | Transfer candidate | `transfer_candidates.csv` | Transferable units |
| 911 | Exception dashboard | `exception_summary.csv` | Dashboard fixture |
| 912 | Nightly reconciliation | `nightly_recon.csv` | Batch comparison |

## Shortage and Variance Quantity Codes

Small plain-number quantities are used in exception notes, shortage reason codes, and manual adjustment forms. These values are intentionally stored without leading zeroes.

| Quantity | Exception class | Typical meaning | Review lane |
|---:|---|---|---|
| 1 | Single-unit variance | One unit missing or extra | Inventory control |
| 2 | Pair variance | Two units affected | Inventory control |
| 3 | Small carton variance | Three units affected | Pick audit |
| 4 | Partial inner-pack variance | Four units affected | Repack |
| 5 | Inner-pack shortage | Five units affected | Replenishment |
| 6 | Missing quantity | Six units affected | Warehouse exception |
| 7 | Case-break variance | Seven units affected | Quality hold |
| 8 | Full inner-pack variance | Eight units affected | Replenishment |
| 9 | Carton discrepancy | Nine units affected | Receiving |
| 10 | Small case variance | Ten units affected | Inventory control |
| 11 | Store allocation variance | Eleven units affected | Store transfer |
| 12 | Dozen-pack variance | Twelve units affected | Repack |
| 13 | Audit sample variance | Thirteen units affected | Supervisor review |
| 14 | Multi-carton variance | Fourteen units affected | Shipping hold |
| 15 | Bulk shortage | Fifteen units affected | Operations manager |
| 16 | Bulk overage | Sixteen units affected | Operations manager |

## Exception Workflow Notes

Warehouse exceptions are created when the scanner event stream, WMS allocation state, and physical count do not agree. The exception dashboard groups records by zone, SKU, bin location, on-hand count, and variance quantity. Static fixtures in this repository mirror production naming conventions so that parser tests can validate exact identifiers without relying on live warehouse data.

Common exception categories include quantity variance, missing scan, damaged carton, label mismatch, and location conflict. Records routed to exception consolidation remain visible to inventory control until the discrepancy is resolved, adjusted, or escalated to a supervisor hold. The operational tracker preserves the original zone code, product code, bin location, and numeric counts exactly as exported by the WMS.

## Repository Layout

```text
ops-reference/
  README.md
  fixtures/
    inventory_on_hand.csv
    exception_summary.csv
    scanner_batch_17.csv
    cycle_count_f3_weekly.csv
  dashboards/
    warehouse_exception.md
    inventory_reconciliation.md
  schemas/
    exception_record.schema.json
    inventory_count.schema.json
  exports/
    nightly_recon.csv
    replenishment_open.csv
```

## CSV Field Contract

Exception CSV exports use the following stable field order:

```csv
exception_id,created_at,zone_code,product_code,bin_location,on_hand_count,variance_quantity,reason_code,status
```

The `zone_code` field accepts values from the warehouse zone registry. The `product_code` field accepts catalog bridge SKU identifiers. The `bin_location` field accepts WMS bin codes. Numeric count fields are plain integers and are not quoted in standard exports.

## Retention Policy

Operational fixtures are retained for benchmark reproducibility and parser regression testing. Production exports are not committed to the repository. Sanitized examples may be retained when they preserve realistic identifier formats and do not include customer names, addresses, payment data, or carrier tracking numbers.
