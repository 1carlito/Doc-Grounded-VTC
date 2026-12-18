# MarketLane Returns Desk Reference

Static reference for the retail logistics order workspace used by the Returns Desk, carrier coordination queue, and customer care tooling. This document records sample contact records, return pickup addresses, and validation fixtures used by the return authorization workflow. Entries are maintained as non-production examples for QA, training, and integration tests.

## Return Authorization Fixture Set

The return authorization flow stores customer contact details separately from shipment routing details. The following fixture rows are used by the order service, warehouse portal, and notification renderer when validating return labels, pickup windows, and refund status messages.

### Customer Email Fixtures

All addresses in this table use the reserved `example.org` domain and are safe for non-production mail rendering tests. The `fixture_key` values map to seeded return authorization records in the staging database.

| fixture_key | customer_email | preferred_channel | notes |
|---|---|---|---|
| RA-EMAIL-101 | nora-vale@marketlane.example.org | email | apparel return confirmation |
| RA-EMAIL-102 | miles-kerr@marketlane.example.org | email | delayed carrier scan notice |
| RA-EMAIL-103 | lena-pratt@marketlane.example.org | email | refund pending template |
| RA-EMAIL-104 | faye-holt@marketlane.example.org | email | return authorization receipt |
| RA-EMAIL-105 | owen-baird@marketlane.example.org | email | exchange unavailable notice |
| RA-EMAIL-106 | iris-madden@marketlane.example.org | email | label reissue template |
| RA-EMAIL-107 | theo-larkin@marketlane.example.org | email | warehouse exception notice |
| RA-EMAIL-108 | june-callow@marketlane.example.org | email | partial refund template |
| RA-EMAIL-109 | caleb-ross@marketlane.example.org | email | pickup reschedule notice |
| RA-EMAIL-110 | maya-frost@marketlane.example.org | email | return window reminder |
| RA-EMAIL-111 | ellis-wren@marketlane.example.org | email | damaged item intake |
| RA-EMAIL-112 | rina-sloane@marketlane.example.org | email | gift return workflow |
| RA-EMAIL-113 | grant-pike@marketlane.example.org | email | carrier handoff notice |
| RA-EMAIL-114 | tessa-lynch@marketlane.example.org | email | refund issued template |
| RA-EMAIL-115 | devon-reed@marketlane.example.org | email | manual review notice |
| RA-EMAIL-116 | clara-voss@marketlane.example.org | email | return closed template |

### Customer Phone Fixtures

Phone numbers are reserved test values used by SMS preview, IVR callback simulation, and customer profile matching. Formatting is normalized to `NNN-555-NNNN` before storage in the returns service.

| fixture_key | customer_phone | sms_enabled | usage |
|---|---|---:|---|
| RA-PHONE-201 | 872-555-0102 | true | label delivery SMS |
| RA-PHONE-202 | 872-555-0118 | true | pickup reminder SMS |
| RA-PHONE-203 | 872-555-0136 | false | voice callback only |
| RA-PHONE-204 | 872-555-0145 | true | return authorization contact |
| RA-PHONE-205 | 872-555-0164 | true | refund status SMS |
| RA-PHONE-206 | 872-555-0179 | false | manual review callback |
| RA-PHONE-207 | 872-555-0183 | true | carrier exception SMS |
| RA-PHONE-208 | 872-555-0197 | true | exchange status SMS |
| RA-PHONE-209 | 872-555-0206 | false | warehouse intake callback |
| RA-PHONE-210 | 872-555-0214 | true | return window reminder |
| RA-PHONE-211 | 872-555-0228 | true | label reissue SMS |
| RA-PHONE-212 | 872-555-0235 | false | fraud review callback |
| RA-PHONE-213 | 872-555-0249 | true | pickup reschedule SMS |
| RA-PHONE-214 | 872-555-0257 | true | refund issued SMS |
| RA-PHONE-215 | 872-555-0261 | false | gift return callback |
| RA-PHONE-216 | 872-555-0276 | true | return closed SMS |

### Return Address Fixtures

Return addresses represent customer-origin pickup or drop-off locations used by label generation tests. They are not warehouse destinations. Address strings are stored as single-line canonical values for matching against carrier APIs.

| fixture_key | return_address | carrier_zone | validation_status |
|---|---|---|---|
| RA-ADDR-301 | 1182 Harbor Finch Road, Apt 2B, Tacoma, WA 98402 | WA-NW | valid |
| RA-ADDR-302 | 4309 Cedar Vale Court, Suite 12, Boise, ID 83702 | ID-SW | valid |
| RA-ADDR-303 | 6044 Elmwick Plaza, Unit 4C, Spokane, WA 99201 | WA-EAST | valid |
| RA-ADDR-304 | 2751 North Alder Loop, Unit 8A, Portland, OR 97209 | OR-NW | valid |
| RA-ADDR-305 | 8890 Willow Crest Lane, Apt 5D, Salem, OR 97301 | OR-WV | valid |
| RA-ADDR-306 | 5126 Maple Quay Drive, Suite 3, Vancouver, WA 98660 | WA-SW | valid |
| RA-ADDR-307 | 7413 Pine Hollow Street, Unit 9F, Missoula, MT 59802 | MT-WEST | valid |
| RA-ADDR-308 | 3668 Birch Meadow Avenue, Apt 1C, Eugene, OR 97401 | OR-SOUTH | valid |
| RA-ADDR-309 | 9274 Aspen Ridge Terrace, Suite 6, Coeur d'Alene, ID 83814 | ID-NORTH | valid |
| RA-ADDR-310 | 1540 Juniper Falls Way, Unit 7B, Olympia, WA 98501 | WA-SOUND | valid |
| RA-ADDR-311 | 6835 Laurel Stone Boulevard, Apt 10E, Bend, OR 97701 | OR-CENTRAL | valid |
| RA-ADDR-312 | 2407 Spruce Lantern Place, Suite 4, Yakima, WA 98901 | WA-CENTRAL | valid |
| RA-ADDR-313 | 7952 Cottonwood Mill Road, Unit 11A, Meridian, ID 83642 | ID-TREASURE | valid |
| RA-ADDR-314 | 3218 Hawthorn Grove Circle, Apt 6C, Bellingham, WA 98225 | WA-NORTH | valid |
| RA-ADDR-315 | 5681 Alderbrook Passage, Suite 2, Medford, OR 97501 | OR-ROGUE | valid |
| RA-ADDR-316 | 9063 Fir Valley Parkway, Unit 3D, Kennewick, WA 99336 | WA-TRI | valid |

## Workflow Notes

Return authorization records are created after the order service confirms that the item is eligible for return. The customer contact fixture is linked to the return address fixture through the seeded authorization identifier. Notification previews use the email and phone tables independently so that channel-specific failures can be reproduced without changing address validation data.

Carrier label generation accepts only validated single-line addresses. Apartment, suite, and unit designators remain embedded in the canonical address string because downstream carrier APIs compare the full line during pickup scheduling. The returns service stores the original customer-provided address and the normalized carrier address, but this reference lists only the normalized fixture value.

## Data Handling

These records are synthetic and must remain outside production customer exports. They may appear in staging logs, QA screenshots, automated test snapshots, and local developer databases. Any new fixture added to this document should follow the same structural style as the existing rows: reserved email domain, reserved phone exchange, and realistic Pacific Northwest address formatting.
