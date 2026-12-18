# Contact Routing After-Hours Directory

Repository: `contact-routing-ops`  
Scenario pack: `after_hours_contact`  
Maintainer group: Routing Operations

This document is a static reference for after-hours contact routing records used by the contact center routing service, escalation desk, and overnight coverage scheduler. Entries are maintained as directory fixtures and are consumed by the routing validation job during nightly sync. The values below are representative of the current workspace state and are not generated from call transcripts.

## Directory Layout

```text
contact-routing-ops/
  README.md
  config/
    after-hours.yml
    routing-groups.yml
    escalation-windows.yml
  data/
    contacts-after-hours.csv
    backup-mailboxes.csv
    service-addresses.csv
    callback-windows.csv
  scripts/
    validate-after-hours.js
    export-routing-fixtures.js
    normalize-phone-fields.js
```

## Requester Name Spelling Fixtures

The following spelled-name sequences are accepted by the after-hours intake parser for requester identity confirmation. Each sequence is stored exactly as displayed in the fixture column.

| Fixture key | Spelled sequence | Notes |
|---|---|---|
| req-spell-001 | M A R L O W E | legacy vendor contact |
| req-spell-002 | T H A Y N E R | regional facilities queue |
| req-spell-003 | C O R V I N A | overnight billing liaison |
| req-spell-004 | Z E V P R Y C E | requester spelling fixture |
| req-spell-005 | L I N D Q U I S T | account recovery contact |
| req-spell-006 | B R E N N A N | service desk alias |
| req-spell-007 | K E S T R E L | temporary routing record |
| req-spell-008 | V A L E N T E | partner support contact |
| req-spell-009 | D O R S E T T | facilities escalation |
| req-spell-010 | P A X T O N E | callback verification |
| req-spell-011 | H A R R I S O N | customer operations |
| req-spell-012 | N O V A K I A | intake spelling sample |
| req-spell-013 | S E L W Y N E | after-hours roster |
| req-spell-014 | G R A N T L E Y | routing QA fixture |
| req-spell-015 | F E N W I C K | mailbox owner spelling |
| req-spell-016 | R O S E M O N T | service address contact |

## After-Hours Phone Numbers

Phone numbers in this table are normalized to NANP hyphenated format before being written to `contacts-after-hours.csv`. The routing engine treats these as direct callback numbers for after-hours handling.

| Route ID | Phone number | Region | Status |
|---|---|---|---|
| ah-phone-101 | 215-555-0184 | Philadelphia | active |
| ah-phone-102 | 267-555-0198 | Philadelphia | active |
| ah-phone-103 | 267-555-0122 | Philadelphia | active |
| ah-phone-104 | 212-555-0147 | New York | active |
| ah-phone-105 | 646-555-0173 | New York | standby |
| ah-phone-106 | 585-555-0166 | Rochester | active |
| ah-phone-107 | 716-555-0119 | Buffalo | standby |
| ah-phone-108 | 315-555-0135 | Syracuse | active |
| ah-phone-109 | 609-555-0181 | Trenton | active |
| ah-phone-110 | 856-555-0154 | Camden | standby |
| ah-phone-111 | 973-555-0128 | Newark | active |
| ah-phone-112 | 201-555-0191 | Jersey City | active |
| ah-phone-113 | 302-555-0142 | Wilmington | standby |
| ah-phone-114 | 410-555-0177 | Baltimore | active |
| ah-phone-115 | 443-555-0106 | Baltimore | active |
| ah-phone-116 | 484-555-0162 | Allentown | standby |

## Extension Registry

Extensions are stored without spaces and are matched as opaque identifiers by the IVR bridge. The `ext` prefix is required in the fixture file.

