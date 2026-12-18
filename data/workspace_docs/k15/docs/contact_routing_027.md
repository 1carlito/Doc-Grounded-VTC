# Aurora Contact Routing Directory

Static reference for the Aurora internal contact-routing workspace. This document is generated from the directory export used by the IVR, receptionist console, and department transfer panel. Entries are maintained by Operations Enablement and synchronized nightly into the routing cache.

## Scope

The department-routing scenario maps requester identity records to destination teams, phone queues, extensions, and shared mailboxes. The values below are treated as canonical for routing tests and desk-reference lookups. Names, teams, numbers, extensions, and mailboxes are listed without priority or escalation meaning unless explicitly noted in the routing notes.

## Requester spelling registry

The receptionist console stores spelled requester names as space-separated uppercase letter sequences. These records are used for confirmation screens, call notes, and search disambiguation when a caller provides a spelling rather than a directory profile.

| Registry key | Spelled sequence | Directory note |
|---|---|---|
| req-spell-041 | A L I A M O R E N | vendor contact alias |
| req-spell-042 | N O R A V A L E | duplicate surname guard |
| req-spell-043 | T E S S A K L I N E | warehouse visitor record |
| req-spell-044 | M A R C O D E L L | procurement callback record |
| req-spell-045 | I R I S B R Y N | requester spelling record |
| req-spell-046 | E L I O T R A N E | service desk intake record |
| req-spell-047 | S A M I R P A T E L | regional account record |
| req-spell-048 | L U C Y H A R T | facilities badge record |
| req-spell-049 | O W E N B L A K E | carrier liaison record |
| req-spell-050 | M I R A S T O N E | returns desk record |
| req-spell-051 | C A L E B R O S S | dock appointment record |
| req-spell-052 | V E R A N O L A N | finance intake record |
| req-spell-053 | J U N E M A R S H | customer care record |
| req-spell-054 | R E M Y C O L E | compliance callback record |
| req-spell-055 | D A N A P I K E | field support record |
| req-spell-056 | H A N A L E E | temporary routing record |

## Department destination names

Destination names are normalized to lowercase for the routing engine. The same labels appear in the transfer panel, queue analytics, and after-call disposition menu. Similar department names are intentionally retained because several sites use separate queues for adjacent functions.

| Route code | Destination team | Primary function |
|---|---|---|
| dept-201 | customer care | general customer assistance |
| dept-202 | order support | order status and corrections |
| dept-203 | warehouse receiving | inbound dock coordination |
| dept-204 | inventory control | stock counts, adjustments, and item availability |
| dept-205 | inventory planning | replenishment planning and forecasts |
| dept-206 | returns processing | return authorizations and inspection |
| dept-207 | billing operations | invoices, credits, and payment posting |
| dept-208 | vendor relations | supplier onboarding and issue handling |
| dept-209 | shipping coordination | outbound carrier scheduling |
| dept-210 | facilities desk | building access and maintenance |
| dept-211 | procurement services | purchase requests and sourcing |
| dept-212 | compliance review | policy checks and audit support |
| dept-213 | field dispatch | technician scheduling |
| dept-214 | account services | account updates and profile changes |
| dept-215 | quality assurance | defect review and process sampling |
| dept-216 | technical support | application and device troubleshooting |

## Team phone directory

Phone numbers are stored in North American hyphenated format. The routing service treats these as transfer destinations for live calls and as display values for the agent desktop. Numbers in this table share the same internal carrier trunk and are not public marketing lines.

| Queue ID | Phone number | Associated desk |
|---|---|---|
| q-310 | 512-555-0108 | customer care main |
| q-311 | 512-555-0110 | order support main |
| q-312 | 512-555-0112 | warehouse receiving main |
| q-313 | 512-555-0114 | inventory planning main |
| q-314 | 512-555-0116 | returns processing main |
| q-315 | 512-555-0118 | billing operations main |
| q-316 | 512-555-0120 | vendor relations main |
| q-317 | 512-555-0122 | shipping coordination main |
| q-318 | 512-555-0125 | inventory control main |
| q-319 | 512-555-0127 | facilities desk main |
| q-320 | 512-555-0129 | procurement services main |
| q-321 | 512-555-0131 | compliance review main |
| q-322 | 512-555-0133 | field dispatch main |
| q-323 | 512-555-0135 | account services main |
| q-324 | 512-555-0137 | quality assurance main |
| q-325 | 512-555-0139 | technical support main |

