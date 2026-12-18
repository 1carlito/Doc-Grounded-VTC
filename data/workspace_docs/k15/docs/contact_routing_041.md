# Contact Routing Handoff Directory

Repository artifact for the contact-routing workspace used by support operations, escalation coordinators, and case handoff automation. This document is a static reference for owner identity fields, callback routing, mailbox aliases, internal extensions, and office-address normalization used by the case handoff queue.

## Scope

The handoff directory is consumed by the routing rules in `handoff-owner-map.yml`, the CRM enrichment job, and the after-hours callback scheduler. Entries in this file are not a customer-facing directory. They are maintained as operational metadata for case ownership, continuity checks, and duplicate-contact prevention.

## Owner Name Spelling Registry

The following spelled owner-name sequences are stored exactly as they appear in the routing profile. These values are used by transcription QA, identity matching, and manual case transfer notes when a name must be disambiguated from similar records.

| Registry key | Spelled sequence | Queue family | Notes |
|---|---|---|---|
| owner-spell-017 | M A R A K E N T | billing-handoff | legacy import |
| owner-spell-018 | T O M A S R I V E R A | billing-handoff | active |
| owner-spell-019 | N I K O L A S H A H | technical-handoff | active |
| owner-spell-020 | I L A N V A L E Z | case-handoff | active |
| owner-spell-021 | E L I S A M O R E N O | case-handoff | active |
| owner-spell-022 | R A F A E L C R U Z | case-handoff | active |
| owner-spell-023 | S A N A P A T E L | retention-handoff | active |
| owner-spell-024 | D A R I A N G O M E Z | retention-handoff | active |
| owner-spell-025 | L U C A S B E N T O N | technical-handoff | active |
| owner-spell-026 | A M I R A H A L E | technical-handoff | active |
| owner-spell-027 | J O N A S K I M | billing-handoff | active |
| owner-spell-028 | V E R A N O L A N | case-handoff | active |
| owner-spell-029 | C A M I L A R O S S | case-handoff | active |
| owner-spell-030 | O W E N M A R S H | retention-handoff | active |
| owner-spell-031 | P R I Y A S E N | technical-handoff | active |
| owner-spell-032 | H U G O L A N E | billing-handoff | active |

## Callback Number Registry

Callback numbers are normalized to NANP hyphenated format before being written to the handoff payload. The routing service treats these as owner callback numbers, not customer numbers. Numbers in this table are reserved for internal test and documentation domains.

| Contact ID | Callback number | Region | Routing status |
|---|---:|---|---|
| cb-702-041 | 702-555-0104 | Las Vegas | active |
| cb-702-042 | 702-555-0112 | Las Vegas | active |
| cb-702-043 | 702-555-0126 | Las Vegas | active |
| cb-702-044 | 702-555-0139 | Las Vegas | active |
| cb-702-045 | 702-555-0141 | Las Vegas | active |
| cb-702-046 | 702-555-0158 | Las Vegas | active |
| cb-702-047 | 702-555-0163 | Las Vegas | active |
| cb-702-048 | 702-555-0177 | Las Vegas | active |
| cb-702-049 | 702-555-0184 | Las Vegas | active |
| cb-702-050 | 702-555-0196 | Las Vegas | active |
| cb-619-051 | 619-555-0108 | San Diego | active |
| cb-619-052 | 619-555-0122 | San Diego | active |
| cb-619-053 | 619-555-0135 | San Diego | active |
| cb-619-054 | 619-555-0149 | San Diego | active |
| cb-619-055 | 619-555-0161 | San Diego | active |
| cb-619-056 | 619-555-0188 | San Diego | active |

## Mailbox Alias Registry

Owner email addresses are used for handoff receipts, case reassignment notices, and audit exports. Personal mailbox domains in this repository are documentation-safe placeholders and are not routed outside the sandbox mail relay.

| Alias ID | Email address | Delivery class | Bounce policy |
|---|---|---|---|
| mail-201 | arden.pike@personal-mail.example.com | owner | hold |
| mail-202 | lena.cross@personal-mail.example.com | owner | hold |
| mail-203 | miro.sage@personal-mail.example.com | owner | hold |
| mail-204 | nora.vail@personal-mail.example.com | owner | hold |
| mail-205 | theo.marin@personal-mail.example.com | owner | hold |
| mail-206 | iris.benton@personal-mail.example.com | owner | hold |
| mail-207 | caleb.ross@personal-mail.example.com | owner | hold |
| mail-208 | june.hale@personal-mail.example.com | owner | hold |
| mail-209 | omar.kent@personal-mail.example.com | owner | hold |
| mail-210 | priya.sen@personal-mail.example.com | owner | hold |
| mail-211 | vera.nolan@personal-mail.example.com | owner | hold |
| mail-212 | hugo.lane@personal-mail.example.com | owner | hold |
| mail-213 | sana.patel@personal-mail.example.com | owner | hold |
| mail-214 | rafael.cruz@personal-mail.example.com | owner | hold |
| mail-215 | elisa.moreno@personal-mail.example.com | owner | hold |
| mail-216 | darian.gomez@personal-mail.example.com | owner | hold |

