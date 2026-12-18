# Contact Routing After-Hours Directory

Static reference for the contact-routing workspace used by support operations, facilities dispatch, and incident handoff coordinators. Entries in this document are maintained as directory data and routing metadata for after-hours contact scenarios. The values below are not scripts; they are canonical workspace records used by routing tests, escalation fixtures, and directory validation jobs.

## Requester Name Spelling Fixtures

The following spelled-name sequences are stored as normalized letter groups for requester identity matching. Each sequence is represented with single spaces between letters and no punctuation.

| Directory key | Spelled sequence | Notes |
|---|---|---|
| req-spell-041 | M A R I S O L | common requester fixture |
| req-spell-042 | T E V A N N A | common requester fixture |
| req-spell-043 | K E I C A D E | common requester fixture |
| req-spell-044 | L O R E N Z A | common requester fixture |
| req-spell-045 | D A R I E L L | common requester fixture |
| req-spell-046 | S E L I N A R | common requester fixture |
| req-spell-047 | B R E N T O N | common requester fixture |
| req-spell-048 | A N I K A H | common requester fixture |
| req-spell-049 | C A L D E R | common requester fixture |
| req-spell-050 | N O E L I A | common requester fixture |
| req-spell-051 | V I V E K A | common requester fixture |
| req-spell-052 | R O M E L L | common requester fixture |
| req-spell-053 | J A S M I N E | common requester fixture |
| req-spell-054 | E L I A N A | common requester fixture |
| req-spell-055 | P A X T O N | common requester fixture |
| req-spell-056 | H A L I M A | common requester fixture |

## After-Hours Phone Numbers

Numbers in this table are reserved for routing simulations and operational directory records. Formatting uses North American hyphenated notation.

| Route ID | Phone number | Queue label |
|---|---|---|
| ah-phone-201 | 520-555-0108 | facilities overflow |
| ah-phone-202 | 520-555-0112 | tenant services |
| ah-phone-203 | 520-555-0119 | security desk |
| ah-phone-204 | 520-555-0124 | maintenance bridge |
| ah-phone-205 | 520-555-0131 | dispatch backup |
| ah-phone-206 | 520-555-0137 | vendor relay |
| ah-phone-207 | 520-555-0140 | after-hours primary |
| ah-phone-208 | 520-555-0146 | after-hours secondary |
| ah-phone-209 | 520-555-0153 | property manager |
| ah-phone-210 | 520-555-0161 | emergency intake |
| ah-phone-211 | 520-555-0168 | regional support |
| ah-phone-212 | 520-555-0175 | night supervisor |
| ah-phone-213 | 520-555-0182 | access control |
| ah-phone-214 | 520-555-0189 | service coordinator |
| ah-phone-215 | 520-555-0194 | escalation desk |
| ah-phone-216 | 520-555-0198 | audit callback |

## After-Hours Extensions

Extensions are stored without separators and use the `ext` prefix. These values are consumed by IVR mapping tests and directory export checks.

| Extension key | Extension | Assignment |
|---|---|---|
| ah-ext-601 | ext6402 | lobby relay |
| ah-ext-602 | ext6411 | maintenance intake |
| ah-ext-603 | ext6418 | security intake |
| ah-ext-604 | ext6424 | vendor desk |
| ah-ext-605 | ext6433 | facilities lead |
| ah-ext-606 | ext6441 | dispatch queue |
| ah-ext-607 | ext6448 | property support |
| ah-ext-608 | ext6455 | regional backup |
| ah-ext-609 | ext6460 | after-hours route |
| ah-ext-610 | ext6467 | incident bridge |
| ah-ext-611 | ext6474 | access control |
| ah-ext-612 | ext6482 | tenant services |
| ah-ext-613 | ext6489 | night supervisor |
| ah-ext-614 | ext6493 | escalation desk |
| ah-ext-615 | ext6497 | audit callback |
| ah-ext-616 | ext6504 | overflow queue |

## Backup Email Directory

Backup email addresses use the `inbox-route.example.net` domain for routing fixtures. Local parts follow the first-name dot last-name convention.

