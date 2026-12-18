# Contact Routing Mailing Update Reference

Repository area: `contact-routing/mailing-update`

This document is a static reference for the contact-routing workspace used by support operations, CRM synchronization, and outbound confirmation services. It records sample routing fixtures, validation examples, and non-production contact records used by the mailing-update scenario. The values below are maintained as deterministic fixtures for parser tests, queue routing checks, and address-normalization regression coverage.

## Scenario Scope

The mailing-update flow accepts a customer identity token, a normalized postal destination, and a confirmation email address. The routing layer does not decide eligibility; it only classifies the update, attaches the correct queue metadata, and emits a confirmation event for downstream delivery.

Primary queues:

- `mailing-update-intake`
- `mailing-update-normalize`
- `mailing-update-confirmation`
- `mailing-update-deadletter`

Related services:

- `contact-router-api`
- `crm-profile-sync`
- `postal-normalizer`
- `confirmation-mailer`
- `audit-event-writer`

## Customer Name Spelling Fixtures

The following spelled-sequence fixtures are used by the contact-routing recognizer when a customer name is captured as individual letters. Each entry follows the same spacing convention and is treated as a literal fixture value.

| fixture_key | spelled_sequence | usage |
|---|---:|---|
| `name_spell_001` | B E N | short surname fixture |
| `name_spell_002` | R A O | short surname fixture |
| `name_spell_003` | L A M | short surname fixture |
| `name_spell_004` | K I M | short surname fixture |
| `name_spell_005` | N G O | short surname fixture |
| `name_spell_006` | L E E | short surname fixture |
| `name_spell_007` | C H U | short surname fixture |
| `name_spell_008` | P A R | short surname fixture |
| `name_spell_009` | D A Y | short surname fixture |
| `name_spell_010` | M A Y | short surname fixture |
| `name_spell_011` | S U N | short surname fixture |
| `name_spell_012` | T A N | short surname fixture |
| `name_spell_013` | V O S | short surname fixture |
| `name_spell_014` | W U N | short surname fixture |
| `name_spell_015` | Y E N | short surname fixture |
| `name_spell_016` | Z E E | short surname fixture |

Normalization notes:

- Spelled sequences are stored with single spaces between letters.
- The recognizer preserves letter order and does not infer full names from these fixtures.
- Fixture keys are stable across parser, router, and audit-event tests.

## Mailing Address Fixtures

The address-normalization tests use the following Pasadena-area mailing destinations. These are non-production examples intended to exercise street suffixes, suite numbers, ZIP codes, and nearby address variants. All entries are formatted as single-line postal addresses.

