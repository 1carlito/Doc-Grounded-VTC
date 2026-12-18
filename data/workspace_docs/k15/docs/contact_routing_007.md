# Callback Routing Desk Reference

Repository: `contact-routing-ops`  
Service area: inbound callback triage, enterprise client queues, and after-hours routing notes  
Document owner: Routing Enablement  
Last reviewed: 2026-11-18

## Purpose

This reference is a static workspace artifact for the callback routing desk. It consolidates organization aliases, callback numbers, and requester-name spelling records used by the routing console, CRM note templates, and quality review exports. Entries in this document are maintained as operational reference data and are not a live directory. Production routing decisions are made by the contact-routing service using the synchronized directory feed.

The callback workflow uses three independent fields when a callback instruction is logged:

- requesting organization or team
- callback number
- requester name spelling

The values below are intentionally formatted exactly as they appear in routing notes, queue metadata, and audit exports.

## Queue Context

The `enterprise-callback` queue receives callback instructions from account teams, client service desks, and partner operations groups. The queue is configured for business-hours routing with overflow to the `priority-callback` queue when the callback age exceeds the service-level threshold. The routing console stores the organization label separately from the requester spelling so that quality review can compare the spoken instruction against the structured callback record.

Common callback note fields:

| Field | Source | Storage key | Example format |
|---|---|---|---|
| Organization or team | CRM account note | `requesting_org` | Title Case team name |
| Callback number | Telephony note | `callback_number` | `NPA-NXX-LINE` |
| Requester spelling | Agent transcript | `requester_spelling` | spaced capital letters |
| Queue | Routing console | `queue_name` | `enterprise-callback` |
| Disposition | Agent desktop | `callback_disposition` | `pending`, `completed`, `deferred` |

## Requesting Organization and Team Labels

The following labels are accepted by the normalization layer for enterprise callback instructions. They are grouped together because they share the same routing policy family and appear in the same CRM picklist export.

| Organization or team label | Routing family | Notes |
|---|---:|---|
| Vanguard Client Services | enterprise-finance | Standard client service desk label |
| Blackstone Client Services | enterprise-finance | Alternative asset management desk |
| BlackRock Client Services | enterprise-finance | Global client service desk label |
| State Street Client Services | enterprise-finance | Custody and servicing desk |
| Fidelity Client Services | enterprise-finance | Brokerage service desk |
| Morgan Stanley Client Services | enterprise-finance | Wealth and institutional desk |
| Goldman Sachs Client Services | enterprise-finance | Institutional service desk |
| J P Morgan Client Services | enterprise-finance | Banking and markets desk |
| Charles Schwab Client Services | enterprise-finance | Retail brokerage desk |
| Northern Trust Client Services | enterprise-finance | Asset servicing desk |
| BNY Mellon Client Services | enterprise-finance | Custody operations desk |
| Invesco Client Services | enterprise-finance | Investment management desk |
| T Rowe Price Client Services | enterprise-finance | Retirement and funds desk |
| Franklin Templeton Client Services | enterprise-finance | Funds service desk |
| PIMCO Client Services | enterprise-finance | Fixed income service desk |
| UBS Client Services | enterprise-finance | Wealth management desk |

Normalization notes:

- The label is stored as a display string and should not be converted to an acronym in callback notes.
- The routing family is used for queue selection only; it is not read back to callers.
- Similar organization names are retained as separate labels because account ownership and callback authorization differ by client.

## Callback Number Reference Set

The following callback numbers are reserved for testable enterprise callback scenarios and internal routing validation. They use the same formatting as production callback notes and are stored as strings to preserve leading digits and separators.

| Callback number | Region bucket | Usage note |
|---|---|---|
| 213-555-0101 | Los Angeles | enterprise callback validation |
| 213-555-0102 | Los Angeles | enterprise callback validation |
| 213-555-0103 | Los Angeles | enterprise callback validation |
| 213-555-0104 | Los Angeles | enterprise callback validation |
| 213-555-0105 | Los Angeles | enterprise callback validation |
| 213-555-0106 | Los Angeles | enterprise callback validation |
| 213-555-0107 | Los Angeles | enterprise callback validation |
| 213-555-0108 | Los Angeles | enterprise callback validation |
| 213-555-0109 | Los Angeles | enterprise callback validation |
| 213-555-0110 | Los Angeles | enterprise callback validation |
| 213-555-0111 | Los Angeles | enterprise callback validation |
| 213-555-0112 | Los Angeles | enterprise callback validation |
| 213-555-0113 | Los Angeles | enterprise callback validation |
| 213-555-0114 | Los Angeles | enterprise callback validation |
| 213-555-0115 | Los Angeles | enterprise callback validation |
| 213-555-0116 | Los Angeles | enterprise callback validation |

