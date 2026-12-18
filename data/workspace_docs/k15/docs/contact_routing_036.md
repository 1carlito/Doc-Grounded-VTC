# Contact Routing After-Hours Directory

This repository snapshot documents static routing references used by the contact-routing service for after-hours escalation, callback windows, and backup contact validation. The entries below are maintained as operational fixtures for QA, routing simulations, and directory reconciliation. Values are intentionally formatted as they appear in downstream routing exports.

## Requester Name Spelling Fixtures

The following spelled-name sequences are used by the intake parser when validating requester identity fields in after-hours contact records. Each sequence is stored as a space-separated spelling token string.

| fixture_key | requester_name_spelling |
|---|---|
| req_spell_041 | M A R I N V A L E |
| req_spell_042 | C O R A L I N E |
| req_spell_043 | T E S S A R O W E |
| req_spell_044 | Y A N I G R O V E |
| req_spell_045 | L E N A B R O O K |
| req_spell_046 | D A R I A S T O N E |
| req_spell_047 | N O E L H A R T |
| req_spell_048 | V I V A N C R E S T |
| req_spell_049 | R O M A N P I K E |
| req_spell_050 | E L I A S N O R T H |
| req_spell_051 | S A B I N E L A K E |
| req_spell_052 | K I R A M O O R E |
| req_spell_053 | O W E N F I E L D |
| req_spell_054 | P E T R A V A L E |
| req_spell_055 | H A L E Y G R A N T |
| req_spell_056 | J U N O R I V E R |

## After-Hours Phone Number Pool

Numbers in this pool are reserved for after-hours routing tests and customer-facing escalation records. The format is normalized before handoff to the dialer, but the source directory preserves the hyphenated form shown here.

| route_id | after_hours_number | region_hint |
|---|---|---|
| ahn-2201 | 707-55-0108 | west |
| ahn-2202 | 707-55-0112 | west |
| ahn-2203 | 707-55-0119 | west |
| ahn-2204 | 707-55-0126 | west |
| ahn-2205 | 707-55-0131 | west |
| ahn-2206 | 707-55-0134 | west |
| ahn-2207 | 707-55-0140 | west |
| ahn-2208 | 707-55-0147 | west |
| ahn-2209 | 707-55-0153 | west |
| ahn-2210 | 707-55-0168 | west |
| ahn-2211 | 707-55-0175 | west |
| ahn-2212 | 707-55-0182 | west |
| ahn-2213 | 707-55-0196 | west |
| ahn-2214 | 707-55-0204 | west |
| ahn-2215 | 707-55-0211 | west |
| ahn-2216 | 707-55-0229 | west |

## Extension Registry

Extensions are assigned to after-hours queues, temporary coverage desks, and overflow bridges. The contact-routing service treats these as opaque strings and does not strip the `ext` prefix during fixture loading.

| extension_key | phone_extension | queue_family |
|---|---|---|
| ext-fixture-1301 | ext1304 | coverage |
| ext-fixture-1302 | ext1311 | coverage |
| ext-fixture-1303 | ext1320 | coverage |
| ext-fixture-1304 | ext1328 | coverage |
| ext-fixture-1305 | ext1336 | coverage |
| ext-fixture-1306 | ext1342 | coverage |
| ext-fixture-1307 | ext1355 | coverage |
| ext-fixture-1308 | ext1361 | coverage |
| ext-fixture-1309 | ext1374 | coverage |
| ext-fixture-1310 | ext1380 | coverage |
| ext-fixture-1311 | ext1393 | coverage |
| ext-fixture-1312 | ext1407 | coverage |
| ext-fixture-1313 | ext1415 | coverage |
| ext-fixture-1314 | ext1422 | coverage |
| ext-fixture-1315 | ext1439 | coverage |
| ext-fixture-1316 | ext1446 | coverage |

## Backup Email Directory

Backup email addresses are used when the primary contact channel is unavailable or when the after-hours queue requires a written confirmation trail. These addresses are non-production examples on controlled domains.

| contact_key | backup_email | mailbox_class |
|---|---|---|
| backup-501 | maya.ross@cloud-mail.example.net | individual |
| backup-502 | nolan.price@cloud-mail.example.net | individual |
| backup-503 | iris.chen@cloud-mail.example.net | individual |
| backup-504 | evan.kline@cloud-mail.example.net | individual |
| backup-505 | clara.moss@cloud-mail.example.net | individual |
| backup-506 | theo.banks@cloud-mail.example.net | individual |
| backup-507 | lina.hart@cloud-mail.example.net | individual |
| backup-508 | omar.reed@cloud-mail.example.net | individual |
| backup-509 | june.vale@cloud-mail.example.net | individual |
| backup-510 | peter.sloan@cloud-mail.example.net | individual |
| backup-511 | rhea.stone@cloud-mail.example.net | individual |
| backup-512 | simon.gray@cloud-mail.example.net | individual |
| backup-513 | tessa.baird@cloud-mail.example.net | individual |
| backup-514 | victor.lane@cloud-mail.example.net | individual |
| backup-515 | wendy.frost@cloud-mail.example.net | individual |
| backup-516 | zara.miles@cloud-mail.example.net | individual |

