# Contact Routing Mailing Update Reference

Repository area: `ops/contact-routing/mailing-update/`  
Service owner: Customer Operations Platform  
Last reviewed: 2026-10-14

This document is a static reference for the mailing-update queue used by contact-routing agents and automated verification jobs. It contains sample routing records, validation fixtures, and notification endpoints used in non-production environments. The values below are maintained as deterministic fixtures for parser tests, address normalization checks, and confirmation-message rendering.

## Queue Context

The `mailing_update` scenario is used when an existing customer profile requires a postal mailing address change and a confirmation channel must be selected. The routing layer stores four independent fields for each fixture row:

- customer name spelling token sequence
- normalized mailing address
- confirmation email address
- verification phone number

The fixture rows are not production customer records. They are stable examples used by QA, speech-to-text evaluation, and contact-routing regression tests.

## Name Spelling Fixture Set

The following spelled sequences are accepted by the spelling normalizer for the mailing-update benchmark. Each sequence is stored with spaces between letters because the downstream transcript aligner compares token boundaries directly.

| fixture_key | spelled_sequence | notes |
|---|---|---|
| spell_001 | M A R I S O L | common seven-letter given name fixture |
| spell_002 | T A K E S H I | common seven-letter given name fixture |
| spell_003 | H A N A Y O S T | eight-letter surname-style fixture |
| spell_004 | L E O N A R D | common seven-letter given name fixture |
| spell_005 | S A M A N T H A | nine-letter given name fixture |
| spell_006 | K I R A N D E V | eight-letter compound fixture |
| spell_007 | N O R I K O S | seven-letter surname-style fixture |
| spell_008 | A M A R A N T | seven-letter surname-style fixture |
| spell_009 | D E V O N T E | seven-letter given name fixture |
| spell_010 | C A R M E L A | seven-letter given name fixture |
| spell_011 | R O S A L I E | seven-letter given name fixture |
| spell_012 | J U N I P E R | seven-letter given name fixture |
| spell_013 | E L I A N A S | seven-letter surname-style fixture |
| spell_014 | P A T R I C K | seven-letter given name fixture |
| spell_015 | V I O L E T A | seven-letter given name fixture |
| spell_016 | N A T A L I E | seven-letter given name fixture |

## Mailing Address Fixture Set

Address fixtures are formatted as single-line postal addresses after normalization. The address parser preserves street suffixes, suite labels, city, state abbreviation, and ZIP code. These examples intentionally include similar street names and suite numbers to exercise disambiguation in contact-routing transcripts.

| fixture_key | postal_address | region_bucket |
|---|---|---|
| addr_001 | 1842 Pinehurst Parkway, Suite 301, Chicago, IL 60618 | chicago_north |
| addr_002 | 3795 Pineholt Parkway, Suite 311, Chicago, IL 60618 | chicago_north |
| addr_003 | 3795 Pinecrest Parkway, Suite 211, Chicago, IL 60618 | chicago_north |
| addr_004 | 4120 Pine Hollow Parkway, Suite 315, Chicago, IL 60618 | chicago_north |
| addr_005 | 3795 Pineholt Avenue, Suite 311, Chicago, IL 60618 | chicago_north |
| addr_006 | 3795 Pineholt Parkway, Suite 113, Chicago, IL 60618 | chicago_north |
| addr_007 | 3795 Pineholt Parkway, Suite 311, Cicero, IL 60804 | chicago_west |
| addr_008 | 2806 Mapleford Drive, Unit 311, Chicago, IL 60618 | chicago_north |
| addr_009 | 3795 Pineholt Parkway, Suite 312, Chicago, IL 60618 | chicago_north |
| addr_010 | 3796 Pineholt Parkway, Suite 311, Chicago, IL 60618 | chicago_north |
| addr_011 | 3795 Pineholt Parkway, Suite 311, Chicago, IL 60619 | chicago_south |
| addr_012 | 9157 Pineholt Court, Suite 411, Chicago, IL 60618 | chicago_north |
| addr_013 | 3795 Pinehold Parkway, Suite 311, Chicago, IL 60618 | chicago_north |
| addr_014 | 3795 Pineholt Parkway, Floor 3, Chicago, IL 60618 | chicago_north |
| addr_015 | 6401 Ashland Terrace, Suite 311, Chicago, IL 60618 | chicago_north |
| addr_016 | 3795 Pineholt Parkway, Suite 311, Evanston, IL 60201 | north_suburban |

## Confirmation Email Fixture Set