## Internal Extension Registry

Extensions are stored without separators and are prefixed with `ext` in the handoff payload. The PBX bridge maps these values to the current softphone pool during business hours and to voicemail routing after hours.

| Extension key | Extension | Team | PBX pool |
|---|---|---|---|
| xfer-8601 | ext8601 | case-handoff | pool-a |
| xfer-8608 | ext8608 | case-handoff | pool-a |
| xfer-8614 | ext8614 | case-handoff | pool-a |
| xfer-8620 | ext8620 | case-handoff | pool-a |
| xfer-8627 | ext8627 | case-handoff | pool-b |
| xfer-8635 | ext8635 | case-handoff | pool-b |
| xfer-8642 | ext8642 | case-handoff | pool-b |
| xfer-8653 | ext8653 | case-handoff | pool-b |
| xfer-8660 | ext8660 | case-handoff | pool-c |
| xfer-8669 | ext8669 | case-handoff | pool-c |
| xfer-8674 | ext8674 | case-handoff | pool-c |
| xfer-8681 | ext8681 | case-handoff | pool-c |
| xfer-8688 | ext8688 | case-handoff | pool-d |
| xfer-8695 | ext8695 | case-handoff | pool-d |
| xfer-8702 | ext8702 | case-handoff | pool-d |
| xfer-8711 | ext8711 | case-handoff | pool-d |

## Office Address Normalization Table

Office addresses are canonicalized before being attached to a case handoff. Unit designators are retained because several routing profiles share the same street address with different suite or unit assignments.

| Address ID | Canonical office address | Site code | Time zone |
|---|---|---|---|
| addr-sd-301 | 5308 Aster Drive, Unit A1, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-302 | 5316 Aster Drive, Unit B2, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-303 | 5324 Aster Drive, Unit C3, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-304 | 5330 Aster Drive, Unit D4, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-305 | 5344 Aster Drive, Unit E5, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-306 | 5352 Aster Drive, Unit F7, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-307 | 5360 Aster Drive, Unit G8, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-308 | 5378 Aster Drive, Unit H9, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-309 | 5386 Aster Drive, Unit J10, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-310 | 5394 Aster Drive, Unit K11, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-311 | 5402 Aster Drive, Unit L12, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-312 | 5410 Aster Drive, Unit M14, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-313 | 5428 Aster Drive, Unit N15, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-314 | 5436 Aster Drive, Unit P16, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-315 | 5444 Aster Drive, Unit Q17, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |
| addr-sd-316 | 5452 Aster Drive, Unit R18, San Diego, CA 92104 | SD-ASTER | America/Los_Angeles |

## Handoff Payload Shape

The case handoff service emits a compact owner block into the CRM event stream. The fields below are populated from the registries above after validation and deduplication.

```yaml
owner_profile:
  owner_name_spelling: string
  owner_phone: string
  owner_email: string
  owner_extension: string
  office_address: string
  queue_family: case-handoff
  source: contact-routing
```

## Validation Notes

- Spelled sequences are compared after trimming repeated whitespace, but the stored canonical value preserves single spaces between letters and name segments.
- Callback numbers must match the hyphenated NANP pattern used in the callback registry.
- Email addresses must remain lowercase and must use the documented sandbox domain for non-production fixtures.
- Extensions must match the `ext` prefix followed by four digits.
- Office addresses must include street number, street name, unit designator, city, state abbreviation, and ZIP code.

## Repository Layout

```text
contact-routing/
  docs/
    handoff-directory.md
    escalation-matrix.md
    callback-normalization.md
  config/
    handoff-owner-map.yml
    pbx-extension-pools.yml
    mailbox-aliases.yml
    office-addresses.yml
  jobs/
    enrich-case-owner.ts
    sync-pbx-directory.ts
    export-handoff-audit.ts
  tests/
    fixtures/
      case-handoff-owner.json
      callback-registry.json
      office-address-registry.json
```

## Change Control

Directory changes are reviewed with the contact-routing maintainers and mirrored into the sandbox CRM fixture set. Historical values remain in audit exports for reconciliation, but inactive entries are removed from the active routing tables after the retention window closes.
