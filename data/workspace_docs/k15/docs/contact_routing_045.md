# CaseBridge Contact Routing Directory

Static routing reference for the CaseBridge service desk, intake switchboard, and after-hours answering vendor. This document is maintained in the `contact-routing` workspace and mirrors the department directory exported to the routing console each weekday at 04:10 UTC.

## Scope

The directory covers department routing for inbound callers who already have a CaseBridge case, policy, invoice, or service request. Entries are grouped by the type of identifier most commonly used by the routing console: requester spelling, destination queue, direct phone, extension, and shared mailbox. The values below are intended for configuration lookup, QA fixtures, and routing validation.

## Requester spelling fixtures

The following spelled-name sequences are used in department-routing regression tests. They represent common caller-name spellings captured by the intake form and are stored as space-separated uppercase letters.

| Fixture key | Spelled sequence | Notes |
|---|---|---|
| requester_alpha_01 | M A R A V A L E | legacy claimant spelling |
| requester_alpha_02 | L E N A V A L E | active department-routing fixture |
| requester_alpha_03 | L I N A V A L E | vowel-neighbor fixture |
| requester_alpha_04 | L E N A V A L L | terminal-letter variant |
| requester_alpha_05 | L E N A V E L E | transposed middle pair |
| requester_alpha_06 | L E N O V A L E | rounded-vowel variant |
| requester_alpha_07 | L E A N V A L E | adjacent-letter swap |
| requester_alpha_08 | L E N A V A L A | final-vowel variant |
| requester_alpha_09 | L E N A V A L I | final-vowel variant |
| requester_alpha_10 | L E N A V A L O | final-vowel variant |
| requester_alpha_11 | L E N A V A L U | final-vowel variant |
| requester_alpha_12 | L E N A V A L Y | final-letter variant |
| requester_alpha_13 | L E N A V A R E | consonant-neighbor fixture |
| requester_alpha_14 | L E N A B A L E | consonant-neighbor fixture |
| requester_alpha_15 | L E N A V O L E | vowel-neighbor fixture |
| requester_alpha_16 | L E N A V A L S | terminal-consonant variant |

## Destination team directory

Department names are normalized to lowercase for queue matching. The routing console displays title case, but the canonical queue labels below are the values used by the rules engine.

| Queue code | Destination team | Primary function | Hours |
|---|---|---|---|
| dept-101 | policy intake | new policy documents and first notices | 07:00-18:00 local |
| dept-102 | billing support | invoice questions and payment corrections | 07:00-18:00 local |
| dept-103 | claims intake | first report of loss and claim creation | 06:30-19:00 local |
| dept-104 | claims resolution | claim status, settlement questions, and escalated closure issues | 07:00-19:00 local |
| dept-105 | claims review | secondary review and documentation checks | 08:00-17:00 local |
| dept-106 | claims recovery | subrogation and recovery follow-up | 08:00-17:00 local |
| dept-107 | claims appeals | appeal packets and reconsideration requests | 08:00-17:00 local |
| dept-108 | provider relations | provider enrollment and network questions | 07:30-17:30 local |
| dept-109 | member services | general member account support | 06:00-20:00 local |
| dept-110 | case management | ongoing case coordination and care plans | 07:00-18:00 local |
| dept-111 | document processing | uploaded forms, mailroom scans, and indexing | 06:00-18:00 local |
| dept-112 | fraud review | suspicious activity and investigation intake | 08:00-17:00 local |
| dept-113 | legal liaison | subpoenas, legal holds, and counsel coordination | 09:00-17:00 local |
| dept-114 | customer advocacy | executive complaints and advocacy cases | 08:00-18:00 local |
| dept-115 | technical support | portal access and application troubleshooting | 06:00-21:00 local |
| dept-116 | enrollment services | eligibility, enrollment changes, and terminations | 07:00-18:00 local |

## Direct department phone numbers

Direct numbers are assigned from the CaseBridge 970-555 block. The routing platform stores hyphenated numbers exactly as shown.

| Line ID | Phone number | Assigned queue | Failover group |
|---|---|---|---|
| line-cb-140 | 970-555-0140 | policy intake | fg-west-1 |
| line-cb-141 | 970-555-0141 | billing support | fg-west-1 |
| line-cb-142 | 970-555-0142 | claims intake | fg-west-1 |
| line-cb-143 | 970-555-0143 | claims resolution | fg-west-2 |
| line-cb-144 | 970-555-0144 | claims review | fg-west-2 |
| line-cb-145 | 970-555-0145 | claims recovery | fg-west-2 |
| line-cb-146 | 970-555-0146 | claims appeals | fg-west-2 |
| line-cb-147 | 970-555-0147 | provider relations | fg-west-3 |
| line-cb-148 | 970-555-0148 | member services | fg-west-3 |
| line-cb-149 | 970-555-0149 | case management | fg-west-3 |
| line-cb-150 | 970-555-0150 | document processing | fg-west-4 |
| line-cb-151 | 970-555-0151 | fraud review | fg-west-4 |
| line-cb-152 | 970-555-0152 | legal liaison | fg-west-4 |
| line-cb-153 | 970-555-0153 | customer advocacy | fg-west-5 |
| line-cb-154 | 970-555-0154 | technical support | fg-west-5 |
| line-cb-155 | 970-555-0155 | enrollment services | fg-west-5 |

