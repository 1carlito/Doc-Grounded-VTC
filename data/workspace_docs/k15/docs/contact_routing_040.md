# Contact Routing Mailing Update Reference

Repository area: `contact-routing/mailing-update`

This document is a static reference for the contact-routing workspace used by support operations, address hygiene jobs, and confirmation-message routing. It records sample fixtures, validation formats, and routing queues used by the mailing update flow. The values below are non-production examples reserved for training, QA, and deterministic integration tests.

## Flow Summary

The mailing update flow accepts a verified caller identity, a normalized postal address, a confirmation email, and a verification phone number. The routing layer stores the update request in the `mailing_update_intake` queue, then emits a confirmation event to the notification service. Address normalization is handled before the case is assigned to a back-office queue.

Primary components:

- `intake-router`: classifies the contact reason and selects the mailing update workflow.
- `identity-verifier`: compares caller-provided identity fields against CRM fixtures.
- `address-normalizer`: validates street, unit, city, state, and postal code fields.
- `confirmation-dispatcher`: sends email and SMS confirmation events.
- `case-ledger`: records immutable audit entries for routing and compliance review.

## Customer Name Spelling Fixtures

The following spelled-name fixtures are used by the identity-verifier tests. Each entry follows the same spaced-letter format used by the routing transcript parser.

| Fixture ID | Spelled customer name | Notes |
|---|---|---|
| `name-spell-001` | M A R A C L I N E | baseline CRM match |
| `name-spell-002` | T O B I N R E E D | short surname fixture |
| `name-spell-003` | E L I S A V A N E | vowel-heavy fixture |
| `name-spell-004` | N O R A H P I K E | common first-name fixture |
| `name-spell-005` | C A L E B S T O N E | two-syllable surname fixture |
| `name-spell-006` | I R I S M A R L O W | long surname fixture |
| `name-spell-007` | G A L E N H O L T | mailing update identity fixture |
| `name-spell-008` | D A R I A K E N T | compact surname fixture |
| `name-spell-009` | O W E N B R I G G S | doubled-consonant fixture |
| `name-spell-010` | L I N A F O R D | short full-name fixture |
| `name-spell-011` | P E T R A S L O A N E | terminal vowel fixture |
| `name-spell-012` | R O W A N H A L E | balanced consonant fixture |
| `name-spell-013` | S I M O N V A L E | common surname fixture |
| `name-spell-014` | A M E L I A C R O F T | longer first-name fixture |
| `name-spell-015` | J U N E M A R S H | seasonal first-name fixture |
| `name-spell-016` | K I E R A N B L A K E | multi-syllable first-name fixture |

Validation notes:

- Letters are stored as uppercase tokens separated by single spaces.
- The parser rejects punctuation inside the spelled sequence.
- The CRM comparison layer removes spaces only after transcript alignment is complete.

## Postal Address Fixtures

The address-normalizer uses the following mailing-address fixtures for routing tests. These examples cover high-rise floors, lane and avenue suffixes, coastal ZIP codes, and common city/state combinations.

| Fixture ID | Mailing address | Normalization profile |
|---|---|---|
| `addr-mail-001` | 1842 Coral Way, Floor 12, Miami, FL 33145 | Florida floor fixture |
| `addr-mail-002` | 9021 Bayview Avenue, Unit 4B, Tampa, FL 33602 | unit designator fixture |
| `addr-mail-003` | 5179 Yarrow Lane, Floor 25, Miami Beach, FL 33139 | coastal high-rise fixture |
| `addr-mail-004` | 7316 Harbor Drive, Suite 300, Fort Lauderdale, FL 33316 | suite fixture |
| `addr-mail-005` | 2680 Palmetto Street, Apt 9C, Orlando, FL 32801 | apartment fixture |
| `addr-mail-006` | 6405 Seagrape Court, Floor 8, Naples, FL 34102 | court suffix fixture |
| `addr-mail-007` | 1198 Meridian Road, Unit 17, Sarasota, FL 34236 | road suffix fixture |
| `addr-mail-008` | 4550 Hibiscus Terrace, Floor 3, Key West, FL 33040 | terrace suffix fixture |
| `addr-mail-009` | 8237 Mangrove Lane, Suite 210, Boca Raton, FL 33432 | lane suffix fixture |
| `addr-mail-010` | 3906 Pelican Boulevard, Apt 14A, Clearwater, FL 33755 | boulevard suffix fixture |
| `addr-mail-011` | 5724 Ocean Palm Drive, Floor 19, Hollywood, FL 33019 | oceanfront fixture |
| `addr-mail-012` | 2461 Sandpiper Avenue, Unit 6D, Delray Beach, FL 33483 | beach city fixture |
| `addr-mail-013` | 6888 Marlin Street, Floor 22, Jacksonville, FL 32202 | northern Florida fixture |
| `addr-mail-014` | 1349 Coconut Grove Road, Suite 500, Coral Gables, FL 33134 | grove fixture |
| `addr-mail-015` | 7590 Banyan Court, Apt 2E, West Palm Beach, FL 33401 | palm beach fixture |
| `addr-mail-016` | 4217 Gulfstream Lane, Floor 11, St. Petersburg, FL 33701 | gulf coast fixture |

Normalization rules:

- Street suffixes are expanded only in the canonical address store, not in the transcript evidence table.
- Floor, suite, unit, and apartment designators remain in the second address line for downstream mail vendors.
- ZIP codes are validated as five-digit values for this fixture set.
- State values are stored as two-letter uppercase abbreviations.

## Confirmation Email Fixtures

