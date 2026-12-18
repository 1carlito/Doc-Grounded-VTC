# Contact Routing Case Handoff Directory

This repository snapshot documents static routing references used by the contact operations team for case handoff, owner lookup, and office-location normalization. The data below is maintained as a workspace artifact for routing simulations, QA fixtures, and internal contact-card validation. Entries are intentionally formatted in the same style used by the routing console so that parsers can validate names, phone numbers, email addresses, extensions, and postal addresses without relying on live directory services.

## Repository Layout

```text
contact-routing/
├── README.md
├── config/
│   ├── handoff-directory.md
│   ├── routing-groups.yml
│   └── office-addresses.yml
├── fixtures/
│   ├── case-handoff-owners.csv
│   ├── owner-contact-cards.json
│   └── extension-map.csv
└── scripts/
    ├── normalize-contact-card.ts
    ├── validate-handoff-owner.ts
    └── export-routing-fixtures.ts
```

## Case Handoff Owner Name Spellings

The following owner-name spelling strings are used by the handoff parser when a case owner is identified by a spelled sequence rather than by a full display name. Each value is stored exactly as rendered in the routing console and is treated as a single normalized token sequence.

| Directory key | Owner spelling | Queue family | Notes |
|---|---|---|---|
| owner-spell-041 | M A R E L L I | billing-escalation | Legacy contact-card spelling |
| owner-spell-042 | T O V E R A N | claims-review | Imported from regional roster |
| owner-spell-043 | S E L V I N O | retention-care | Active handoff owner |
| owner-spell-044 | K E I N E R I | case-handoff | Active handoff owner |
| owner-spell-045 | R A V E N N A | onboarding-support | Active handoff owner |
| owner-spell-046 | L I O R E T T | technical-triage | Active handoff owner |
| owner-spell-047 | N A V A R R I | account-recovery | Active handoff owner |
| owner-spell-048 | C A L D E R A | policy-service | Active handoff owner |
| owner-spell-049 | V E R I N E L | renewals-desk | Active handoff owner |
| owner-spell-050 | O R L A N D I | case-handoff | Alternate roster spelling |
| owner-spell-051 | P E R E G R I | field-support | Active handoff owner |
| owner-spell-052 | D A R I E N O | compliance-review | Active handoff owner |
| owner-spell-053 | H A L V E R I | customer-success | Active handoff owner |
| owner-spell-054 | B E L T R A N | service-intake | Active handoff owner |
| owner-spell-055 | F I O R E L L | partner-care | Active handoff owner |
| owner-spell-056 | A V E R I N O | case-handoff | Historical roster spelling |

## Owner Phone Number Registry

Phone numbers in this table are synthetic directory values reserved for internal routing fixtures. They follow the same formatting rules as production contact cards: three-digit area code, exchange, and line number separated by hyphens.

| Contact ID | Phone number | Region | Routing use |
|---|---:|---|---|
| ph-801-0101 | 801-555-0101 | Mountain West | overflow owner |
| ph-801-0102 | 801-555-0102 | Mountain West | intake owner |
| ph-801-0103 | 801-555-0103 | Mountain West | escalation owner |
| ph-801-0104 | 801-555-0104 | Mountain West | callback owner |
| ph-801-0105 | 801-555-0105 | Mountain West | retention owner |
| ph-801-0106 | 801-555-0106 | Mountain West | claims owner |
| ph-801-0107 | 801-555-0107 | Mountain West | billing owner |
| ph-801-0108 | 801-555-0108 | Mountain West | policy owner |
| ph-801-0109 | 801-555-0109 | Mountain West | renewal owner |
| ph-801-0110 | 801-555-0110 | Mountain West | service owner |
| ph-801-0111 | 801-555-0111 | Mountain West | partner owner |
| ph-801-0112 | 801-555-0112 | Mountain West | compliance owner |
| ph-801-0113 | 801-555-0113 | Mountain West | technical owner |
| ph-801-0114 | 801-555-0114 | Mountain West | onboarding owner |
| ph-801-0115 | 801-555-0115 | Mountain West | case handoff owner |
| ph-801-0116 | 801-555-0116 | Mountain West | backup handoff owner |

## Owner Email Address Registry

Email addresses are fixture-only values under reserved example domains. The local-part convention mirrors the contact-card export format: given name, period, surname, followed by the mailbox domain.

| Mailbox key | Email address | Status | Source fixture |
|---|---|---|---|
| mail-201 | mara.linden@personal-mail.example.net | active | owner-contact-cards.json |
| mail-202 | nico.valen@personal-mail.example.net | active | owner-contact-cards.json |
| mail-203 | elia.raven@personal-mail.example.net | active | owner-contact-cards.json |
| mail-204 | orla.tove@personal-mail.example.net | active | owner-contact-cards.json |
| mail-205 | iris.calen@personal-mail.example.net | active | owner-contact-cards.json |
| mail-206 | theo.marin@personal-mail.example.net | active | owner-contact-cards.json |
| mail-207 | lina.vero@personal-mail.example.net | active | owner-contact-cards.json |
| mail-208 | cato.reni@personal-mail.example.net | active | owner-contact-cards.json |
| mail-209 | vera.solin@personal-mail.example.net | active | owner-contact-cards.json |
| mail-210 | rafi.tolan@personal-mail.example.net | active | owner-contact-cards.json |
| mail-211 | mila.arden@personal-mail.example.net | active | owner-contact-cards.json |
| mail-212 | noel.ivor@personal-mail.example.net | active | owner-contact-cards.json |
| mail-213 | sara.belin@personal-mail.example.net | active | owner-contact-cards.json |
| mail-214 | dion.karel@personal-mail.example.net | active | owner-contact-cards.json |
| mail-215 | pavel.oren@personal-mail.example.net | active | owner-contact-cards.json |
| mail-216 | anja.morel@personal-mail.example.net | active | owner-contact-cards.json |

