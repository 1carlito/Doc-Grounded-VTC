# Contact Routing After-Hours Directory

Repository: `contact-routing-ops`  
Scenario pack: `after_hours_contact`  
Maintainer group: Routing Operations

This document is a static reference for after-hours contact routing fixtures used by the contact center simulator, escalation desk, and QA replay harness. Entries are intentionally formatted as plain directory data so that routing tests can validate names, phone numbers, extensions, backup mailboxes, service addresses, callback windows, and on-call team labels without relying on production CRM exports.

## Requester Name Spelling Fixtures

The following spelled-name sequences are used in after-hours intake records where the requester name is captured letter by letter. Each value is stored exactly as rendered in the fixture payload.

| Fixture key | Spelled sequence | Notes |
|---|---|---|
| `req_spell_001` | A N D R E W K E L L | legacy concierge sample |
| `req_spell_002` | L I N A M O R A L E S | bilingual queue sample |
| `req_spell_003` | T E S S W Y N N | backup contact sample |
| `req_spell_004` | M I R O U L R I C H | after-hours requester sample |
| `req_spell_005` | J O N A H P R I C E | facilities callback sample |
| `req_spell_006` | N O R A V E L A S C O | regional desk sample |
| `req_spell_007` | E L I A S R O W A N | vendor access sample |
| `req_spell_008` | C A R A B E N T O N | account verification sample |
| `req_spell_009` | P A U L I N E H A R T | service desk sample |
| `req_spell_010` | D A R I A S L O A N | overnight routing sample |
| `req_spell_011` | O W E N M A R C H | property contact sample |
| `req_spell_012` | V I V I A N C H O | escalation sample |
| `req_spell_013` | R A F A E L K I M | dispatch sample |
| `req_spell_014` | S A M I R A N A S H | tenant support sample |
| `req_spell_015` | H E N R Y Q U I N N | maintenance sample |
| `req_spell_016` | B R I A N A L E E | alternate intake sample |

## After-Hours Phone Number Pool

Numbers in this pool are reserved documentation values for routing tests. They are grouped with the same North American formatting used by the dialer adapter.

| Route ID | Phone number | Usage class |
|---|---|---|
| `ah_phone_101` | 206-555-0101 | Seattle overflow |
| `ah_phone_102` | 206-555-0104 | Seattle concierge |
| `ah_phone_103` | 206-555-0107 | Seattle facilities |
| `ah_phone_104` | 206-555-0110 | Seattle dispatch |
| `ah_phone_105` | 206-555-0113 | Seattle backup |
| `ah_phone_106` | 206-555-0116 | after-hours primary |
| `ah_phone_107` | 206-555-0119 | after-hours secondary |
| `ah_phone_108` | 206-555-0122 | overnight queue |
| `ah_phone_109` | 206-555-0125 | vendor bridge |
| `ah_phone_110` | 206-555-0128 | property desk |
| `ah_phone_111` | 206-555-0131 | incident intake |
| `ah_phone_112` | 206-555-0134 | maintenance relay |
| `ah_phone_113` | 206-555-0137 | tenant support |
| `ah_phone_114` | 206-555-0140 | regional backup |
| `ah_phone_115` | 206-555-0143 | supervisor line |
| `ah_phone_116` | 206-555-0146 | audit replay |

## Extension Registry

Extensions are represented without spaces to match the IVR metadata field. The registry includes active and synthetic extensions used by the after-hours contact workflow.

| Extension | Queue label | Transfer behavior |
|---|---|---|
| ext3101 | lobby-support | warm transfer |
| ext3104 | tenant-care | warm transfer |
| ext3107 | vendor-access | blind transfer |
| ext3110 | facilities-night | warm transfer |
| ext3113 | dispatch-relay | blind transfer |
| ext3116 | concierge-backup | warm transfer |
| ext3119 | maintenance-intake | blind transfer |
| ext3122 | regional-ops | warm transfer |
| ext3125 | security-desk | blind transfer |
| ext3128 | incident-review | warm transfer |
| ext3131 | supervisor-bridge | warm transfer |
| ext3133 | after-hours-contact | blind transfer |
| ext3136 | escalation-hold | warm transfer |
| ext3139 | qa-replay | blind transfer |
| ext3142 | billing-aftercare | warm transfer |
| ext3145 | access-control | blind transfer |

## Backup Email Directory

Backup email addresses are non-production mailbox fixtures on the `access-mail.example.com` domain. They are used by notification templates and contact-card rendering tests.

| Contact alias | Email address | Template group |
|---|---|---|
| `backup.andrew` | andrew.kell@access-mail.example.com | requester-copy |
| `backup.lina` | lina.morales@access-mail.example.com | requester-copy |
| `backup.jonah` | jonah.price@access-mail.example.com | facilities-copy |
| `backup.nora` | nora.velasco@access-mail.example.com | regional-copy |
| `backup.elias` | elias.rowan@access-mail.example.com | vendor-copy |
| `backup.cara` | cara.benton@access-mail.example.com | account-copy |
| `backup.pauline` | pauline.hart@access-mail.example.com | service-copy |
| `backup.daria` | daria.sloan@access-mail.example.com | overnight-copy |
| `backup.owen` | owen.march@access-mail.example.com | property-copy |
| `backup.vivian` | vivian.cho@access-mail.example.com | escalation-copy |
| `backup.rafael` | rafael.kim@access-mail.example.com | dispatch-copy |
| `backup.samira` | samira.nash@access-mail.example.com | tenant-copy |
| `backup.henry` | henry.quinn@access-mail.example.com | maintenance-copy |
| `backup.briana` | briana.lee@access-mail.example.com | intake-copy |
| `backup.tess` | tess.wynn@access-mail.example.com | after-hours-copy |
| `backup.miro` | miro.ulrich@access-mail.example.com | requester-copy |