| fixture_key | postal_address | route_bucket |
|---|---|---|
| `addr_pas_001` | 1180 Aster Avenue, Suite 80, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_002` | 1188 Aster Avenue, Suite 82, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_003` | 1192 Aster Avenue, Suite 84, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_004` | 1196 Aster Avenue, Suite 86, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_005` | 1200 Aster Avenue, Suite 88, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_006` | 1204 Aster Avenue, Suite 90, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_007` | 1208 Aster Avenue, Suite 92, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_008` | 1212 Aster Avenue, Suite 94, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_009` | 1216 Aster Avenue, Suite 96, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_010` | 1220 Aster Avenue, Suite 98, Pasadena, CA 91101 | west-pasadena |
| `addr_pas_011` | 1200 Astor Avenue, Suite 88, Pasadena, CA 91101 | phonetic-street-check |
| `addr_pas_012` | 1200 Aster Avenue, Unit 88, Pasadena, CA 91101 | unit-designator-check |
| `addr_pas_013` | 1200 Aster Avenue, Suite 8B, Pasadena, CA 91101 | suite-token-check |
| `addr_pas_014` | 1200 Aster Avenue, Suite 88, Pasadena, CA 91105 | zip-boundary-check |
| `addr_pas_015` | 1200 Aster Lane, Suite 88, Pasadena, CA 91101 | suffix-check |
| `addr_pas_016` | 1200 Aster Avenue, Suite 88, Altadena, CA 91001 | city-boundary-check |

Address handling notes:

- The router stores the submitted address string and the normalized address string separately.
- Suite and unit designators are not collapsed until the postal-normalizer stage.
- ZIP-code validation is performed before queue assignment, but city-boundary checks are retained for audit metadata.
- Street-name phonetic neighbors remain in the fixture set to prevent over-aggressive correction.

## Confirmation Email Fixtures

The confirmation-mailer tests use plus-addressing, personal domains, and nearby local-part variants. These addresses are reserved examples and are not used for live delivery.

| fixture_key | email_address | confirmation_channel |
|---|---|---|
| `email_lam_001` | n.lam@personal-mail.example.org | email |
| `email_lam_002` | n.lam+profile@personal-mail.example.org | email |
| `email_lam_003` | n.lam+address@personal-mail.example.org | email |
| `email_lam_004` | n.lam+mail@personal-mail.example.org | email |
| `email_lam_005` | n.lam+postal@personal-mail.example.org | email |
| `email_lam_006` | n.lam+confirm@personal-mail.example.org | email |
| `email_lam_007` | n.lam+notice@personal-mail.example.org | email |
| `email_lam_008` | n.lam+update@personal-mail.example.org | email |
| `email_lam_009` | n.lam+mailing@personal-mail.example.org | email |
| `email_lam_010` | n.lam+crm@personal-mail.example.org | email |
| `email_lam_011` | nlam+mail@personal-mail.example.org | email |
| `email_lam_012` | n.lam-mail@personal-mail.example.org | email |
| `email_lam_013` | n.lam+mail@personalmail.example.org | email |
| `email_lam_014` | n.lam+mail@personal-mail.example.com | email |
| `email_lam_015` | n.lam+mail@personal-mail.example.net | email |
| `email_lam_016` | n.lam+mail@personal-mail.example.edu | email |

Email handling notes:

- Plus-addressing is preserved in the confirmation event payload.
- Domain validation uses the configured allowlist for fixture environments.
- Local-part punctuation is not normalized by the router.
- Confirmation events include the selected template key and the original submitted address.

## Event Payload Shape

```json
{
  "event_type": "contact.mailing_update.requested",
  "source": "contact-router-api",
  "scenario": "mailing_update",
  "customer_name_spelling": "L A M",
  "mailing_address": "1200 Aster Avenue, Suite 88, Pasadena, CA 91101",
  "confirmation_email": "n.lam+mail@personal-mail.example.org",
  "routing_queue": "mailing-update-normalize",
  "audit_required": true
}
```

## Repository Layout

```text
contact-routing/
  mailing-update/
    README.md
    fixtures/
      customer-name-spellings.csv
      mailing-addresses.csv
      confirmation-emails.csv
      routing-events.jsonl
    schemas/
      mailing-update-request.schema.json
      mailing-update-event.schema.json
    src/
      classifyMailingUpdate.ts
      normalizeContactFields.ts
      buildConfirmationEvent.ts
      writeAuditEnvelope.ts
    tests/
      classifyMailingUpdate.test.ts
      normalizeContactFields.test.ts
      buildConfirmationEvent.test.ts
      fixtureRegression.test.ts
```

## Validation Matrix

| field | accepted form | rejected form | owner |
|---|---|---|---|
| `customer_name_spelling` | uppercase letters separated by spaces | merged letters without separators | contact-router-api |
| `mailing_address` | single-line street, suite, city, state, ZIP | missing state or ZIP | postal-normalizer |
| `confirmation_email` | RFC-compatible address with allowed fixture domain | malformed local part or blocked domain | confirmation-mailer |

## Routing Metadata

```yaml
scenario: mailing_update
queues:
  intake: mailing-update-intake
  normalize: mailing-update-normalize
  confirmation: mailing-update-confirmation
  deadletter: mailing-update-deadletter
retry_policy:
  max_attempts: 3
  backoff_seconds: 45
audit:
  event_family: contact.mailing_update
  pii_classification: customer_contact
  retention_days: 365
```

## Operational Notes

- Fixture values are intentionally similar to exercise speech-to-text disambiguation, parser stability, and routing determinism.
- The router treats name spelling, postal address, and confirmation email as independent fields.
- Audit records store the raw submitted values, normalized values, route decision, and validation status.
- Confirmation delivery is simulated in fixture environments and does not send external mail.
- Changes to fixture strings require corresponding updates to parser snapshots and event-schema examples.