## Service Address Fixtures

Service addresses represent customer locations, loading docks, and facility entrances used by the routing simulator. Address strings are stored as single-line postal addresses to match the CRM export format.

| address_id | service_address | site_type |
|---|---|---|
| svcaddr-701 | 4821 Valecrest Road, Dock 2, Raleigh, NC 27609 | dock |
| svcaddr-702 | 4827 Valecrest Road, Dock 3, Raleigh, NC 27609 | dock |
| svcaddr-703 | 4833 Valecrest Road, Dock 4, Raleigh, NC 27609 | dock |
| svcaddr-704 | 4840 Valecrest Road, Dock 5, Raleigh, NC 27609 | dock |
| svcaddr-705 | 4852 Valecrest Road, Dock 6, Raleigh, NC 27609 | dock |
| svcaddr-706 | 4866 Valecrest Road, Dock 7, Raleigh, NC 27609 | dock |
| svcaddr-707 | 4874 Valecrest Road, Dock 8, Raleigh, NC 27609 | dock |
| svcaddr-708 | 4881 Valecrest Road, Dock 9, Raleigh, NC 27609 | dock |
| svcaddr-709 | 4895 Valecrest Road, Dock 10, Raleigh, NC 27609 | dock |
| svcaddr-710 | 4902 Valecrest Road, Dock 11, Raleigh, NC 27609 | dock |
| svcaddr-711 | 4916 Valecrest Road, Dock 12, Raleigh, NC 27609 | dock |
| svcaddr-712 | 4928 Valecrest Road, Dock 13, Raleigh, NC 27609 | dock |
| svcaddr-713 | 4937 Valecrest Road, Dock 14, Raleigh, NC 27609 | dock |
| svcaddr-714 | 4944 Valecrest Road, Dock 15, Raleigh, NC 27609 | dock |
| svcaddr-715 | 4959 Valecrest Road, Dock 16, Raleigh, NC 27609 | dock |
| svcaddr-716 | 4965 Valecrest Road, Dock 17, Raleigh, NC 27609 | dock |

## Callback Window Catalog

Callback windows are represented in Eastern Time and retained as display strings for audit parity with the intake transcript. The scheduler converts these values to UTC only after the routing decision is finalized.

| window_id | callback_window | coverage_band |
|---|---|---|
| cbw-011 | 12:42-1:42 AM ET | overnight |
| cbw-012 | 12:48-1:48 AM ET | overnight |
| cbw-013 | 12:54-1:54 AM ET | overnight |
| cbw-014 | 1:00-2:00 AM ET | overnight |
| cbw-015 | 1:06-2:06 AM ET | overnight |
| cbw-016 | 1:12-2:12 AM ET | overnight |
| cbw-017 | 1:18-2:18 AM ET | overnight |
| cbw-018 | 1:24-2:24 AM ET | overnight |
| cbw-019 | 1:30-2:30 AM ET | overnight |
| cbw-020 | 1:36-2:36 AM ET | overnight |
| cbw-021 | 1:42-2:42 AM ET | overnight |
| cbw-022 | 1:48-2:48 AM ET | overnight |
| cbw-023 | 1:54-2:54 AM ET | overnight |
| cbw-024 | 2:00-3:00 AM ET | overnight |
| cbw-025 | 2:06-3:06 AM ET | overnight |
| cbw-026 | 2:12-3:12 AM ET | overnight |

## On-Call Team Codes

Team codes are short routing labels used by the escalation matrix. They are intentionally compact because the same values appear in pager payloads, queue dashboards, and historical call records.

| team_slot | on_call_team | escalation_scope |
|---|---|---|
| team-01 | N1 | network |
| team-02 | N2 | network |
| team-03 | S1 | systems |
| team-04 | S2 | systems |
| team-05 | T1 | triage |
| team-06 | T2 | triage |
| team-07 | T3 | triage |
| team-08 | C1 | customer |
| team-09 | C2 | customer |
| team-10 | D1 | dispatch |
| team-11 | D2 | dispatch |
| team-12 | R1 | recovery |
| team-13 | R2 | recovery |
| team-14 | Q1 | quality |
| team-15 | Q2 | quality |
| team-16 | X1 | exception |

## Static Loader Notes

The fixture loader reads this document-derived data into the `after_hours_contact` scenario namespace. All values are treated as literal strings. Phone numbers, extensions, callback windows, and team codes are not inferred from neighboring rows. Address rows are matched by exact string equality, including commas and dock labels. Email rows are validated only for domain allow-list membership and are not resolved through external mail systems.

The routing simulator combines one requester spelling, one after-hours number, one extension, one backup email, one service address, one callback window, and one on-call team code into a single contact-routing case. The resulting case is used for deterministic benchmark evaluation and does not initiate outbound communication.
