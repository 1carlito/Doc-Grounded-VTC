# Relay Contact Routing Directory

Static routing reference for the Besimple Relay contact center. This document is generated from the directory registry and is stored with the routing workspace for department handoff, queue ownership, and escalation metadata. Entries are grouped by the field type used by the routing console so that IVR, CRM, and workforce-management imports remain consistent.

## Directory Scope

- Workspace: `relay-contact-routing`
- Scenario family: department routing
- Region set: North America support and risk operations
- Source registry: `routing/departments/contact-directory.yml`
- Last schema revision: `directory-v4`

The values below are reference data only. Queue names, phone numbers, extensions, and mailbox addresses are consumed by routing automation and reporting jobs. Spelled requester-name sequences are retained for identity confirmation notes and search normalization.

## Requester Name Spelling Registry

The following spelled sequences are stored as normalized uppercase tokens separated by spaces. They are used by agent desktop search, callback verification, and transcript indexing.

| Registry key | Spelled sequence | Usage note |
|---|---|---|
| requester-spell-001 | M A R A V E L L | callback identity note |
| requester-spell-002 | T O B I N K A L E | CRM contact lookup |
| requester-spell-003 | L E N A S H A W | transcript search alias |
| requester-spell-004 | R I O N B A K E R | callback identity note |
| requester-spell-005 | Z I A F R O S T | CRM contact lookup |
| requester-spell-006 | N O R A V A L E | transcript search alias |
| requester-spell-007 | C A L E B R O O K | callback identity note |
| requester-spell-008 | I V Y S T O N E | CRM contact lookup |
| requester-spell-009 | D A X M E R C E R | transcript search alias |
| requester-spell-010 | P E R I N O L A N | callback identity note |
| requester-spell-011 | S A G E W I N T E R | CRM contact lookup |
| requester-spell-012 | K I R A H A L E | transcript search alias |
| requester-spell-013 | O W E N F I E L D | callback identity note |
| requester-spell-014 | V E R A C R A N E | CRM contact lookup |
| requester-spell-015 | J U N E M A R S H | transcript search alias |
| requester-spell-016 | E L I R I V E R | callback identity note |

## Department Destination Teams

Department names are lowercase display labels as shown in the routing console. These labels map to queue IDs in the telephony provider and to ownership groups in the CRM.

| Queue ID | Destination team | Primary function | Coverage |
|---|---|---|---|
| dept-101 | billing operations | invoice adjustments and payment exceptions | weekdays |
| dept-102 | account recovery | locked account and credential recovery | daily |
| dept-103 | merchant support | merchant onboarding and profile updates | weekdays |
| dept-104 | fraud operations | suspicious activity review and risk holds | daily |
| dept-105 | card services | card replacement and card controls | daily |
| dept-106 | dispute intake | transaction dispute capture | weekdays |
| dept-107 | compliance review | regulatory documentation review | weekdays |
| dept-108 | loan servicing | repayment and payoff support | weekdays |
| dept-109 | customer success | general account guidance | daily |
| dept-110 | technical support | app access and device troubleshooting | daily |
| dept-111 | identity verification | document and selfie verification | daily |
| dept-112 | payments escalation | failed transfer and settlement escalation | weekdays |
| dept-113 | collections support | delinquency outreach and hardship routing | weekdays |
| dept-114 | partner enablement | partner portal and integration support | weekdays |
| dept-115 | risk analytics | model review and risk signal triage | weekdays |
| dept-116 | executive response | executive complaint handling | weekdays |

## Team Phone Directory

Phone numbers are formatted with hyphen separators and are assigned to department queues. The routing platform treats these as direct queue numbers, not individual agent lines.

| Queue ID | Phone number | Label | Recording policy |
|---|---|---|---|
| phone-201 | 425-555-0102 | billing operations direct queue | standard |
| phone-202 | 425-555-0108 | account recovery direct queue | standard |
| phone-203 | 425-555-0114 | merchant support direct queue | standard |
| phone-204 | 425-555-0121 | card services direct queue | standard |
| phone-205 | 425-555-0129 | dispute intake direct queue | standard |
| phone-206 | 425-555-0137 | fraud operations direct queue | enhanced |
| phone-207 | 425-555-0143 | compliance review direct queue | enhanced |
| phone-208 | 425-555-0156 | loan servicing direct queue | standard |
| phone-209 | 425-555-0162 | customer success direct queue | standard |
| phone-210 | 425-555-0175 | technical support direct queue | standard |
| phone-211 | 425-555-0181 | identity verification direct queue | enhanced |
| phone-212 | 425-555-0194 | payments escalation direct queue | enhanced |
| phone-213 | 425-555-0206 | collections support direct queue | standard |
| phone-214 | 425-555-0218 | partner enablement direct queue | standard |
| phone-215 | 425-555-0227 | risk analytics direct queue | enhanced |
| phone-216 | 425-555-0239 | executive response direct queue | enhanced |

