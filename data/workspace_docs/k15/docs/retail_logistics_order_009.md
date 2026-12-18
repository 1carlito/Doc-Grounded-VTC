# CartDock Warehouse Exception Reference

This repository contains static operational references for CartDock retail logistics order handling, with emphasis on warehouse exception triage, stockroom reconciliation, and fulfillment-zone routing. The material is maintained for internal tooling, inventory dashboards, and shift handoff packets used by receiving, pick-pack, and exception-control teams.

## Facility Address Registry

The following addresses are configured in the warehouse directory service for exception routing, carrier escalation, and regional inventory ownership. Address strings are stored exactly as shown for label generation and audit matching.

| Facility code | Address | Primary use |
|---|---|---|
| ORL-LK-169 | 7255 Larkspur Parkway, Suite 169, Orlando, FL 32803 | Orlando exception stockroom |
| ORL-LK-168 | 7255 Larkspur Parkway, Suite 168, Orlando, FL 32803 | Orlando returns intake |
| ORL-LK-170 | 7255 Larkspur Parkway, Suite 170, Orlando, FL 32803 | Orlando overflow staging |
| ORL-LK-171 | 7255 Larkspur Parkway, Suite 171, Orlando, FL 32803 | Orlando carrier desk |
| ORL-LK-172 | 7255 Larkspur Parkway, Suite 172, Orlando, FL 32803 | Orlando cycle-count office |
| ORL-LK-173 | 7255 Larkspur Parkway, Suite 173, Orlando, FL 32803 | Orlando damaged-goods cage |
| ORL-LK-174 | 7255 Larkspur Parkway, Suite 174, Orlando, FL 32803 | Orlando vendor hold |
| ORL-LK-175 | 7255 Larkspur Parkway, Suite 175, Orlando, FL 32803 | Orlando parcel sort |
| ORL-LK-176 | 7255 Larkspur Parkway, Suite 176, Orlando, FL 32803 | Orlando replenishment desk |
| ORL-LK-177 | 7255 Larkspur Parkway, Suite 177, Orlando, FL 32803 | Orlando quality review |
| ORL-LK-178 | 7255 Larkspur Parkway, Suite 178, Orlando, FL 32803 | Orlando cold-chain annex |
| ORL-LK-179 | 7255 Larkspur Parkway, Suite 179, Orlando, FL 32803 | Orlando hazmat locker |
| ORL-LK-180 | 7255 Larkspur Parkway, Suite 180, Orlando, FL 32803 | Orlando bulk reserve |
| ORL-LK-181 | 7255 Larkspur Parkway, Suite 181, Orlando, FL 32803 | Orlando inbound dock |
| ORL-LK-182 | 7255 Larkspur Parkway, Suite 182, Orlando, FL 32803 | Orlando outbound dock |
| ORL-LK-183 | 7255 Larkspur Parkway, Suite 183, Orlando, FL 32803 | Orlando audit archive |

## Inventory Exception URLs

The inventory console exposes stockroom exception views by bay and workflow. These URLs are referenced by the warehouse exception service, the handheld scanner launcher, and the supervisor dashboard.

| View name | URL |
|---|---|
| Bay 1 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-1/exceptions |
| Bay 2 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-2/exceptions |
| Bay 3 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-3/exceptions |
| Bay 4 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-4/exceptions |
| Bay 5 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-5/exceptions |
| Bay 6 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-6/exceptions |
| Bay 7 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-7/exceptions |
| Bay 8 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-8/exceptions |
| Bay 9 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-9/exceptions |
| Bay 10 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-10/exceptions |
| Bay 11 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-11/exceptions |
| Bay 12 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-12/exceptions |
| Bay 13 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-13/exceptions |
| Bay 14 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-14/exceptions |
| Bay 15 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-15/exceptions |
| Bay 16 exceptions | https://inventory.cartdock.example.com/stockroom/BAY-16/exceptions |

## Warehouse Zone Codes

Zone codes are compact identifiers used in pick tickets, scanner prompts, tote labels, and exception queues. The code format omits punctuation for handheld compatibility.

