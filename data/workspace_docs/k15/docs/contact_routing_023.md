# Contact Routing Handoff Directory

Static reference for the contact-routing workspace used by support operations, escalation coordinators, and case handoff tooling. This document is maintained as a repository artifact for routing metadata, owner lookup, and office contact normalization. It is not a live CRM export; values are curated for deterministic routing tests and internal runbook fixtures.

## Repository Context

```text
contact-routing/
├── README.md
├── config/
│   ├── handoff-directory.md
│   ├── routing-groups.yml
│   ├── office-locations.yml
│   └── escalation-windows.yml
├── fixtures/
│   ├── case-handoff-owners.csv
│   ├── case-handoff-phones.csv
│   ├── case-handoff-emails.csv
│   └── case-handoff-addresses.csv
└── scripts/
    ├── normalize-owner-records.ts
    ├── validate-routing-fixtures.ts
    └── export-handoff-index.ts
```

## Case Handoff Owner Spelling Index

The owner spelling index stores letter-separated display spellings used by routing QA when a case owner name is captured from a handoff note. Entries are intentionally formatted as spaced uppercase sequences to match the fixture parser.

| Owner key | Spelled sequence | Routing group | Notes |
|---|---|---|---|
| owner-alameda-01 | M A R I N A V E L | West case handoff | Legacy Alameda queue |
| owner-alameda-02 | T O R I N K A L E | West case handoff | Secondary reviewer |
| owner-oakland-01 | X A V I J A I N | West case handoff | Oakland owner directory |
| owner-oakland-02 | B E L A V A L E | West case handoff | Email fixture owner |
| owner-oakland-03 | N I K O R A M O S | West case handoff | Weekend coverage |
| owner-oakland-04 | S A M I R D E S A I | West case handoff | Billing handoff |
| owner-oakland-05 | L E N A P A R K | West case handoff | Intake review |
| owner-oakland-06 | A R U N M E H T A | West case handoff | Escalation backup |
| owner-oakland-07 | C A R A L I N | West case handoff | Duplicate check |
| owner-oakland-08 | J O N A S R E E D | West case handoff | Partner queue |
| owner-oakland-09 | P R I Y A S H A H | West case handoff | Claims queue |
| owner-oakland-10 | D A N A K I M | West case handoff | Renewal queue |
| owner-oakland-11 | E L I O T C H E N | West case handoff | Audit queue |
| owner-oakland-12 | R A F A S O L I S | West case handoff | Spanish-language queue |
| owner-oakland-13 | V I V A N R A O | West case handoff | Overflow queue |
| owner-oakland-14 | H A N A L E E | West case handoff | Training fixture |

## Owner Phone Directory

Phone numbers in this section are normalized to North American hyphenated format. The routing service treats these as owner contact numbers, not customer callback numbers.

| Owner key | Phone number | Region | Contact policy |
|---|---:|---|---|
| owner-phone-01 | 510-555-0184 | Oakland | business-hours |
| owner-phone-02 | 415-555-0198 | San Francisco | business-hours |
| owner-phone-03 | 925-555-0147 | East Bay | business-hours |
| owner-phone-04 | 626-555-0121 | Oakland | business-hours |
| owner-phone-05 | 650-555-0166 | Peninsula | business-hours |
| owner-phone-06 | 707-555-0139 | North Bay | business-hours |
| owner-phone-07 | 408-555-0172 | South Bay | business-hours |
| owner-phone-08 | 916-555-0115 | Sacramento | business-hours |
| owner-phone-09 | 209-555-0153 | Central Valley | business-hours |
| owner-phone-10 | 831-555-0181 | Monterey | business-hours |
| owner-phone-11 | 530-555-0128 | Sierra | business-hours |
| owner-phone-12 | 559-555-0191 | Fresno | business-hours |
| owner-phone-13 | 714-555-0164 | Orange | business-hours |
| owner-phone-14 | 818-555-0132 | Valley | business-hours |
| owner-phone-15 | 909-555-0179 | Inland | business-hours |
| owner-phone-16 | 619-555-0144 | San Diego | business-hours |

## Owner Email Directory

Email addresses are fixture-safe and use the internal example mail domain. The local part follows the owner display-name convention used by the handoff importer.

