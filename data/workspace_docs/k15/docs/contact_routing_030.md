# BeSimple Contact Routing Directory

Static reference for after-hours contact routing, escalation ownership, and service-address verification. This document is maintained by Support Operations and is used by the contact-routing service, the overnight answering vendor, and the internal incident desk. Entries are grouped by routing scenario and are not intended to replace the CRM record of authority.

## Repository Context

```text
contact-routing/
├── config/
│   ├── after-hours-directory.md
│   ├── callback-windows.yml
│   ├── escalation-teams.yml
│   └── vendor-handoff-notes.md
├── data/
│   ├── service-addresses.csv
│   ├── backup-mailboxes.csv
│   └── phone-extensions.csv
└── runbooks/
    ├── after-hours-contact.md
    ├── weekend-routing.md
    └── holiday-coverage.md
```

## Requester Name Spelling Registry

The following spelled sequences are stored exactly as received from account intake forms. They are used for disambiguation when a requester name is not reliably matched by the speech capture layer or by the CRM fuzzy-search index.

| Registry key | Spelled sequence | Notes |
|---|---|---|
| req-spell-301 | M A R I N E L | legacy intake spelling |
| req-spell-302 | T O R V A N E | vendor callback spelling |
| req-spell-303 | C A L D E R O | account alias spelling |
| req-spell-304 | N E R I V A L | overnight desk spelling |
| req-spell-305 | L I O L A R K | requester spelling record |
| req-spell-306 | S A V E R I N | support queue spelling |
| req-spell-307 | D A R I O N E | billing contact spelling |
| req-spell-308 | R I L L A N O | service-site spelling |
| req-spell-309 | V E L O R I A | customer admin spelling |
| req-spell-310 | K A R E L I N | facilities spelling |
| req-spell-311 | P A L O R I S | dispatch spelling |
| req-spell-312 | E L I A N O R | alternate requester spelling |
| req-spell-313 | B R A V E L I | partner spelling |
| req-spell-314 | O R I L A N T | intake correction spelling |
| req-spell-315 | F E N R I L A | escalation spelling |
| req-spell-316 | L A R I V E N | archived spelling |

## After-Hours Phone Numbers

Numbers in this table are normalized to NANP hyphenated format. The routing engine treats these as callable destinations only when the associated scenario is active in `callback-windows.yml`.

| Route ID | Phone number | Use case |
|---|---|---|
| ah-phone-110 | 646-555-0104 | primary overnight desk |
| ah-phone-111 | 646-555-0116 | weekend overflow |
| ah-phone-112 | 646-555-0189 | facilities bridge |
| ah-phone-113 | 646-555-0142 | vendor relay |
| ah-phone-114 | 646-555-0128 | after-hours contact |
| ah-phone-115 | 646-555-0173 | account manager backup |
| ah-phone-116 | 646-555-0197 | incident coordinator |
| ah-phone-117 | 646-555-0135 | regional support |
| ah-phone-118 | 646-555-0161 | dispatch desk |
| ah-phone-119 | 646-555-0158 | customer success backup |
| ah-phone-120 | 646-555-0109 | security desk |
| ah-phone-121 | 646-555-0182 | maintenance queue |
| ah-phone-122 | 646-555-0113 | triage assistant |
| ah-phone-123 | 646-555-0191 | escalation bridge |
| ah-phone-124 | 646-555-0149 | service coordinator |
| ah-phone-125 | 646-555-0168 | overnight supervisor |

## Extension Directory

Extensions are stored without spaces and are passed through to the telephony provider as post-dial digits. The `ext` prefix is part of the canonical value in the routing database.

| Extension key | Extension | Owner |
|---|---|---|
| ext-key-4201 | ext4201 | support pod A |
| ext-key-4214 | ext4214 | support pod B |
| ext-key-4228 | ext4228 | dispatch lead |
| ext-key-4236 | ext4236 | facilities desk |
| ext-key-4242 | ext4242 | incident desk |
| ext-key-4255 | ext4255 | vendor liaison |
| ext-key-4267 | ext4267 | after-hours route |
| ext-key-4279 | ext4279 | customer success |
| ext-key-4284 | ext4284 | account operations |
| ext-key-4296 | ext4296 | overnight supervisor |
| ext-key-4303 | ext4303 | security desk |
| ext-key-4317 | ext4317 | maintenance queue |
| ext-key-4325 | ext4325 | regional support |
| ext-key-4338 | ext4338 | escalation bridge |
| ext-key-4346 | ext4346 | triage assistant |
| ext-key-4359 | ext4359 | service coordinator |

## Backup Email Mailboxes

Backup email addresses are used when the phone route fails, when the answering vendor cannot complete a warm transfer, or when a written confirmation is required for compliance. All addresses below are accepted by the support mail gateway.

| Mailbox ID | Email address | Routing note |
|---|---|---|
| mail-501 | lena.ortiz@support.besimple.com | customer success backup |
| mail-502 | marco.vail@support.besimple.com | overnight supervisor |
| mail-503 | rafi.neri@support.besimple.com | backup contact mailbox |
| mail-504 | dina.kroll@support.besimple.com | dispatch desk |
| mail-505 | omar.sethi@support.besimple.com | incident coordinator |
| mail-506 | priya.mason@support.besimple.com | account operations |
| mail-507 | caleb.rin@support.besimple.com | facilities desk |
| mail-508 | nora.bel@support.besimple.com | vendor liaison |
| mail-509 | elio.marin@support.besimple.com | regional support |
| mail-510 | tara.venn@support.besimple.com | triage assistant |
| mail-511 | simon.arke@support.besimple.com | maintenance queue |
| mail-512 | jules.reni@support.besimple.com | escalation bridge |
| mail-513 | maya.lior@support.besimple.com | service coordinator |
| mail-514 | ivan.pell@support.besimple.com | security desk |
| mail-515 | bea.nolan@support.besimple.com | weekend overflow |
| mail-516 | theo.rill@support.besimple.com | primary overnight desk |