| Extension key | Extension | Queue binding |
|---|---|---|
| ext-key-01 | ext8104 | overnight triage |
| ext-key-02 | ext8112 | facilities relay |
| ext-key-03 | ext8128 | billing relay |
| ext-key-04 | ext8140 | customer operations |
| ext-key-05 | ext8156 | regional dispatch |
| ext-key-06 | ext8172 | service desk |
| ext-key-07 | ext8188 | escalation bridge |
| ext-key-08 | ext8200 | after-hours contact |
| ext-key-09 | ext8216 | backup operator |
| ext-key-10 | ext8232 | incident intake |
| ext-key-11 | ext8248 | network relay |
| ext-key-12 | ext8264 | vendor desk |
| ext-key-13 | ext8280 | property support |
| ext-key-14 | ext8296 | callback queue |
| ext-key-15 | ext8312 | supervisor line |
| ext-key-16 | ext8328 | audit mailbox |

## Backup Email Mailboxes

Backup email addresses are used when the primary after-hours route cannot be confirmed by the contact center adapter. All addresses in this section belong to the same internal routing test domain.

| Mailbox ID | Email address | Purpose |
|---|---|---|
| mbx-201 | arden.pike@inbox-route.example.net | overnight confirmation |
| mbx-202 | mila.ross@inbox-route.example.net | facilities backup |
| mbx-203 | faye.noll@inbox-route.example.net | after-hours backup |
| mbx-204 | theo.voss@inbox-route.example.net | escalation copy |
| mbx-205 | lena.hart@inbox-route.example.net | regional dispatch |
| mbx-206 | owen.kerr@inbox-route.example.net | service desk copy |
| mbx-207 | iris.bell@inbox-route.example.net | callback audit |
| mbx-208 | nico.reed@inbox-route.example.net | vendor relay |
| mbx-209 | june.moss@inbox-route.example.net | incident intake |
| mbx-210 | caleb.finn@inbox-route.example.net | supervisor review |
| mbx-211 | vera.lane@inbox-route.example.net | queue fallback |
| mbx-212 | simon.gray@inbox-route.example.net | routing QA |
| mbx-213 | elise.wynn@inbox-route.example.net | mailbox monitor |
| mbx-214 | grant.hale@inbox-route.example.net | overnight archive |
| mbx-215 | noah.bryce@inbox-route.example.net | contact validation |
| mbx-216 | clara.dunn@inbox-route.example.net | secondary notice |

## Service Address Fixtures

Service addresses are retained for routing records that require location-aware escalation. Address strings are stored as single-line postal values in the CSV export.

| Address ID | Postal address | Coverage zone |
|---|---|---|
| addr-301 | 1182 Linden Avenue, Suite 210, Rochester, NY 14607 | Rochester central |
| addr-302 | 3449 Norridge Lane, Suite 644, Rochester, NY 14620 | Rochester south |
| addr-303 | 902 Eastview Road, Floor 3, Rochester, NY 14618 | Rochester east |
| addr-304 | 4716 Maple Ridge Drive, Unit 12, Rochester, NY 14623 | Rochester west |
| addr-305 | 2601 Brighton Park, Suite 405, Rochester, NY 14610 | Brighton |
| addr-306 | 7350 Clover Street, Building B, Rochester, NY 14624 | Gates |
| addr-307 | 1899 Highland Crossing, Suite 118, Rochester, NY 14609 | Highland |
| addr-308 | 5124 Winton Road South, Suite 302, Rochester, NY 14618 | Winton |
| addr-309 | 640 Ridgeway Avenue, Floor 2, Rochester, NY 14615 | Ridgeway |
| addr-310 | 2775 Elmwood Terrace, Suite 700, Rochester, NY 14620 | Elmwood |
| addr-311 | 830 University Avenue, Suite 515, Rochester, NY 14607 | University |
| addr-312 | 1496 Monroe Avenue, Unit 8, Rochester, NY 14618 | Monroe |
| addr-313 | 3900 Lyell Road, Suite 226, Rochester, NY 14606 | Lyell |
| addr-314 | 2215 South Clinton Avenue, Floor 4, Rochester, NY 14618 | Clinton |
| addr-315 | 705 Park Avenue, Suite 144, Rochester, NY 14607 | Park |
| addr-316 | 1660 Mount Hope Avenue, Suite 330, Rochester, NY 14620 | Mount Hope |