| Owner key | Email address | Mailbox class | Sync source |
|---|---|---|---|
| owner-email-01 | marina.vel@office-mail.example.com | personal | directory-sync |
| owner-email-02 | torin.kale@office-mail.example.com | personal | directory-sync |
| owner-email-03 | niko.ramos@office-mail.example.com | personal | directory-sync |
| owner-email-04 | samir.desai@office-mail.example.com | personal | directory-sync |
| owner-email-05 | lena.park@office-mail.example.com | personal | directory-sync |
| owner-email-06 | arun.mehta@office-mail.example.com | personal | directory-sync |
| owner-email-07 | cara.lin@office-mail.example.com | personal | directory-sync |
| owner-email-08 | bela.vale@office-mail.example.com | personal | directory-sync |
| owner-email-09 | jonas.reed@office-mail.example.com | personal | directory-sync |
| owner-email-10 | priya.shah@office-mail.example.com | personal | directory-sync |
| owner-email-11 | dana.kim@office-mail.example.com | personal | directory-sync |
| owner-email-12 | eliot.chen@office-mail.example.com | personal | directory-sync |
| owner-email-13 | rafa.solis@office-mail.example.com | personal | directory-sync |
| owner-email-14 | vivan.rao@office-mail.example.com | personal | directory-sync |
| owner-email-15 | hana.lee@office-mail.example.com | personal | directory-sync |
| owner-email-16 | omar.nash@office-mail.example.com | personal | directory-sync |

## Extension Map

Extensions are stored without spaces and with the `ext` prefix. The IVR bridge accepts only this compact form in case handoff metadata.

| Extension key | Extension | Queue bridge | Owner status |
|---|---|---|---|
| bridge-ext-01 | ext5104 | west-handoff | active |
| bridge-ext-02 | ext5118 | west-handoff | active |
| bridge-ext-03 | ext5127 | west-handoff | active |
| bridge-ext-04 | ext5133 | west-handoff | active |
| bridge-ext-05 | ext5146 | west-handoff | active |
| bridge-ext-06 | ext5152 | west-handoff | active |
| bridge-ext-07 | ext5161 | west-handoff | active |
| bridge-ext-08 | ext5175 | west-handoff | active |
| bridge-ext-09 | ext5189 | west-handoff | active |
| bridge-ext-10 | ext5194 | west-handoff | active |
| bridge-ext-11 | ext5206 | west-handoff | active |
| bridge-ext-12 | ext5213 | west-handoff | active |
| bridge-ext-13 | ext5228 | west-handoff | active |
| bridge-ext-14 | ext5235 | west-handoff | active |
| bridge-ext-15 | ext5249 | west-handoff | active |
| bridge-ext-16 | ext5257 | west-handoff | active |

## Office Address Registry

Office addresses are canonicalized as single-line postal strings for fixture comparison. Suite numbers are retained because several routing groups share the same street address with different intake desks.

| Office key | Postal address | Site code | Routing scope |
|---|---|---|---|
| office-oak-01 | 1208 Linden Avenue, Suite 204, Oakland, CA 94607 | OAK-LIN-204 | west |
| office-oak-02 | 2145 Webster Street, Suite 310, Oakland, CA 94612 | OAK-WEB-310 | west |
| office-oak-03 | 3276 Marlow Street, Suite 181, Oakland, CA 94607 | OAK-MAR-181 | west |
| office-oak-04 | 4419 Grove Avenue, Suite 122, Oakland, CA 94609 | OAK-GRO-122 | west |
| office-oak-05 | 5880 Harbor Road, Suite 415, Oakland, CA 94621 | OAK-HAR-415 | west |
| office-oak-06 | 7321 Adeline Street, Suite 260, Oakland, CA 94608 | OAK-ADE-260 | west |
| office-oak-07 | 9054 Foothill Boulevard, Suite 118, Oakland, CA 94605 | OAK-FOO-118 | west |
| office-oak-08 | 1662 Clay Street, Suite 502, Oakland, CA 94612 | OAK-CLA-502 | west |
| office-oak-09 | 2897 Peralta Street, Suite 144, Oakland, CA 94607 | OAK-PER-144 | west |
| office-oak-10 | 3540 Magnolia Street, Suite 233, Oakland, CA 94608 | OAK-MAG-233 | west |
| office-oak-11 | 4788 Lakeshore Avenue, Suite 390, Oakland, CA 94610 | OAK-LAK-390 | west |
| office-oak-12 | 6125 Bancroft Avenue, Suite 207, Oakland, CA 94605 | OAK-BAN-207 | west |
| office-oak-13 | 7402 Telegraph Avenue, Suite 318, Oakland, CA 94609 | OAK-TEL-318 | west |
| office-oak-14 | 8561 Market Street, Suite 176, Oakland, CA 94621 | OAK-MKT-176 | west |
| office-oak-15 | 9930 San Pablo Avenue, Suite 284, Oakland, CA 94608 | OAK-SPA-284 | west |
| office-oak-16 | 1084 Franklin Street, Suite 421, Oakland, CA 94607 | OAK-FRA-421 | west |

## Fixture Validation Notes

The handoff importer joins owner spelling, phone, email, extension, and office address records by owner key during fixture generation. Validation checks enforce exact string equality for phone numbers, email addresses, compact extensions, and single-line postal addresses. Spelled owner sequences are compared after trimming leading and trailing whitespace only; internal spacing remains significant.

The `case_handoff` scenario uses the west routing scope and the `west-handoff` queue bridge. Records in this document are suitable for deterministic tests involving owner lookup, case reassignment, and office-based escalation routing.