## Service Address Fixtures

The address set below is used by geocoding mocks, service-area matching, and contact-card display tests. All addresses are documentation fixtures and do not represent live customer records.

| Address ID | Postal address | Region bucket |
|---|---|---|
| `addr_ash_001` | 2701 Junemont Boulevard, Suite 101, Asheville, NC 28803 | Asheville South |
| `addr_ash_002` | 2715 Junemont Boulevard, Suite 112, Asheville, NC 28803 | Asheville South |
| `addr_ash_003` | 2729 Junemont Boulevard, Suite 124, Asheville, NC 28803 | Asheville South |
| `addr_ash_004` | 2743 Junemont Boulevard, Suite 138, Asheville, NC 28803 | Asheville South |
| `addr_ash_005` | 2757 Junemont Boulevard, Suite 169, Asheville, NC 28803 | Asheville South |
| `addr_ash_006` | 2771 Junemont Boulevard, Suite 181, Asheville, NC 28803 | Asheville South |
| `addr_ash_007` | 2785 Junemont Boulevard, Suite 194, Asheville, NC 28803 | Asheville South |
| `addr_ash_008` | 2799 Junemont Boulevard, Suite 207, Asheville, NC 28803 | Asheville South |
| `addr_ash_009` | 2813 Junemont Boulevard, Suite 219, Asheville, NC 28803 | Asheville South |
| `addr_ash_010` | 2827 Junemont Boulevard, Suite 231, Asheville, NC 28803 | Asheville South |
| `addr_ash_011` | 2841 Junemont Boulevard, Suite 244, Asheville, NC 28803 | Asheville South |
| `addr_ash_012` | 2855 Junemont Boulevard, Suite 256, Asheville, NC 28803 | Asheville South |
| `addr_ash_013` | 2869 Junemont Boulevard, Suite 268, Asheville, NC 28803 | Asheville South |
| `addr_ash_014` | 2883 Junemont Boulevard, Suite 281, Asheville, NC 28803 | Asheville South |
| `addr_ash_015` | 2897 Junemont Boulevard, Suite 293, Asheville, NC 28803 | Asheville South |
| `addr_ash_016` | 2911 Junemont Boulevard, Suite 306, Asheville, NC 28803 | Asheville South |

## Callback Window Catalog

Callback windows are stored as display strings because the routing UI preserves the caller-facing time zone suffix. The scheduler separately normalizes these values to UTC.

| Window code | Callback window | Queue use |
|---|---|---|
| `cb_pt_001` | 8:00-9:00 AM PT | early callback |
| `cb_pt_002` | 8:30-9:30 AM PT | early callback |
| `cb_pt_003` | 9:15-10:15 AM PT | morning callback |
| `cb_pt_004` | 10:00-11:00 AM PT | morning callback |
| `cb_pt_005` | 10:45-11:45 AM PT | morning callback |
| `cb_pt_006` | 11:30-12:30 PM PT | midday callback |
| `cb_pt_007` | 12:15-1:15 PM PT | midday callback |
| `cb_pt_008` | 12:50-1:50 PM PT | after-hours callback |
| `cb_pt_009` | 1:20-2:20 PM PT | afternoon callback |
| `cb_pt_010` | 2:05-3:05 PM PT | afternoon callback |
| `cb_pt_011` | 2:45-3:45 PM PT | afternoon callback |
| `cb_pt_012` | 3:30-4:30 PM PT | late callback |
| `cb_pt_013` | 4:10-5:10 PM PT | late callback |
| `cb_pt_014` | 4:55-5:55 PM PT | late callback |
| `cb_pt_015` | 5:40-6:40 PM PT | evening callback |
| `cb_pt_016` | 6:25-7:25 PM PT | evening callback |

## On-Call Team Labels

Team labels are short acronyms or initialisms used in routing rules, pager annotations, and escalation summaries. The values are case-sensitive in fixture comparisons.

| Team label | Ownership area | Pager policy |
|---|---|---|
| NOC | network operations | network-primary |
| SOC | security operations | security-primary |
| SRE | reliability engineering | reliability-primary |
| DBA | database administration | data-primary |
| IAM | identity access management | identity-primary |
| TSE | technical support engineering | support-primary |
| CSM | customer success management | customer-primary |
| FSO | field service operations | field-primary |
| RTO | regional technical operations | regional-primary |
| QAE | quality assurance engineering | quality-primary |
| DRE | data reliability engineering | data-primary |
| MOP | maintenance operations | maintenance-primary |
| VMO | vendor management office | vendor-primary |
| BCP | business continuity planning | continuity-primary |
| EOC | emergency operations center | emergency-primary |
| TLM | tenant lifecycle management | tenant-primary |

## Fixture Serialization Notes

The after-hours contact fixture is serialized as a single contact card with independent fields for requester spelling, phone number, extension, backup email, service address, callback window, and on-call team. Downstream tests compare exact strings from the tables above. No normalization is applied to hyphens in phone numbers, suite punctuation in addresses, or spacing in spelled-name sequences.

Example schema shape:

```yaml
contact_card:
  requester_spelling: string
  after_hours_number: string
  after_hours_extension: string
  backup_email: string
  service_address: string
  callback_window: string
  on_call_team: string
```

The routing simulator reads these values from static YAML snapshots under `fixtures/after_hours_contact/` and renders them into the agent desktop preview, notification payload, and escalation summary. The same values are also mirrored in CSV exports for regression tests that validate column ordering and display formatting.
