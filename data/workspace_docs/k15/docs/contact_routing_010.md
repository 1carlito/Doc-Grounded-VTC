# Contact Routing Mailing Update Reference

Repository area: `contact-routing/mailing-update`

This document is a static reference for the contact-routing workspace used by support operations, address hygiene jobs, and confirmation-message routing. It contains sample fixtures, validation notes, and non-production contact records used for regression testing of mailing-address update flows. All names, addresses, email addresses, and phone numbers in this file are reserved examples for internal QA and training environments.

## Scenario fixture set: mailing update

The mailing update scenario validates four independent fields: customer name spelling, mailing address, confirmation email, and verification phone. The fixture rows below are intentionally similar so that parsers, routing rules, and agent-assist tools can be tested against near-neighbor values without relying on production customer data.

### Customer name spelling fixtures

The `customer_name_spelling` field stores spaced capital-letter sequences exactly as captured by the routing form. These values are not normalized into full names until the downstream profile service resolves the customer record.

| fixture_key | customer_name_spelling | routing_bucket | notes |
|---|---|---|---|
| spell_001 | M A R I A | standard | baseline five-letter spelling |
| spell_002 | T A Y L A | standard | vowel-neighbor spelling |
| spell_003 | T Y L E R | standard | five-letter spelling fixture |
| spell_004 | T Y L O R | standard | alternate vowel fixture |
| spell_005 | T I L E R | review | phonetic-neighbor spelling |
| spell_006 | K Y L E R | standard | initial-letter neighbor |
| spell_007 | T Y L A R | review | final-vowel neighbor |
| spell_008 | T Y L E N | standard | final-letter neighbor |
| spell_009 | T Y L E S | standard | plural-sounding neighbor |
| spell_010 | T Y L E E | review | repeated-vowel neighbor |
| spell_011 | T Y L E A | review | terminal-vowel neighbor |
| spell_012 | T Y L E D | standard | terminal-consonant neighbor |
| spell_013 | T Y L E K | standard | terminal-consonant neighbor |
| spell_014 | T Y L E M | standard | terminal-consonant neighbor |
| spell_015 | T Y L E N A | extended | six-letter spelling fixture |
| spell_016 | T Y L E R A | extended | six-letter spelling fixture |

### Mailing address fixtures

The `mailing_address` field is stored as a single formatted postal address string for the contact-routing layer. Address validation and canonicalization are handled later by the address service. Apartment labels are preserved as entered in the fixture to test unit parsing.

| fixture_key | mailing_address | region | validation_profile |
|---|---|---|---|
| addr_001 | 1717 Dovetail Lane, Apartment 2A, Chicago, IL 60618 | IL | apartment-unit |
| addr_002 | 1718 Dovetail Lane, Apartment 2A, Chicago, IL 60618 | IL | apartment-unit |
| addr_003 | 1719 Dovetail Lane, Apartment 2B, Chicago, IL 60618 | IL | apartment-unit |
| addr_004 | 1719 Dovetail Lane, Apartment 2A, Chicago, IL 60618 | IL | apartment-unit |
| addr_005 | 1719 Dovetail Lane, Apartment 3A, Chicago, IL 60618 | IL | apartment-unit |
| addr_006 | 1719 Dovetail Lane, Unit 2A, Chicago, IL 60618 | IL | unit-alias |
| addr_007 | 1719 Dovetail Lane, Apt 2A, Chicago, IL 60618 | IL | abbreviated-unit |
| addr_008 | 1719 Dovetail Lane, Apartment 2A, Chicago, IL 60619 | IL | zip-neighbor |
| addr_009 | 1719 Dovetail Lane, Apartment 2A, Chicago, IL 60617 | IL | zip-neighbor |
| addr_010 | 1719 Dovetail Lane, Apartment 2A, Cicero, IL 60618 | IL | city-neighbor |
| addr_011 | 1719 Dovetail Lane, Apartment 2A, Evanston, IL 60618 | IL | city-neighbor |
| addr_012 | 1719 Dovetail Avenue, Apartment 2A, Chicago, IL 60618 | IL | street-type-neighbor |
| addr_013 | 1719 Dovetail Court, Apartment 2A, Chicago, IL 60618 | IL | street-type-neighbor |
| addr_014 | 1719 Dove Tail Lane, Apartment 2A, Chicago, IL 60618 | IL | spacing-neighbor |
| addr_015 | 1719 Dovetail Lane, Apartment 2C, Chicago, IL 60618 | IL | apartment-unit |
| addr_016 | 1720 Dovetail Lane, Apartment 2A, Chicago, IL 60618 | IL | house-number-neighbor |

### Confirmation email fixtures

The `confirmation_email` field is used by the notification router after the mailing update is accepted. The domain `inbox-route.example.org` is reserved for non-production delivery tests and is configured to sink all outbound messages.