| Contact key | Email address | Use case |
|---|---|---|
| backup-mail-301 | nolan.reed@inbox-route.example.net | backup contact |
| backup-mail-302 | amira.cho@inbox-route.example.net | backup contact |
| backup-mail-303 | devin.moss@inbox-route.example.net | backup contact |
| backup-mail-304 | reva.park@inbox-route.example.net | backup contact |
| backup-mail-305 | lena.ortiz@inbox-route.example.net | backup contact |
| backup-mail-306 | marcus.hale@inbox-route.example.net | backup contact |
| backup-mail-307 | priya.sen@inbox-route.example.net | backup contact |
| backup-mail-308 | eliot.vance@inbox-route.example.net | backup contact |
| backup-mail-309 | tessa.brooks@inbox-route.example.net | backup contact |
| backup-mail-310 | omar.kline@inbox-route.example.net | backup contact |
| backup-mail-311 | june.marlow@inbox-route.example.net | backup contact |
| backup-mail-312 | caleb.frost@inbox-route.example.net | backup contact |
| backup-mail-313 | mina.ellis@inbox-route.example.net | backup contact |
| backup-mail-314 | rafael.quinn@inbox-route.example.net | backup contact |
| backup-mail-315 | sonia.patel@inbox-route.example.net | backup contact |
| backup-mail-316 | harper.lane@inbox-route.example.net | backup contact |

## Service Address Registry

Service addresses are normalized as single-line postal records. Suite numbers are retained because routing outcomes may differ by tenant space.

| Address key | Postal address | Region |
|---|---|---|
| svc-addr-701 | 5489 Briar Parkway, Suite 101, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-702 | 5496 Briar Parkway, Suite 104, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-703 | 5502 Briar Parkway, Suite 109, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-704 | 5510 Briar Parkway, Suite 113, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-705 | 5518 Briar Parkway, Suite 119, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-706 | 5525 Briar Parkway, Suite 127, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-707 | 5531 Briar Parkway, Suite 132, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-708 | 5538 Briar Parkway, Suite 138, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-709 | 5544 Briar Parkway, Suite 141, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-710 | 5551 Briar Parkway, Suite 146, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-711 | 5559 Briar Parkway, Suite 152, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-712 | 5566 Briar Parkway, Suite 158, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-713 | 5572 Briar Parkway, Suite 163, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-714 | 5580 Briar Parkway, Suite 169, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-715 | 5587 Briar Parkway, Suite 174, Brooklyn, NY 11215 | Brooklyn South |
| svc-addr-716 | 5594 Briar Parkway, Suite 181, Brooklyn, NY 11215 | Brooklyn South |

## Callback Window Fixtures

Callback windows are stored in Pacific Time and use a compact range format. These fixtures support parsing of after-hours availability windows.

| Window key | Callback window | Coverage note |
|---|---|---|
| cb-win-801 | 3:05-4:05 PM PT | evening callback |
| cb-win-802 | 3:18-4:18 PM PT | evening callback |
| cb-win-803 | 3:32-4:32 PM PT | evening callback |
| cb-win-804 | 3:47-4:47 PM PT | evening callback |
| cb-win-805 | 4:02-5:02 PM PT | evening callback |
| cb-win-806 | 4:14-5:14 PM PT | evening callback |
| cb-win-807 | 4:21-5:21 PM PT | evening callback |
| cb-win-808 | 4:36-5:36 PM PT | evening callback |
| cb-win-809 | 4:49-5:49 PM PT | evening callback |
| cb-win-810 | 5:03-6:03 PM PT | evening callback |
| cb-win-811 | 5:17-6:17 PM PT | evening callback |
| cb-win-812 | 5:28-6:28 PM PT | evening callback |
| cb-win-813 | 5:42-6:42 PM PT | evening callback |
| cb-win-814 | 5:56-6:56 PM PT | evening callback |
| cb-win-815 | 6:09-7:09 PM PT | evening callback |
| cb-win-816 | 6:24-7:24 PM PT | evening callback |

## On-Call Team Codes

Team codes are short uppercase initialisms used by the routing engine and escalation dashboards. Codes are intentionally terse to match legacy queue labels.

| Team key | Code | Description |
|---|---|---|
| team-901 | FS | facilities support |
| team-902 | SD | security desk |
| team-903 | MT | maintenance triage |
| team-904 | AC | access control |
| team-905 | PM | property management |
| team-906 | TS | tenant services |
| team-907 | IR | incident response |
| team-908 | NS | night supervision |
| team-909 | VD | vendor dispatch |
| team-910 | RC | regional coordination |
| team-911 | EO | emergency operations |
| team-912 | QA | quality audit |
| team-913 | CX | customer experience |
| team-914 | IT | infrastructure technology |
| team-915 | HR | handoff review |
| team-916 | LC | logistics coordination |

## Validation Notes

Directory exports preserve exact casing, punctuation, and spacing for all values in the tables above. Phone numbers remain hyphenated, extensions retain the `ext` prefix, email addresses remain lowercase, and postal addresses retain comma placement. Callback windows are interpreted as Pacific Time when the `PT` suffix is present. Team codes are matched as complete tokens rather than substrings of longer labels.
