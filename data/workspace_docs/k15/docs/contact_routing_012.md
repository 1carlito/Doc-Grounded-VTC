# Contact Routing After-Hours Directory

This repository snapshot documents static routing references used by the contact-routing service for after-hours escalation, callback windows, and backup contact records. The entries below are maintained as operational directory data and are mirrored into the routing console during nightly sync. Names, numbers, extensions, addresses, and team codes are listed in normalized form for deterministic matching by the routing rules engine.

## Requester Name Spelling Registry

The spelling registry stores letter-by-letter requester identifiers for cases where the contact center transcript or intake form requires a canonical spelling. Each sequence is stored with spaces between letters and is treated as a literal value by the matcher.

| Registry key | Spelled sequence | Notes |
|---|---|---|
| req-spell-041 | M A R I A L O P E Z | Standard requester spelling |
| req-spell-042 | T A R A B E L L | Standard requester spelling |
| req-spell-043 | Y A R A B B A S | Standard requester spelling |
| req-spell-044 | N A R A A B B A S | Standard requester spelling |
| req-spell-045 | Y A R A A B A S | Standard requester spelling |
| req-spell-046 | S A R A B A S S | Standard requester spelling |
| req-spell-047 | Y A R I B B A S | Standard requester spelling |
| req-spell-048 | L A R A B B A S | Standard requester spelling |
| req-spell-049 | Y A R A B A S | Standard requester spelling |
| req-spell-050 | Y A R A B B E S | Standard requester spelling |
| req-spell-051 | Y A R A B B A Z | Standard requester spelling |
| req-spell-052 | Y A R A B B A R | Standard requester spelling |
| req-spell-053 | Y A R A B B I S | Standard requester spelling |
| req-spell-054 | Y A R A B B A H | Standard requester spelling |
| req-spell-055 | Y A R A B B A N | Standard requester spelling |
| req-spell-056 | Y A R A B B A T | Standard requester spelling |

## After-Hours Phone Number Pool

The following phone numbers are assigned to after-hours contact routes. Numbers are formatted with hyphens and are stored as dialable North American numbers in the routing database. Adjacent entries may belong to the same carrier block but can map to different queues.

| Route ID | Phone number | Route purpose |
|---|---|---|
| ah-phone-210 | 813-555-0101 | Tampa after-hours overflow |
| ah-phone-211 | 813-555-0102 | Tampa after-hours overflow |
| ah-phone-212 | 813-555-0103 | Tampa after-hours overflow |
| ah-phone-213 | 813-555-0104 | Tampa after-hours overflow |
| ah-phone-214 | 813-555-0105 | Tampa after-hours overflow |
| ah-phone-215 | 813-555-0106 | Tampa after-hours overflow |
| ah-phone-216 | 813-555-0107 | Tampa after-hours overflow |
| ah-phone-217 | 813-555-0108 | Tampa after-hours overflow |
| ah-phone-218 | 813-555-0109 | Tampa after-hours overflow |
| ah-phone-219 | 813-555-0110 | Tampa after-hours overflow |
| ah-phone-220 | 813-555-0111 | Tampa after-hours overflow |
| ah-phone-221 | 813-555-0112 | Tampa after-hours overflow |
| ah-phone-222 | 813-555-0113 | Tampa after-hours overflow |
| ah-phone-223 | 813-555-0114 | Tampa after-hours overflow |
| ah-phone-224 | 813-555-0115 | Tampa after-hours overflow |
| ah-phone-225 | 813-555-0116 | Tampa after-hours overflow |

## Extension Assignment Table

Extensions are provisioned in the PBX directory and referenced by the contact-routing service as compact identifiers. The `ext` prefix is part of the stored value and is not stripped during matching.

| PBX slot | Extension | Queue label |
|---|---|---|
| pbx-3894 | ext3894 | After-hours callback desk |
| pbx-3895 | ext3895 | After-hours callback desk |
| pbx-3896 | ext3896 | After-hours callback desk |
| pbx-3897 | ext3897 | After-hours callback desk |
| pbx-3898 | ext3898 | After-hours callback desk |
| pbx-3899 | ext3899 | After-hours callback desk |
| pbx-3900 | ext3900 | After-hours callback desk |
| pbx-3901 | ext3901 | After-hours callback desk |
| pbx-3902 | ext3902 | After-hours callback desk |
| pbx-3903 | ext3903 | After-hours callback desk |
| pbx-3904 | ext3904 | After-hours callback desk |
| pbx-3905 | ext3905 | After-hours callback desk |
| pbx-3906 | ext3906 | After-hours callback desk |
| pbx-3907 | ext3907 | After-hours callback desk |
| pbx-3908 | ext3908 | After-hours callback desk |
| pbx-3909 | ext3909 | After-hours callback desk |

## Backup Email Aliases

Backup email aliases are used when the primary callback path is unavailable or when a written confirmation is required. All aliases below are hosted on the same mail domain and are synchronized into the notification service.