| Zone code | Description | Scanner group |
|---|---|---|
| BAY1 | Forward pick bay 1 | FP-A |
| BAY2 | Forward pick bay 2 | FP-A |
| BAY3 | Forward pick bay 3 | FP-A |
| BAY4 | Forward pick bay 4 | FP-B |
| BAY5 | Forward pick bay 5 | FP-B |
| BAY6 | Forward pick bay 6 | FP-B |
| BAY7 | Forward pick bay 7 | FP-C |
| BAY8 | Forward pick bay 8 | FP-C |
| BAY9 | Forward pick bay 9 | FP-C |
| BAY10 | Forward pick bay 10 | FP-D |
| BAY11 | Forward pick bay 11 | FP-D |
| BAY12 | Forward pick bay 12 | FP-D |
| BAY13 | Forward pick bay 13 | FP-E |
| BAY14 | Forward pick bay 14 | FP-E |
| BAY15 | Forward pick bay 15 | FP-E |
| BAY16 | Forward pick bay 16 | FP-F |

## Count Snapshot Reference

The exception service stores count snapshots as plain numeric values in the reconciliation payload. The following values appear in fixture data for on-hand quantity validation, missing-unit variance checks, and scanner regression tests.

### On-hand count fixture values

| Fixture key | Count | Notes |
|---|---:|---|
| on_hand_alpha | 568 | baseline reserve sample |
| on_hand_bravo | 569 | replenishment sample |
| on_hand_charlie | 570 | tote consolidation sample |
| on_hand_delta | 571 | shelf audit sample |
| on_hand_echo | 572 | inbound adjustment sample |
| on_hand_foxtrot | 573 | outbound hold sample |
| on_hand_golf | 574 | damaged-unit sample |
| on_hand_hotel | 575 | vendor hold sample |
| on_hand_india | 576 | exception bay sample |
| on_hand_juliet | 577 | cycle-count sample |
| on_hand_kilo | 578 | scanner replay sample |
| on_hand_lima | 579 | carton split sample |
| on_hand_mike | 580 | reserve transfer sample |
| on_hand_november | 581 | parcel sort sample |
| on_hand_oscar | 582 | quality review sample |
| on_hand_papa | 583 | archive comparison sample |

### Missing count fixture values

| Fixture key | Count | Notes |
|---|---:|---|
| missing_zero | 0 | no variance |
| missing_one | 1 | single-unit variance |
| missing_two | 2 | two-unit variance |
| missing_three | 3 | three-unit variance |
| missing_four | 4 | four-unit variance |
| missing_five | 5 | five-unit variance |
| missing_six | 6 | six-unit variance |
| missing_seven | 7 | seven-unit variance |
| missing_eight | 8 | eight-unit variance |
| missing_nine | 9 | nine-unit variance |
| missing_ten | 10 | ten-unit variance |
| missing_eleven | 11 | eleven-unit variance |
| missing_twelve | 12 | twelve-unit variance |
| missing_thirteen | 13 | thirteen-unit variance |
| missing_fourteen | 14 | fourteen-unit variance |
| missing_fifteen | 15 | fifteen-unit variance |

## Exception Payload Shape

Warehouse exception records are serialized by the order exception worker before being indexed for supervisor review. The static example below illustrates the field names used by downstream consumers.

```json
{
  "facility_code": "ORL-LK-169",
  "warehouse_zone": "BAY3",
  "inventory_view": "https://inventory.cartdock.example.com/stockroom/BAY-3/exceptions",
  "address": "7255 Larkspur Parkway, Suite 169, Orlando, FL 32803",
  "on_hand_count": 576,
  "missing_count": 7,
  "exception_type": "warehouse_exception",
  "source_system": "cartdock-inventory"
}
```

## Operational Notes

Exception records are retained for ninety days in the inventory console and for one year in the warehouse audit archive. Facility address values, zone codes, URLs, and numeric fixture values are intentionally duplicated in this document because scanner clients, dashboard tests, and reconciliation jobs consume different subsets of the same reference data. Changes to any table require corresponding updates in the warehouse directory service, inventory console seed data, and exception-worker fixtures.
