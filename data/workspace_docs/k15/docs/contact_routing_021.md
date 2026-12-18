# Contact Routing Directory

Static reference for the Besimple operations contact-routing workspace. This document is maintained by Workforce Systems and is used by IVR configuration, receptionist consoles, and internal escalation tooling. Entries are grouped by routing domain and include spelling keys, department queues, direct numbers, extensions, and shared inboxes.

## Department Routing Overview

The department routing layer maps caller intent to a queue label, a staffed phone line, an extension token, and a monitored mailbox. Queue labels are lowercase because they are consumed by the routing rules engine without display transformation. Phone numbers use the North American hyphenated format. Extension tokens are stored without a separator to match the legacy PBX export.

## Requester Name Spelling Keys

The following spelling keys are retained for recent routing validations and caller identity disambiguation. Each value is stored as a spaced uppercase sequence for compatibility with the transcription review panel.

| Routing note ID | Spelling key | Context |
|---|---|---|
| RN-2401 | T A R A B E L L | benefits callback validation |
| RN-2402 | J O N A S P I K E | provider directory correction |
| RN-2403 | M I L O K A D E | department transfer verification |
| RN-2404 | S E R A F I N N | billing queue duplicate check |
| RN-2405 | L U C I A V E R A | claims document lookup |
| RN-2406 | N O R A K E L L | member services handoff |
| RN-2407 | D A R I O M E N D | pharmacy routing exception |
| RN-2408 | E L I A S R O W E | enrollment status review |
| RN-2409 | P A U L A N I X | appeals intake confirmation |
| RN-2410 | R E M Y C A L D | broker support transfer |
| RN-2411 | V I V A N H A L E | eligibility queue audit |
| RN-2412 | C A S E Y O R R | prior authorization note |
| RN-2413 | H A N A L O P E Z | urgent care routing test |
| RN-2414 | O W E N M A R K S | dental benefits callback |
| RN-2415 | I R I S D A N E | wellness program inquiry |
| RN-2416 | B E N T O R R E S | payment support verification |

## Department Queue Labels

Queue labels below are the canonical names used in routing rules, dashboard filters, and transfer disposition reports. Labels are intentionally short and do not include region prefixes.

| Queue code | Department queue | Primary use |
|---|---|---|
| DQ-101 | member services | general member questions |
| DQ-102 | provider relations | provider contract and directory issues |
| DQ-103 | claims intake | first-pass claim receipt and triage |
| DQ-104 | claims review | adjudication follow-up |
| DQ-105 | billing support | invoices, balances, and payment status |
| DQ-106 | eligibility desk | coverage and enrollment verification |
| DQ-107 | appeals unit | appeal packet routing |
| DQ-108 | pharmacy help | formulary and prescription support |
| DQ-109 | prior auth | authorization request routing |
| DQ-110 | broker services | broker and agency support |
| DQ-111 | dental support | dental plan questions |
| DQ-112 | vision support | vision plan questions |
| DQ-113 | wellness team | wellness program routing |
| DQ-114 | care management | case management and outreach |
| DQ-115 | payment recovery | overpayment and recovery inquiries |
| DQ-116 | compliance desk | regulatory and privacy routing |

## Team Phone Lines

Direct team lines are provisioned in the contact center carrier account and mirrored into the receptionist directory. Numbers in this table are not personal lines; they terminate at queue groups or shared hunt groups.

| Line ID | Phone number | Queue association |
|---|---|---|
| PH-3101 | 602-555-0104 | member services |
| PH-3102 | 602-555-0107 | provider relations |
| PH-3103 | 602-555-0112 | billing support |
| PH-3104 | 602-555-0115 | eligibility desk |
| PH-3105 | 602-555-0119 | claims intake |
| PH-3106 | 602-555-0121 | claims review |
| PH-3107 | 602-555-0124 | appeals unit |
| PH-3108 | 602-555-0128 | pharmacy help |
| PH-3109 | 602-555-0130 | prior auth |
| PH-3110 | 602-555-0133 | broker services |
| PH-3111 | 602-555-0136 | dental support |
| PH-3112 | 602-555-0139 | vision support |
| PH-3113 | 602-555-0142 | wellness team |
| PH-3114 | 602-555-0146 | care management |
| PH-3115 | 602-555-0149 | payment recovery |
| PH-3116 | 602-555-0152 | compliance desk |