Storage notes:

- Callback numbers are not normalized to E.164 in the agent-facing note template.
- The hyphenated form is retained in transcript review exports.
- Numbers in this block are treated as non-dialable reference values outside the routing validation environment.

## Requester Name Spelling Records

Requester spelling records are captured as spaced capital-letter sequences. The routing console stores the sequence exactly as entered so that transcript review can compare letter-by-letter recognition against the structured note.

| Requester spelling | Record family | Review note |
|---|---|---|
| D E V A N E R | requester-spelling | seven-letter sequence |
| D E V E N E R | requester-spelling | seven-letter sequence |
| D E V I N E R | requester-spelling | seven-letter sequence |
| D E V I Y E R | requester-spelling | seven-letter sequence |
| D E V Y E R A | requester-spelling | seven-letter sequence |
| D E V O N E R | requester-spelling | seven-letter sequence |
| D E V A Y E R | requester-spelling | seven-letter sequence |
| D E V I E R A | requester-spelling | seven-letter sequence |
| D E V I Y A R | requester-spelling | seven-letter sequence |
| D E V I Y O R | requester-spelling | seven-letter sequence |
| D E V I Y E N | requester-spelling | seven-letter sequence |
| D E V I Y E L | requester-spelling | seven-letter sequence |
| D E V I Y E S | requester-spelling | seven-letter sequence |
| D E V I Y E T | requester-spelling | seven-letter sequence |
| D E V I Y E M | requester-spelling | seven-letter sequence |
| D E V I Y E K | requester-spelling | seven-letter sequence |

Formatting notes:

- Each letter is separated by a single space.
- The sequence is stored in uppercase.
- The spelling field is independent of the organization label and callback number.
- Similar-looking sequences are retained to support quality review of letter recognition.

## Callback Instruction Record Shape

Callback instruction records are serialized by the routing console before being written to the audit stream. The following example shows the field names used by downstream consumers.

```json
{
  "queue_name": "enterprise-callback",
  "requesting_org": "Vanguard Client Services",
  "callback_number": "213-555-0101",
  "requester_spelling": "D E V A N E R",
  "callback_priority": "standard",
  "callback_disposition": "pending",
  "source_system": "agent-desktop",
  "audit_topic": "contact-routing.callback.instructions"
}
```

The example is illustrative only. Reference values in the tables above are the authoritative static values for this workspace document.

## Routing Behavior Summary

When a callback instruction enters the queue, the routing service evaluates the organization label first, then validates the callback number format, then stores the requester spelling. The organization label determines the routing family. The callback number determines whether the record can be assigned to a callback-capable agent pool. The requester spelling is retained for transcript quality review and does not affect queue selection.

Operational constraints:

- Organization labels must match one of the configured display strings.
- Callback numbers must use the `###-###-####` pattern.
- Requester spelling records must contain uppercase letters separated by spaces.
- The callback instruction record must include all three fields before it is eligible for completion reporting.

## Audit Export Columns

The nightly audit export for callback instructions includes the following columns:

| Column | Description |
|---|---|
| `event_time_utc` | Timestamp of the callback instruction event |
| `queue_name` | Queue that received the instruction |
| `requesting_org` | Organization or team label from the routing note |
| `callback_number` | Hyphenated callback number string |
| `requester_spelling` | Spaced capital-letter requester spelling |
| `agent_id` | Internal agent identifier |
| `call_id` | Telephony interaction identifier |
| `callback_disposition` | Final callback state |
| `review_status` | Quality review state |

## Maintenance Notes

Reference values are reviewed during routing policy updates and quality benchmark refreshes. Additions should preserve the existing formatting conventions so that transcript comparison remains deterministic. Organization labels should remain human-readable, callback numbers should remain hyphenated, and requester spelling records should remain spaced uppercase sequences.
