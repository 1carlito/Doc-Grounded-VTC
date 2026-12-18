# Contact Routing Escalation Directory

Static reference for the support escalation workspace used by the contact-routing operations team. This document is maintained as a local repository artifact for routing analysts, queue supervisors, and escalation coordinators. It contains sample customer identity records, service-location normalization examples, notification-address fixtures, and callback-number test data used by the escalation simulator and CRM connector tests.

The entries below are non-production fixtures unless explicitly imported into a staging tenant. They are formatted to match the fields expected by the escalation intake form, the routing rules engine, and the outbound callback scheduler.

## Repository Layout

```text
contact-routing-escalation/
├── README.md
├── fixtures/
│   ├── escalation_customers.md
│   ├── service_addresses.csv
│   ├── notification_contacts.csv
│   └── callback_numbers.csv
├── routing/
│   ├── escalation_rules.yaml
│   ├── queue_overrides.yaml
│   └── supervisor_matrix.yaml
└── scripts/
    ├── validate-fixtures.sh
    ├── seed-staging.sh
    └── export-routing-report.sh
```

## Escalation Identity Spelling Fixtures

The escalation intake UI stores a phonetic spelling field as a space-separated sequence of capital letters. These fixtures are used to verify that the speech capture layer, CRM search adapter, and manual review screen preserve spacing and letter order.

| Fixture ID | Customer display name | Spelling sequence | Escalation tier |
|---|---|---|---|
| CUST-SPELL-041 | Mara Vellin | M A R A V E L L I N | Tier 2 |
| CUST-SPELL-042 | Theo Brant | T H E O B R A N T | Tier 1 |
| CUST-SPELL-043 | Lina Corbett | L I N A C O R B E T T | Tier 2 |
| CUST-SPELL-044 | Reva Holt | R E V A H O L T | Tier 3 |
| CUST-SPELL-045 | Omar Kline | O M A R K L I N E | Tier 1 |
| CUST-SPELL-046 | Nia Sutter | N I A S U T T E R | Tier 2 |
| CUST-SPELL-047 | Caleb Rusk | C A L E B R U S K | Tier 1 |
| CUST-SPELL-048 | Priya Dalen | P R I Y A D A L E N | Tier 3 |
| CUST-SPELL-049 | Jonas Vale | J O N A S V A L E | Tier 2 |
| CUST-SPELL-050 | Elise Morin | E L I S E M O R I N | Tier 1 |
| CUST-SPELL-051 | Victor Hale | V I C T O R H A L E | Tier 2 |
| CUST-SPELL-052 | Soren Pike | S O R E N P I K E | Tier 1 |
| CUST-SPELL-053 | Amira Knox | A M I R A K N O X | Tier 3 |
| CUST-SPELL-054 | Nolan Greer | N O L A N G R E E R | Tier 2 |
| CUST-SPELL-055 | Tessa Rowan | T E S S A R O W A N | Tier 1 |
| CUST-SPELL-056 | Imani Frost | I M A N I F R O S T | Tier 2 |

## Service Address Normalization Fixtures

The address parser accepts a single-line service address and emits normalized street, unit, city, state, and postal-code fields. The following records are used by the support escalation scenario to test routing by region, technician availability, and service-zone ownership.

| Address Key | Service address | Region queue | Zone |
|---|---|---|---|
| ADDR-GA-210 | 1842 Willow Bend Road, Suite 204, Savannah, GA 31406 | southeast-support | SAV-S2 |
| ADDR-GA-211 | 2930 Kestrel Avenue, Suite 118, Savannah, GA 31405 | southeast-support | SAV-W1 |
| ADDR-GA-212 | 417 Harbor Point Drive, Unit 12, Savannah, GA 31401 | southeast-support | SAV-D1 |
| ADDR-GA-213 | 905 Magnolia Trace, Suite 300, Savannah, GA 31419 | southeast-support | SAV-S4 |
| ADDR-GA-214 | 1267 Osprey Lane, Building B, Savannah, GA 31410 | southeast-support | SAV-I2 |
| ADDR-GA-215 | 3388 Marsh View Court, Suite 22, Savannah, GA 31404 | southeast-support | SAV-E3 |
| ADDR-GA-216 | 7420 Rivergate Parkway, Suite 410, Savannah, GA 31408 | southeast-support | SAV-N1 |
| ADDR-GA-217 | 519 East Bay Street, Floor 2, Savannah, GA 31401 | southeast-support | SAV-D2 |
| ADDR-GA-218 | 2601 Cypress Hollow Road, Suite 105, Savannah, GA 31407 | southeast-support | SAV-N3 |
| ADDR-GA-219 | 6110 White Bluff Road, Suite 9, Savannah, GA 31405 | southeast-support | SAV-W2 |
| ADDR-GA-220 | 1489 Pelican Crossing, Unit 6, Savannah, GA 31411 | southeast-support | SAV-I4 |
| ADDR-GA-221 | 3722 Cottonwood Avenue, Suite 118, Savannah, GA 31405 | southeast-support | SAV-W1 |
| ADDR-GA-222 | 8300 Abercorn Street, Suite 515, Savannah, GA 31406 | southeast-support | SAV-S1 |
| ADDR-GA-223 | 2140 Skidaway Road, Suite 7, Savannah, GA 31404 | southeast-support | SAV-E2 |
| ADDR-GA-224 | 9901 Largo Drive, Building C, Savannah, GA 31419 | southeast-support | SAV-S5 |
| ADDR-GA-225 | 4550 Waters Avenue, Suite 230, Savannah, GA 31404 | southeast-support | SAV-E1 |