| fixture_key | confirmation_email | channel | bounce_policy |
|---|---|---|---|
| email_001 | tyler.a@inbox-route.example.org | email | sink |
| email_002 | tyler.b@inbox-route.example.org | email | sink |
| email_003 | tyler.c@inbox-route.example.org | email | sink |
| email_004 | taylor.b@inbox-route.example.org | email | sink |
| email_005 | tyler_b@inbox-route.example.org | email | sink |
| email_006 | tyler-b@inbox-route.example.org | email | sink |
| email_007 | tyler.b@inbox-routes.example.org | email | sink |
| email_008 | tyler.b@inboxroute.example.org | email | sink |
| email_009 | tyler.b@inbox-route.example.com | email | sink |
| email_010 | tyler.b@inbox-route.example.net | email | sink |
| email_011 | tyler.bb@inbox-route.example.org | email | sink |
| email_012 | tyler.b1@inbox-route.example.org | email | sink |
| email_013 | tyler.br@inbox-route.example.org | email | sink |
| email_014 | tyler.r@inbox-route.example.org | email | sink |
| email_015 | t.yler.b@inbox-route.example.org | email | sink |
| email_016 | tyler.b@notify-route.example.org | email | sink |

### Verification phone fixtures

The `verification_phone` field is stored in North American hyphenated format for the routing layer. SMS eligibility, carrier lookup, and voice fallback are evaluated by downstream services.

| fixture_key | verification_phone | verification_mode | region_hint |
|---|---|---|---|
| phone_001 | 207-555-0101 | sms | ME |
| phone_002 | 207-555-0102 | sms | ME |
| phone_003 | 207-555-0103 | sms | ME |
| phone_004 | 207-555-0104 | sms | ME |
| phone_005 | 207-555-0105 | sms | ME |
| phone_006 | 207-555-0106 | sms | ME |
| phone_007 | 207-555-0107 | sms | ME |
| phone_008 | 207-555-0108 | sms | ME |
| phone_009 | 207-555-0109 | sms | ME |
| phone_010 | 207-555-0110 | voice | ME |
| phone_011 | 207-555-0111 | voice | ME |
| phone_012 | 207-555-0112 | voice | ME |
| phone_013 | 207-555-0113 | voice | ME |
| phone_014 | 207-555-0114 | voice | ME |
| phone_015 | 207-555-0115 | voice | ME |
| phone_016 | 207-555-0116 | voice | ME |

## Routing behavior notes

Mailing update records enter the contact-routing service through the `mailing_update` scenario adapter. The adapter does not decide whether an address is deliverable. It only verifies that the required fields are present, assigns a routing bucket, and emits a normalized event envelope for the profile and notification services.

Required fields for this scenario:

- `customer_name_spelling`
- `mailing_address`
- `confirmation_email`
- `verification_phone`

The adapter preserves the original field strings in `raw_fields` and writes derived values into `routing_fields`. For example, the email domain is copied into `routing_fields.confirmation_domain`, while the phone area code is copied into `routing_fields.phone_area_code`. The original address line remains unchanged until the address service returns a canonical postal record.

## Fixture file layout

```text
contact-routing/
  mailing-update/
    README.md
    fixtures/
      mailing_update_cases.csv
      mailing_update_cases.jsonl
      mailing_update_expected_routes.json
    schemas/
      mailing_update_request.schema.json
      mailing_update_event.schema.json
    snapshots/
      notification_sink_snapshot.json
      address_validation_snapshot.json
```

## CSV column reference

The canonical CSV fixture uses the following columns in order:

| column | type | description |
|---|---|---|
| `fixture_key` | string | Stable identifier for the row |
| `customer_name_spelling` | string | Spaced capital-letter sequence |
| `mailing_address` | string | Single-line postal address |
| `confirmation_email` | string | Non-production confirmation destination |
| `verification_phone` | string | Hyphenated NANP phone number |
| `routing_bucket` | string | Initial routing bucket assigned by adapter |
| `validation_profile` | string | Address parsing profile hint |
| `verification_mode` | string | Preferred verification channel |

## Operational constraints

- Fixture values are static and may be referenced by automated tests, documentation examples, and local development scripts.
- The contact-routing layer treats all fixture rows as non-production data.
- Email delivery for `example.org`, `example.com`, and `example.net` fixture domains is disabled outside the notification sink.
- Phone numbers in the `555-0100` through `555-0199` range are reserved examples and are not dialed by integration tests.
- Address strings in this document are not evidence of real customer residency and are used only for parser and routing validation.

## Event envelope example

```json
{
  "scenario": "mailing_update",
  "source": "contact-routing",
  "raw_fields": {
    "customer_name_spelling": "M A R I A",
    "mailing_address": "1717 Dovetail Lane, Apartment 2A, Chicago, IL 60618",
    "confirmation_email": "tyler.a@inbox-route.example.org",
    "verification_phone": "207-555-0101"
  },
  "routing_fields": {
    "routing_bucket": "standard",
    "confirmation_domain": "inbox-route.example.org",
    "phone_area_code": "207",
    "address_region": "IL"
  }
}
```

## Maintenance notes

When fixture rows are added, the same value should be represented consistently across CSV, JSONL, and expected-route snapshots. The fixture key should remain stable once committed because downstream regression reports use it as the join key. Similar-looking values are intentional and support tests for transcription cleanup, form autofill, and contact verification routing.