## PBX Extension Tokens

Extension tokens are synchronized nightly from the PBX export. The token format is `ext` followed by four digits. These values are used by softphone transfer macros and by the IVR fallback menu.

| Extension token | Queue association | Transfer mode |
|---|---|---|
| ext4701 | member services | warm transfer |
| ext4708 | provider relations | warm transfer |
| ext4716 | billing support | blind transfer |
| ext4724 | eligibility desk | warm transfer |
| ext4732 | claims review | blind transfer |
| ext4740 | appeals unit | warm transfer |
| ext4748 | pharmacy help | blind transfer |
| ext4756 | prior auth | warm transfer |
| ext4764 | broker services | warm transfer |
| ext4773 | claims intake | warm transfer |
| ext4781 | dental support | blind transfer |
| ext4789 | vision support | blind transfer |
| ext4797 | wellness team | warm transfer |
| ext4805 | care management | warm transfer |
| ext4813 | payment recovery | blind transfer |
| ext4821 | compliance desk | warm transfer |

## Shared Mailboxes

Shared mailboxes are monitored by queue supervisors and automation rules. Plus-addressed aliases are used for priority lanes, document ingestion, and routing experiments. All addresses below are valid internal routing destinations on the operations mail domain.

| Mailbox ID | Email address | Queue association |
|---|---|---|
| MB-5201 | member-services@ops.besimple.com | member services |
| MB-5202 | provider-relations@ops.besimple.com | provider relations |
| MB-5203 | billing-support@ops.besimple.com | billing support |
| MB-5204 | eligibility-desk@ops.besimple.com | eligibility desk |
| MB-5205 | claims-review@ops.besimple.com | claims review |
| MB-5206 | appeals-unit@ops.besimple.com | appeals unit |
| MB-5207 | pharmacy-help@ops.besimple.com | pharmacy help |
| MB-5208 | prior-auth@ops.besimple.com | prior auth |
| MB-5209 | broker-services@ops.besimple.com | broker services |
| MB-5210 | claims-intake+rush@ops.besimple.com | claims intake |
| MB-5211 | dental-support@ops.besimple.com | dental support |
| MB-5212 | vision-support@ops.besimple.com | vision support |
| MB-5213 | wellness-team@ops.besimple.com | wellness team |
| MB-5214 | care-management@ops.besimple.com | care management |
| MB-5215 | payment-recovery@ops.besimple.com | payment recovery |
| MB-5216 | compliance-desk@ops.besimple.com | compliance desk |

## Routing Record Example

The routing service stores normalized records in YAML for deployment to the IVR and agent desktop. The following example shows the shape of a department route record without exposing live staffing schedules.

```yaml
route_schema: department_v3
normalization:
  queue_label_case: lower
  phone_format: npa-nxx-line
  extension_format: extdddd
  mailbox_domain: ops.besimple.com
fields:
  - requester_spelling_key
  - department_queue
  - direct_phone
  - pbx_extension
  - shared_mailbox
routing_controls:
  allow_warm_transfer: true
  allow_blind_transfer: true
  after_hours_voicemail: true
  supervisor_override: true
```

## Maintenance Notes

Directory changes are reviewed during the weekly Workforce Systems sync. Queue labels, phone lines, extension tokens, and shared mailboxes must remain aligned across the IVR rules repository, the receptionist console export, and the contact-center reporting warehouse. Historical spelling keys remain in this document for auditability and are removed only after the associated routing note ages out of the review window.