## Primary Email Fixtures

Notification routing uses the primary email field for escalation acknowledgments, transcript delivery, and supervisor follow-up. These addresses are reserved for staging and documentation examples under the contact-routing example domain.

| Contact Key | Primary email | Notification profile | Bounce policy |
|---|---|---|---|
| EMAIL-301 | maya.chen@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-302 | devon.price@contact-routing.example.org | supervisor-copy | soft-fail |
| EMAIL-303 | rafiq.nair@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-304 | lena.ortiz@contact-routing.example.org | after-hours | hold |
| EMAIL-305 | simon.keller@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-306 | priya.malik@contact-routing.example.org | supervisor-copy | hard-fail |
| EMAIL-307 | noah.bennett@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-308 | elise.morgan@contact-routing.example.org | after-hours | hold |
| EMAIL-309 | carla.reyes@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-310 | omar.haddad@contact-routing.example.org | supervisor-copy | soft-fail |
| EMAIL-311 | nina.patel@contact-routing.example.org | standard-escalation | hard-fail |
| EMAIL-312 | victor.shaw@contact-routing.example.org | after-hours | hold |
| EMAIL-313 | amira.frost@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-314 | jonas.lee@contact-routing.example.org | supervisor-copy | soft-fail |
| EMAIL-315 | tessa.rowan@contact-routing.example.org | standard-escalation | soft-fail |
| EMAIL-316 | caleb.rusk@contact-routing.example.org | after-hours | hold |

## Callback Number Fixtures

The callback scheduler stores North American numbers in hyphenated ten-digit format. These fixtures exercise duplicate detection, queue assignment, and outbound retry throttling for support escalation cases.

| Callback Key | Callback number | Queue | Retry window |
|---|---|---|---|
| CALL-501 | 337-555-0102 | escalation-east | 15m |
| CALL-502 | 337-555-0107 | escalation-east | 15m |
| CALL-503 | 337-555-0111 | escalation-east | 30m |
| CALL-504 | 337-555-0118 | escalation-east | 30m |
| CALL-505 | 337-555-0124 | escalation-east | 15m |
| CALL-506 | 337-555-0130 | escalation-east | 45m |
| CALL-507 | 337-555-0136 | escalation-east | 30m |
| CALL-508 | 337-555-0142 | escalation-east | 15m |
| CALL-509 | 337-555-0149 | escalation-east | 45m |
| CALL-510 | 337-555-0155 | escalation-east | 30m |
| CALL-511 | 337-555-0161 | escalation-east | 15m |
| CALL-512 | 337-555-0168 | escalation-east | 45m |
| CALL-513 | 337-555-0174 | escalation-east | 30m |
| CALL-514 | 337-555-0180 | escalation-east | 15m |
| CALL-515 | 337-555-0187 | escalation-east | 45m |
| CALL-516 | 337-555-0193 | escalation-east | 30m |

## Routing Notes

Escalation records are matched in the following order: verified customer identity, normalized service address, primary email, and callback number. If multiple records match the same service zone, the supervisor matrix assigns the case to the queue with the lowest active backlog. Address-zone matching is deterministic for Savannah service areas and does not depend on the notification profile.

The staging seed process imports the four fixture groups independently. Identity spelling fixtures populate the customer search index. Service address fixtures populate the location resolver. Primary email fixtures populate the notification contact table. Callback number fixtures populate the outbound scheduler table.

## Validation Expectations

Fixture validation checks for duplicate keys, malformed email domains, invalid state abbreviations, unsupported postal-code lengths, and callback numbers outside the reserved test range. The spelling sequence validator accepts only uppercase letters separated by single spaces. The address validator requires a street number, street name, unit designator, city, state abbreviation, and five-digit postal code.

## Change Control

Updates to these fixtures are reviewed with the routing operations owner and the support escalation lead. Fixture identifiers remain stable across staging refreshes so that regression reports can compare queue assignment, notification delivery, and callback scheduling behavior across releases.