## Callback Window Catalog

Callback windows are represented in Pacific Time for the routing scheduler. The parser accepts the exact range string shown in the fixture column.

| Window ID | Callback window | Queue policy |
|---|---|---|
| cbw-401 | 8:00-9:00 AM PT | early overnight |
| cbw-402 | 9:10-10:10 AM PT | morning relay |
| cbw-403 | 10:20-11:20 AM PT | standard callback |
| cbw-404 | 11:30-12:30 PM PT | midday relay |
| cbw-405 | 12:20-1:20 PM PT | after-hours callback |
| cbw-406 | 1:30-2:30 PM PT | afternoon relay |
| cbw-407 | 2:40-3:40 PM PT | late afternoon |
| cbw-408 | 3:50-4:50 PM PT | closing window |
| cbw-409 | 4:00-5:00 PM PT | end-of-day |
| cbw-410 | 5:10-6:10 PM PT | evening relay |
| cbw-411 | 6:20-7:20 PM PT | night intake |
| cbw-412 | 7:30-8:30 PM PT | night callback |
| cbw-413 | 8:40-9:40 PM PT | late night |
| cbw-414 | 9:50-10:50 PM PT | overnight bridge |
| cbw-415 | 10:00-11:00 PM PT | final callback |
| cbw-416 | 11:10-12:10 AM PT | rollover window |

## On-Call Team Codes

Team codes are short uppercase identifiers used by the escalation router. These values are mapped to queue ownership in `routing-groups.yml`.

| Team key | Team code | Description |
|---|---|---|
| team-501 | SOC | security operations center |
| team-502 | NOC | network operations center |
| team-503 | SRE | site reliability engineering |
| team-504 | DBA | database administration |
| team-505 | IAM | identity access management |
| team-506 | EOC | emergency operations center |
| team-507 | TAC | technical assistance center |
| team-508 | CRC | customer response center |
| team-509 | FSO | field service operations |
| team-510 | RMA | returns management authorization |
| team-511 | QAT | quality assurance triage |
| team-512 | DRT | disaster recovery team |
| team-513 | VMO | vendor management office |
| team-514 | PMO | program management office |
| team-515 | HDS | help desk services |
| team-516 | OPS | operations support |

## CSV Export Notes

The nightly export writes one row per active after-hours route. The export process preserves spelling sequences, phone numbers, extensions, email addresses, postal addresses, callback windows, and team codes exactly as configured in the source tables. Downstream consumers should treat these fields as display-safe strings rather than attempting to infer formatting from punctuation or spacing.

```csv
route_id,requester_spelling,phone_number,extension,backup_email,service_address,callback_window,on_call_team
sample-001,C O R V I N A,267-555-0198,ext8128,mila.ross@inbox-route.example.net,"1182 Linden Avenue, Suite 210, Rochester, NY 14607",10:20-11:20 AM PT,SOC
sample-002,Z E V P R Y C E,267-555-0122,ext8200,faye.noll@inbox-route.example.net,"3449 Norridge Lane, Suite 644, Rochester, NY 14620",12:20-1:20 PM PT,NOC
sample-003,L I N D Q U I S T,585-555-0166,ext8248,june.moss@inbox-route.example.net,"1660 Mount Hope Avenue, Suite 330, Rochester, NY 14620",6:20-7:20 PM PT,SRE
```

## Validation Behavior

The validation script checks for duplicate route identifiers, malformed phone numbers, missing `ext` prefixes, non-domain backup mailboxes, incomplete postal addresses, callback windows without `PT`, and team codes not present in the routing group map. Static fixtures are reviewed during repository changes and are not modified by the runtime router.