## Extension Map

Extensions are stored without punctuation and use the `ext` prefix followed by four digits. The routing console accepts only exact extension strings from this map for case handoff owner cards.

| Extension key | Extension | Desk group | Availability class |
|---|---|---|---|
| x-3982 | ext3982 | Cambridge handoff | standard |
| x-3983 | ext3983 | Cambridge handoff | standard |
| x-3984 | ext3984 | Cambridge handoff | standard |
| x-3985 | ext3985 | Cambridge handoff | standard |
| x-3986 | ext3986 | Cambridge handoff | standard |
| x-3987 | ext3987 | Cambridge handoff | standard |
| x-3988 | ext3988 | Cambridge handoff | standard |
| x-3989 | ext3989 | Cambridge handoff | standard |
| x-3990 | ext3990 | Cambridge handoff | standard |
| x-3991 | ext3991 | Cambridge handoff | standard |
| x-3992 | ext3992 | Cambridge handoff | standard |
| x-3993 | ext3993 | Cambridge handoff | standard |
| x-3994 | ext3994 | Cambridge handoff | standard |
| x-3995 | ext3995 | Cambridge handoff | standard |
| x-3996 | ext3996 | Cambridge handoff | standard |
| x-3997 | ext3997 | Cambridge handoff | priority |

## Office Address Normalization Table

The address normalizer preserves street number, street name, unit designator, city, state abbreviation, and ZIP code. These entries are used by the case handoff workflow when an owner card includes an office location rather than a remote-region label.

| Office key | Postal address | Site code | Normalized city |
|---|---|---|---|
| cam-office-301 | 2584 Ivyford Plaza, Unit H1, Cambridge, MA 02139 | CAM-H1 | Cambridge |
| cam-office-302 | 2584 Ivyford Plaza, Unit H2, Cambridge, MA 02139 | CAM-H2 | Cambridge |
| cam-office-303 | 2584 Ivyford Plaza, Unit H3, Cambridge, MA 02139 | CAM-H3 | Cambridge |
| cam-office-304 | 2584 Ivyford Plaza, Unit H4, Cambridge, MA 02139 | CAM-H4 | Cambridge |
| cam-office-305 | 2584 Ivyford Plaza, Unit H5, Cambridge, MA 02139 | CAM-H5 | Cambridge |
| cam-office-306 | 2584 Ivyford Plaza, Unit H6, Cambridge, MA 02139 | CAM-H6 | Cambridge |
| cam-office-307 | 2584 Ivyford Plaza, Unit H7, Cambridge, MA 02139 | CAM-H7 | Cambridge |
| cam-office-308 | 2584 Ivyford Plaza, Unit H8, Cambridge, MA 02139 | CAM-H8 | Cambridge |
| cam-office-309 | 2584 Ivyford Plaza, Unit H9, Cambridge, MA 02139 | CAM-H9 | Cambridge |
| cam-office-310 | 2584 Ivyford Plaza, Unit J1, Cambridge, MA 02139 | CAM-J1 | Cambridge |
| cam-office-311 | 2584 Ivyford Plaza, Unit J2, Cambridge, MA 02139 | CAM-J2 | Cambridge |
| cam-office-312 | 2584 Ivyford Plaza, Unit J3, Cambridge, MA 02139 | CAM-J3 | Cambridge |
| cam-office-313 | 2584 Ivyford Plaza, Unit J4, Cambridge, MA 02139 | CAM-J4 | Cambridge |
| cam-office-314 | 2584 Ivyford Plaza, Unit J5, Cambridge, MA 02139 | CAM-J5 | Cambridge |
| cam-office-315 | 2584 Ivyford Plaza, Unit J6, Cambridge, MA 02139 | CAM-J6 | Cambridge |
| cam-office-316 | 2584 Ivyford Plaza, Unit J7, Cambridge, MA 02139 | CAM-J7 | Cambridge |

## Contact Card Fixture Shape

```json
{
  "caseHandoffOwner": {
    "ownerSpelling": "K E I N E R I",
    "phoneNumber": "801-555-0115",
    "emailAddress": "orla.tove@personal-mail.example.net",
    "extension": "ext3997",
    "officeAddress": "2584 Ivyford Plaza, Unit H4, Cambridge, MA 02139"
  },
  "routingPolicy": {
    "queueFamily": "case-handoff",
    "handoffMode": "owner-card",
    "directorySource": "fixtures/owner-contact-cards.json"
  }
}
```

## Validation Notes

The validator treats each field independently. Owner spellings are compared as space-separated uppercase letter sequences. Phone numbers are compared as formatted strings rather than numeric values. Email addresses are lower-case fixture identifiers. Extensions are exact `ext` strings. Postal addresses are compared after trimming outer whitespace only; internal punctuation and unit labels remain significant.