| Alias ID | Email address | Mailbox group |
|---|---|---|
| mail-ah-301 | afterhours-yas@mail.besimple.ai | After-hours backup |
| mail-ah-302 | afterhours-yara@mail.besimple.ai | After-hours backup |
| mail-ah-303 | afterhours-yar@mail.besimple.ai | After-hours backup |
| mail-ah-304 | afterhours-yarb@mail.besimple.ai | After-hours backup |
| mail-ah-305 | afterhours-yabbas@mail.besimple.ai | After-hours backup |
| mail-ah-306 | afterhours-yarabbas@mail.besimple.ai | After-hours backup |
| mail-ah-307 | afterhours-yaraabbas@mail.besimple.ai | After-hours backup |
| mail-ah-308 | afterhours-yar-abbas@mail.besimple.ai | After-hours backup |
| mail-ah-309 | afterhours-yara-b@mail.besimple.ai | After-hours backup |
| mail-ah-310 | afterhours-yar.b@mail.besimple.ai | After-hours backup |
| mail-ah-311 | afterhours-yar.ab@mail.besimple.ai | After-hours backup |
| mail-ah-312 | afterhours-yar.abas@mail.besimple.ai | After-hours backup |
| mail-ah-313 | afterhours-yarabb@mail.besimple.ai | After-hours backup |
| mail-ah-314 | afterhours-yarabas@mail.besimple.ai | After-hours backup |
| mail-ah-315 | afterhours-yarabbaz@mail.besimple.ai | After-hours backup |
| mail-ah-316 | afterhours-yarabbas2@mail.besimple.ai | After-hours backup |

## Service Address Directory

Service addresses are normalized for dispatch and callback verification. Building names, suite markers, and postal codes are retained exactly as entered in the directory source.

| Address ID | Postal address | Region |
|---|---|---|
| addr-bldr-501 | 2061 Fairholt Parkway, Building A, Boulder, CO 80302 | Boulder service area |
| addr-bldr-502 | 2063 Fairholt Parkway, Building A, Boulder, CO 80302 | Boulder service area |
| addr-bldr-503 | 2065 Fairholt Parkway, Building B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-504 | 2067 Fairholt Parkway, Building B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-505 | 2069 Fairholt Parkway, Building C, Boulder, CO 80302 | Boulder service area |
| addr-bldr-506 | 2065 Fairhold Parkway, Building B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-507 | 2065 Fairholt Park Way, Building B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-508 | 2065 Fairholt Parkway, Building A, Boulder, CO 80302 | Boulder service area |
| addr-bldr-509 | 2065 Fairholt Parkway, Building C, Boulder, CO 80302 | Boulder service area |
| addr-bldr-510 | 2065 Fairholt Parkway, Suite B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-511 | 2065 Fairholt Parkway, Building B, Boulder, CO 80301 | Boulder service area |
| addr-bldr-512 | 2065 Fairholt Parkway, Building B, Boulder, CO 80303 | Boulder service area |
| addr-bldr-513 | 2065 Fairholt Drive, Building B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-514 | 2065 Fairholt Parkway, Building B, Broomfield, CO 80020 | Boulder service area |
| addr-bldr-515 | 2065 Fairview Parkway, Building B, Boulder, CO 80302 | Boulder service area |
| addr-bldr-516 | 2065 Fairholt Parkway, Building D, Boulder, CO 80302 | Boulder service area |

## Callback Window Catalog

Callback windows are stored as local-time ranges with a trailing time-zone abbreviation. The routing engine compares these strings against the schedule calendar after converting the queue locale.

| Window ID | Callback window | Calendar bucket |
|---|---|---|
| cbwin-061 | 6:00-6:25 AM CT | Early morning |
| cbwin-062 | 6:15-6:40 AM CT | Early morning |
| cbwin-063 | 6:30-6:55 AM CT | Early morning |
| cbwin-064 | 6:45-7:10 AM CT | Early morning |
| cbwin-065 | 7:00-7:25 AM CT | Early morning |
| cbwin-066 | 7:15-7:40 AM CT | Early morning |
| cbwin-067 | 7:30-7:55 AM CT | Early morning |
| cbwin-068 | 6:45-7:10 AM ET | Early morning |
| cbwin-069 | 6:45-7:10 AM MT | Early morning |
| cbwin-070 | 6:45-7:10 AM PT | Early morning |
| cbwin-071 | 6:40-7:05 AM CT | Early morning |
| cbwin-072 | 6:50-7:15 AM CT | Early morning |
| cbwin-073 | 6:45-7:15 AM CT | Early morning |
| cbwin-074 | 6:35-7:00 AM CT | Early morning |
| cbwin-075 | 6:55-7:20 AM CT | Early morning |
| cbwin-076 | 5:45-6:10 AM CT | Early morning |

## On-Call Team Codes

Team codes are short uppercase identifiers used by the escalation router. These values are stored as acronyms and are matched exactly against the on-call roster feed.

| Team slot | Team code | Escalation lane |
|---|---|---|
| team-001 | SOC | Security operations |
| team-002 | NOC | Network operations |
| team-003 | SRE | Reliability operations |
| team-004 | DBA | Database operations |
| team-005 | IAM | Identity operations |
| team-006 | EOC | Executive operations |
| team-007 | TAC | Technical assistance |
| team-008 | CRC | Customer response |
| team-009 | DRT | Dispatch response |
| team-010 | MOC | Monitoring operations |
| team-011 | ROC | Regional operations |
| team-012 | CSM | Customer success |
| team-013 | TSE | Technical support engineering |
| team-014 | L2S | Level two support |
| team-015 | OPS | General operations |
| team-016 | NET | Network engineering |

## Static Routing Notes

The after-hours contact route uses the requester spelling registry for disambiguation, then evaluates phone number, extension, backup email, service address, callback window, and on-call team code as independent fields. Directory sync preserves literal punctuation in phone numbers, email aliases, and postal addresses. Time windows are not expanded into separate start and end fields in this reference file.

The production router consumes this document through the directory export pipeline and stores each table as a separate lookup collection. Duplicate-looking entries are intentional because the benchmark data includes near-neighbor values for validation of exact matching behavior.