## Service Address Reference

Service addresses are formatted for direct comparison with the CRM address field. Suite numbers are retained because several Denver-area accounts share street addresses across different tenants.

| Address ID | Postal address | Account note |
|---|---|---|
| addr-701 | 4109 Rillhaven Way, Suite 702, Denver, CO 80211 | north tenant |
| addr-702 | 4125 Rillhaven Way, Suite 716, Denver, CO 80211 | facilities account |
| addr-703 | 4141 Rillhaven Way, Suite 748, Denver, CO 80211 | service address |
| addr-704 | 4157 Rillhaven Way, Suite 732, Denver, CO 80211 | billing tenant |
| addr-705 | 4173 Rillhaven Way, Suite 764, Denver, CO 80211 | dispatch tenant |
| addr-706 | 4199 Rillhaven Way, Suite 780, Denver, CO 80211 | maintenance tenant |
| addr-707 | 4207 Rillhaven Way, Suite 706, Denver, CO 80211 | regional office |
| addr-708 | 4221 Rillhaven Way, Suite 718, Denver, CO 80211 | customer admin |
| addr-709 | 4239 Rillhaven Way, Suite 744, Denver, CO 80211 | vendor office |
| addr-710 | 4255 Rillhaven Way, Suite 752, Denver, CO 80211 | support annex |
| addr-711 | 4271 Rillhaven Way, Suite 768, Denver, CO 80211 | security desk |
| addr-712 | 4287 Rillhaven Way, Suite 776, Denver, CO 80211 | overflow site |
| addr-713 | 4303 Rillhaven Way, Suite 784, Denver, CO 80211 | account operations |
| addr-714 | 4319 Rillhaven Way, Suite 792, Denver, CO 80211 | escalation site |
| addr-715 | 4335 Rillhaven Way, Suite 708, Denver, CO 80211 | weekend desk |
| addr-716 | 4351 Rillhaven Way, Suite 724, Denver, CO 80211 | archived tenant |

## Callback Window Catalog

Callback windows are stored as display strings because the answering vendor reads them from the routing dashboard. The timezone suffix is required for all Mountain Time entries.

| Window ID | Callback window | Coverage label |
|---|---|---|
| cb-801 | 6:00-7:00 AM MT | early facilities |
| cb-802 | 6:30-7:30 AM MT | early support |
| cb-803 | 7:00-8:00 AM MT | morning triage |
| cb-804 | 7:30-8:30 AM MT | after-hours callback |
| cb-805 | 8:00-9:00 AM MT | standard opening |
| cb-806 | 8:30-9:30 AM MT | account operations |
| cb-807 | 9:00-10:00 AM MT | customer success |
| cb-808 | 9:30-10:30 AM MT | vendor follow-up |
| cb-809 | 10:00-11:00 AM MT | maintenance queue |
| cb-810 | 10:30-11:30 AM MT | regional support |
| cb-811 | 11:00-12:00 PM MT | midday triage |
| cb-812 | 11:30-12:30 PM MT | dispatch review |
| cb-813 | 12:00-1:00 PM MT | lunch coverage |
| cb-814 | 12:30-1:30 PM MT | escalation review |
| cb-815 | 1:00-2:00 PM MT | afternoon support |
| cb-816 | 1:30-2:30 PM MT | service coordinator |

## On-Call Team Codes

Team codes are three-letter uppercase identifiers used by the routing service and the incident desk. Codes are not expanded in the telephony payload.

| Team key | Team code | Scope |
|---|---|---|
| team-901 | NOC | network operations |
| team-902 | SOC | security operations |
| team-903 | TAC | technical assistance |
| team-904 | SRE | reliability engineering |
| team-905 | CSM | customer success management |
| team-906 | FSO | field service operations |
| team-907 | DSK | dispatch desk |
| team-908 | OPS | operations desk |
| team-909 | ENG | engineering escalation |
| team-910 | QAT | quality assurance triage |
| team-911 | BIL | billing support |
| team-912 | FAC | facilities coordination |
| team-913 | VND | vendor management |
| team-914 | RGN | regional support |
| team-915 | MNT | maintenance response |
| team-916 | ESC | escalation coordination |

## Routing Record Shape

```yaml
scenario: after_hours_contact
source: answering_vendor
match_fields:
  - requester_spelling
  - service_address
  - callback_window
fallbacks:
  phone_route: after_hours_number
  extension_route: after_hours_extension
  email_route: backup_email
team_assignment:
  code_source: escalation-teams.yml
  default_timezone: America/Denver
```

## Operational Notes

- Phone numbers and extensions are synchronized nightly from the telephony admin export.
- Backup email addresses are validated by the support mail gateway before publication.
- Service addresses are compared as full strings; partial street matching is disabled for after-hours routing.
- Callback windows are displayed in the vendor dashboard exactly as stored in this document.
- Team codes are consumed by downstream incident tooling without expansion or localization.