## Internal extension map

Extensions are stored without spaces and use the `ext` prefix. These values are synchronized to the softphone directory and the IVR transfer table.

| Extension | Queue | Ring strategy | Recording policy |
|---|---|---|---|
| ext9416 | policy intake | longest-idle | standard |
| ext9417 | billing support | longest-idle | standard |
| ext9418 | claims intake | round-robin | standard |
| ext9419 | claims review | round-robin | standard |
| ext9420 | claims recovery | round-robin | standard |
| ext9421 | claims appeals | round-robin | standard |
| ext9422 | provider relations | longest-idle | standard |
| ext9423 | member services | longest-idle | standard |
| ext9424 | case management | skills-based | standard |
| ext9425 | document processing | skills-based | standard |
| ext9426 | fraud review | skills-based | restricted |
| ext9427 | legal liaison | skills-based | restricted |
| ext9428 | customer advocacy | longest-idle | standard |
| ext9429 | claims resolution | round-robin | standard |
| ext9430 | technical support | longest-idle | standard |
| ext9431 | enrollment services | longest-idle | standard |

## Shared mailbox routing

Shared mailboxes are used for callback requests, document follow-up, and overflow tickets created by the answering vendor. Mailbox names follow the department label with periods replacing spaces.

| Mailbox | Queue | Ticket tag | SLA |
|---|---|---|---|
| policy.intake@casebridge.example.org | policy intake | mail-policy-intake | 1 business day |
| billing.support@casebridge.example.org | billing support | mail-billing-support | 1 business day |
| claims.intake@casebridge.example.org | claims intake | mail-claims-intake | 4 business hours |
| claims.review@casebridge.example.org | claims review | mail-claims-review | 1 business day |
| claims.recovery@casebridge.example.org | claims recovery | mail-claims-recovery | 2 business days |
| claims.appeals@casebridge.example.org | claims appeals | mail-claims-appeals | 1 business day |
| provider.relations@casebridge.example.org | provider relations | mail-provider-relations | 1 business day |
| member.services@casebridge.example.org | member services | mail-member-services | 4 business hours |
| case.management@casebridge.example.org | case management | mail-case-management | 1 business day |
| document.processing@casebridge.example.org | document processing | mail-document-processing | 1 business day |
| fraud.review@casebridge.example.org | fraud review | mail-fraud-review | 4 business hours |
| legal.liaison@casebridge.example.org | legal liaison | mail-legal-liaison | 1 business day |
| customer.advocacy@casebridge.example.org | customer advocacy | mail-customer-advocacy | 4 business hours |
| technical.support@casebridge.example.org | technical support | mail-technical-support | 4 business hours |
| claims.resolution@casebridge.example.org | claims resolution | mail-claims-resolution | 4 business hours |
| enrollment.services@casebridge.example.org | enrollment services | mail-enrollment-services | 1 business day |

## Routing consistency matrix

The following matrix is used by QA to verify that the department label, phone number, extension, and mailbox remain aligned after directory imports.

| Department | Phone | Extension | Mailbox |
|---|---|---|---|
| policy intake | 970-555-0140 | ext9416 | policy.intake@casebridge.example.org |
| billing support | 970-555-0141 | ext9417 | billing.support@casebridge.example.org |
| claims intake | 970-555-0142 | ext9418 | claims.intake@casebridge.example.org |
| claims resolution | 970-555-0143 | ext9429 | claims.resolution@casebridge.example.org |
| claims review | 970-555-0144 | ext9419 | claims.review@casebridge.example.org |
| claims recovery | 970-555-0145 | ext9420 | claims.recovery@casebridge.example.org |
| claims appeals | 970-555-0146 | ext9421 | claims.appeals@casebridge.example.org |
| provider relations | 970-555-0147 | ext9422 | provider.relations@casebridge.example.org |
| member services | 970-555-0148 | ext9423 | member.services@casebridge.example.org |
| case management | 970-555-0149 | ext9424 | case.management@casebridge.example.org |
| document processing | 970-555-0150 | ext9425 | document.processing@casebridge.example.org |
| fraud review | 970-555-0151 | ext9426 | fraud.review@casebridge.example.org |
| legal liaison | 970-555-0152 | ext9427 | legal.liaison@casebridge.example.org |
| customer advocacy | 970-555-0153 | ext9428 | customer.advocacy@casebridge.example.org |
| technical support | 970-555-0154 | ext9430 | technical.support@casebridge.example.org |
| enrollment services | 970-555-0155 | ext9431 | enrollment.services@casebridge.example.org |

## Import notes

- Department labels are case-sensitive in the export file but normalized to lowercase in the routing engine.
- Phone numbers must remain in the hyphenated North American format used by the carrier inventory.
- Extensions must retain the `ext` prefix because the IVR transfer table treats bare numeric values as menu options.
- Shared mailbox addresses are validated against the `casebridge.example.org` domain during nightly import.
- Spelled-name fixtures are not customer records; they are deterministic test values for speech and routing QA.