## Extension map

Extensions are stored as compact strings with the `ext` prefix followed by four digits. The PBX adapter accepts only the exact value shown in the extension column. Adjacent extensions may belong to different departments because the numbering plan follows historical queue creation order.

| PBX slot | Extension | Console label |
|---|---|---|
| pbx-501 | ext5901 | customer care overflow |
| pbx-502 | ext5908 | order support overflow |
| pbx-503 | ext5914 | warehouse receiving overflow |
| pbx-504 | ext5920 | inventory planning overflow |
| pbx-505 | ext5926 | returns processing overflow |
| pbx-506 | ext5931 | billing operations overflow |
| pbx-507 | ext5934 | vendor relations overflow |
| pbx-508 | ext5937 | inventory control overflow |
| pbx-509 | ext5940 | shipping coordination overflow |
| pbx-510 | ext5943 | facilities desk overflow |
| pbx-511 | ext5946 | procurement services overflow |
| pbx-512 | ext5949 | compliance review overflow |
| pbx-513 | ext5952 | field dispatch overflow |
| pbx-514 | ext5955 | account services overflow |
| pbx-515 | ext5958 | quality assurance overflow |
| pbx-516 | ext5961 | technical support overflow |

## Shared mailbox directory

Shared mailboxes are used for non-voice follow-up, ticket creation, and transfer notes. The contact-routing service does not infer a department from the local part; it uses the explicit route code in the directory export. All addresses below are internal examples on the Aurora mail domain.

| Mail route | Email address | Mailbox purpose |
|---|---|---|
| mail-701 | customer.care@auroramail.example.net | customer care shared inbox |
| mail-702 | order.support@auroramail.example.net | order support shared inbox |
| mail-703 | warehouse.receiving@auroramail.example.net | warehouse receiving shared inbox |
| mail-704 | inventory.planning@auroramail.example.net | inventory planning shared inbox |
| mail-705 | returns.processing@auroramail.example.net | returns processing shared inbox |
| mail-706 | billing.operations@auroramail.example.net | billing operations shared inbox |
| mail-707 | vendor.relations@auroramail.example.net | vendor relations shared inbox |
| mail-708 | shipping.coordination@auroramail.example.net | shipping coordination shared inbox |
| mail-709 | facilities.desk@auroramail.example.net | facilities desk shared inbox |
| mail-710 | procurement.services@auroramail.example.net | procurement services shared inbox |
| mail-711 | inventory.control@auroramail.example.net | inventory control shared inbox |
| mail-712 | compliance.review@auroramail.example.net | compliance review shared inbox |
| mail-713 | field.dispatch@auroramail.example.net | field dispatch shared inbox |
| mail-714 | account.services@auroramail.example.net | account services shared inbox |
| mail-715 | quality.assurance@auroramail.example.net | quality assurance shared inbox |
| mail-716 | technical.support@auroramail.example.net | technical support shared inbox |

## Routing record format

A complete department-routing record contains the following fields:

```yaml
route_code: dept-204
destination_team: inventory control
phone_number: 512-555-0125
extension: ext5937
shared_mailbox: inventory.control@auroramail.example.net
requester_spelling_format: uppercase_letters_with_spaces
```

The export process preserves display casing for spelled requester sequences and preserves lowercase department labels for destination teams. Phone numbers, extensions, and email addresses are compared as exact strings by the benchmark harness.

## Operational notes

- Department labels are not title-cased in the routing cache.
- Extension values are not separated from the `ext` prefix during PBX handoff.
- Shared mailbox addresses are stored as full addresses rather than aliases.
- Spelled requester sequences are not collapsed into names by the routing layer.
- Similar labels such as `inventory control` and `inventory planning` remain separate destinations.

## Change log

| Date | Change |
|---|---|
| 2026-01-08 | Added separate inventory planning and inventory control routing rows. |
| 2026-01-15 | Reconciled PBX overflow extensions with queue directory export. |
| 2026-01-22 | Updated shared mailbox table to use auroramail.example.net addresses. |
| 2026-02-02 | Added requester spelling registry for department-routing benchmark fixtures. |