## Team Extension Directory

Extensions are stored without spaces and use the `ext` prefix. The same extension values are synchronized to the IVR menu, agent desktop transfer panel, and after-call-work disposition helper.

| Extension key | Extension | Department label | Transfer class |
|---|---|---|---|
| xfer-301 | ext8104 | billing operations | warm transfer |
| xfer-302 | ext8122 | account recovery | warm transfer |
| xfer-303 | ext8148 | merchant support | blind transfer |
| xfer-304 | ext8176 | card services | blind transfer |
| xfer-305 | ext8203 | dispute intake | warm transfer |
| xfer-306 | ext8239 | compliance review | warm transfer |
| xfer-307 | ext8265 | fraud operations | warm transfer |
| xfer-308 | ext8291 | loan servicing | blind transfer |
| xfer-309 | ext8317 | customer success | blind transfer |
| xfer-310 | ext8344 | technical support | warm transfer |
| xfer-311 | ext8370 | identity verification | warm transfer |
| xfer-312 | ext8398 | payments escalation | warm transfer |
| xfer-313 | ext8426 | collections support | blind transfer |
| xfer-314 | ext8452 | partner enablement | blind transfer |
| xfer-315 | ext8489 | risk analytics | warm transfer |
| xfer-316 | ext8515 | executive response | warm transfer |

## Department Mailbox Directory

Mailbox addresses are queue-owned distribution addresses. They are used for case attachments, callback summaries, and routing exceptions generated by the contact center platform.

| Mailbox key | Email address | Owner group | Retention |
|---|---|---|---|
| mail-401 | billing-ops.queue@relay.besimple.ai | billing operations | 3 years |
| mail-402 | account-recovery.queue@relay.besimple.ai | account recovery | 3 years |
| mail-403 | merchant-support.queue@relay.besimple.ai | merchant support | 3 years |
| mail-404 | card-services.queue@relay.besimple.ai | card services | 3 years |
| mail-405 | dispute-intake.queue@relay.besimple.ai | dispute intake | 5 years |
| mail-406 | compliance-review.queue@relay.besimple.ai | compliance review | 7 years |
| mail-407 | loan-servicing.queue@relay.besimple.ai | loan servicing | 5 years |
| mail-408 | fraud-ops.queue@relay.besimple.ai | fraud operations | 7 years |
| mail-409 | customer-success.queue@relay.besimple.ai | customer success | 3 years |
| mail-410 | technical-support.queue@relay.besimple.ai | technical support | 3 years |
| mail-411 | identity-verification.queue@relay.besimple.ai | identity verification | 7 years |
| mail-412 | payments-escalation.queue@relay.besimple.ai | payments escalation | 5 years |
| mail-413 | collections-support.queue@relay.besimple.ai | collections support | 5 years |
| mail-414 | partner-enablement.queue@relay.besimple.ai | partner enablement | 3 years |
| mail-415 | risk-analytics.queue@relay.besimple.ai | risk analytics | 7 years |
| mail-416 | executive-response.queue@relay.besimple.ai | executive response | 7 years |

## Routing Notes

- Department labels are intentionally human-readable and may differ from provider queue slugs.
- Phone numbers and extensions are maintained as separate fields because some transfer panels display only one of the two values.
- Mailbox ownership follows the department label unless a compliance retention rule requires a separate archive policy.
- Spelled requester-name sequences are not authentication factors; they are indexing aids for contact history and callback notes.

## Import Contract

The nightly import expects the following columns in order:

```csv
queue_id,department_label,phone_number,extension,email_address,coverage,recording_policy
```

Rows with missing phone numbers, malformed extensions, or mailbox domains outside `relay.besimple.ai` are rejected by the directory validator. Department labels are compared case-sensitively against the routing console export.