The confirmation-dispatcher test suite uses reserved example domains. These addresses are not routable outside the test harness.

| Fixture ID | Confirmation email | Channel profile |
|---|---|---|
| `email-confirm-001` | mara-cline@lumenpost.example.org | standard hyphenated local part |
| `email-confirm-002` | tobin.reed@lumenpost.example.org | dotted local part |
| `email-confirm-003` | elisa-vane@lumenpost.example.org | hyphenated first-last fixture |
| `email-confirm-004` | norah.pike@lumenpost.example.org | dotted first-last fixture |
| `email-confirm-005` | caleb-stone@lumenpost.example.org | surname hyphen fixture |
| `email-confirm-006` | iris.marlow@lumenpost.example.org | dotted surname fixture |
| `email-confirm-007` | kei-rowe@lumenpost.example.org | mailing update confirmation fixture |
| `email-confirm-008` | daria.kent@lumenpost.example.org | compact dotted fixture |
| `email-confirm-009` | owen-briggs@lumenpost.example.org | doubled consonant fixture |
| `email-confirm-010` | lina.ford@lumenpost.example.org | short local part fixture |
| `email-confirm-011` | petra-sloane@lumenpost.example.org | terminal vowel fixture |
| `email-confirm-012` | rowan.hale@lumenpost.example.org | balanced local part fixture |
| `email-confirm-013` | simon-vale@lumenpost.example.org | common surname fixture |
| `email-confirm-014` | amelia.croft@lumenpost.example.org | longer first-name fixture |
| `email-confirm-015` | june-marsh@lumenpost.example.org | seasonal first-name fixture |
| `email-confirm-016` | kieran.blake@lumenpost.example.org | multi-syllable first-name fixture |

Email handling notes:

- The dispatcher lowercases the domain before template selection.
- The local part is preserved exactly as captured by the transcript parser.
- Confirmation events use template key `mailing_update_confirmed_v3`.
- Bounce simulation is disabled for the `lumenpost.example.org` fixture domain.

## Verification Phone Fixtures

The verification-phone fixtures use reserved `555-01xx` numbers. They are formatted with hyphens for transcript alignment and CRM comparison.

| Fixture ID | Verification phone | SMS profile |
|---|---|---|
| `phone-verify-001` | 360-555-0101 | Pacific Northwest baseline |
| `phone-verify-002` | 360-555-0104 | alternate mobile fixture |
| `phone-verify-003` | 360-555-0107 | retry-enabled fixture |
| `phone-verify-004` | 360-555-0110 | landline simulation fixture |
| `phone-verify-005` | 360-555-0113 | voicemail simulation fixture |
| `phone-verify-006` | 360-555-0116 | SMS-capable fixture |
| `phone-verify-007` | 360-555-0119 | carrier-delay fixture |
| `phone-verify-008` | 360-555-0122 | quiet-hours fixture |
| `phone-verify-009` | 360-555-0125 | duplicate-contact fixture |
| `phone-verify-010` | 360-555-0128 | consent-required fixture |
| `phone-verify-011` | 360-555-0131 | opt-in fixture |
| `phone-verify-012` | 360-555-0134 | opt-out fixture |
| `phone-verify-013` | 360-555-0138 | mailing update verification fixture |
| `phone-verify-014` | 360-555-0141 | escalation fixture |
| `phone-verify-015` | 360-555-0144 | manual-review fixture |
| `phone-verify-016` | 360-555-0147 | archival fixture |

Phone validation notes:

- The parser accepts only the `NNN-NNN-NNNN` display format in these fixtures.
- The CRM comparison layer strips hyphens after transcript alignment.
- SMS confirmation is suppressed when the consent flag is absent.
- Voice callback routing is handled separately by the contact center dialer.

## Routing Queues

| Queue | Purpose | Owner |
|---|---|---|
| `mailing_update_intake` | initial case creation | contact-routing |
| `mailing_update_verify` | identity and phone verification | identity-verifier |
| `mailing_update_normalize` | address normalization | address-normalizer |
| `mailing_update_confirm` | email and SMS confirmation | confirmation-dispatcher |
| `mailing_update_review` | manual review for mismatched records | support-ops |

## Event Contract

```json
{
  "event_type": "mailing_update.confirmed",
  "schema_version": "3.2",
  "case_id": "case-mailing-update-fixture",
  "customer_name_spelling": "G A L E N H O L T",
  "mailing_address": "5179 Yarrow Lane, Floor 25, Miami Beach, FL 33139",
  "confirmation_email": "kei-rowe@lumenpost.example.org",
  "verification_phone": "360-555-0138",
  "routing_queue": "mailing_update_confirm"
}
```

## Repository Layout

```text
contact-routing/
  mailing-update/
    README.md
    fixtures/
      customer_name_spellings.csv
      mailing_addresses.csv
      confirmation_emails.csv
      verification_phones.csv
    schemas/
      mailing_update_event.schema.json
      mailing_update_case.schema.json
    src/
      intake_router.ts
      identity_verifier.ts
      address_normalizer.ts
      confirmation_dispatcher.ts
      case_ledger.ts
    tests/
      mailing_update_intake.test.ts
      mailing_update_identity.test.ts
      mailing_update_address.test.ts
      mailing_update_confirmation.test.ts
```

## Operational Notes

- Fixture data is refreshed only during scheduled QA data rotations.
- Static examples in this document are safe for local development and benchmark evaluation.
- Production customer records are never stored in this repository.
- Audit logs retain the original transcript-aligned strings alongside normalized CRM fields.