The confirmation renderer uses the following email addresses for non-production delivery tests. Domains under `example.com` are reserved for documentation and test data. Local parts are intentionally similar to validate exact capture and routing.

| fixture_key | email_address | delivery_profile |
|---|---|---|
| email_001 | liohale@brightworks.example.com | brightworks_fixture |
| email_002 | liaohale@brightworks.example.com | brightworks_fixture |
| email_003 | lio.hale@brightworks.example.com | brightworks_fixture |
| email_004 | liohale@brightwork.example.com | brightwork_fixture |
| email_005 | liohale@brightworks.example.net | brightworks_fixture |
| email_006 | liohale@bright-works.example.com | brightworks_fixture |
| email_007 | liohale@brightworks-mail.example.com | brightworks_fixture |
| email_008 | liohale+confirm@brightworks.example.com | brightworks_fixture |
| email_009 | liohale@brightsworks.example.com | brightworks_fixture |
| email_010 | liohale@brightworks.example.org | brightworks_fixture |
| email_011 | liohale@brightworks-support.example.com | brightworks_fixture |
| email_012 | liohale@brightworks.example.co | brightworks_fixture |
| email_013 | liohale@brightworks2.example.com | brightworks_fixture |
| email_014 | liohale@brightworks.example-mail.com | brightworks_fixture |
| email_015 | liohale@brightworks.example.com.au | brightworks_fixture |
| email_016 | liohale@brightworks.example.us | brightworks_fixture |

## Verification Phone Fixture Set

Phone fixtures use North American Numbering Plan formatting with hyphens. The verification service stores the canonical display form exactly as shown. Adjacent numbers are included to test digit-level recognition and prevent accidental normalization to a nearby fixture.

| fixture_key | phone_number | verification_lane |
|---|---|---|
| phone_001 | 202-555-0101 | dc_test_lane |
| phone_002 | 202-555-0116 | dc_test_lane |
| phone_003 | 202-555-0120 | dc_test_lane |
| phone_004 | 202-555-0125 | dc_test_lane |
| phone_005 | 202-555-0126 | dc_test_lane |
| phone_006 | 202-555-0127 | dc_test_lane |
| phone_007 | 202-555-0136 | dc_test_lane |
| phone_008 | 202-555-0146 | dc_test_lane |
| phone_009 | 202-555-1026 | dc_test_lane |
| phone_010 | 202-556-0126 | dc_alt_lane |
| phone_011 | 212-555-0126 | ny_test_lane |
| phone_012 | 302-555-0126 | de_test_lane |
| phone_013 | 202-555-0162 | dc_test_lane |
| phone_014 | 202-555-0128 | dc_test_lane |
| phone_015 | 202-555-0196 | dc_test_lane |
| phone_016 | 202-555-0026 | dc_test_lane |

## Routing Record Shape

The mailing-update router consumes a compact JSON payload after transcript extraction. The fixture tables above are referenced by key in integration tests, while the payload stores the resolved values.

```json
{
  "scenario": "mailing_update",
  "queue": "contact_routing",
  "fields": {
    "customer_name_spelling": "<spelled_sequence>",
    "mailing_address": "<postal_address>",
    "confirmation_email": "<email_address>",
    "verification_phone": "<phone_number>"
  },
  "validation": {
    "address_normalization": "usps_single_line",
    "email_policy": "reserved_example_domain_allowed",
    "phone_format": "nanp_hyphenated"
  }
}
```

## Validation Notes

- Spelled sequences are compared after trimming repeated whitespace, but letter order is not corrected.
- Postal addresses are compared after punctuation normalization; suite and ZIP values remain mandatory.
- Email addresses are lowercased by the renderer only after exact fixture matching.
- Phone numbers must remain in `NPA-NXX-XXXX` display format for transcript scoring.
- Fixture keys are stable and may be referenced by automated benchmark manifests.

## Repository Layout

```text
ops/contact-routing/mailing-update/
├── README.md
├── fixtures/
│   ├── name_spelling.csv
│   ├── postal_addresses.csv
│   ├── confirmation_emails.csv
│   └── verification_phones.csv
├── schemas/
│   └── mailing_update_payload.schema.json
└── tests/
    ├── address_normalization.spec.ts
    ├── confirmation_rendering.spec.ts
    ├── phone_verification.spec.ts
    └── spelling_alignment.spec.ts
```

## Operational Ownership

The Customer Operations Platform team owns fixture stability for this scenario. Changes to any fixture value require a benchmark manifest update and a transcript-alignment review. Non-production delivery systems may load these values for rendering tests, but production contact records are never sourced from this document.
