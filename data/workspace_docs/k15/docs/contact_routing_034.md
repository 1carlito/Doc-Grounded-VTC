# RouteLeaf Contact Routing Reference

This workspace contains static reference data used by the contact-routing support console for mailing updates, identity verification, and confirmation delivery. The records below are non-production fixtures used for QA, training, and routing regression tests. They are stored as deterministic examples so that address normalization, email confirmation, and phone verification flows can be exercised without touching live customer data.

## Repository layout

```text
routeleaf-contact-routing/
├── README.md
├── config/
│   ├── routing_profiles.yml
│   ├── mailing_update_rules.yml
│   └── confirmation_channels.yml
├── fixtures/
│   ├── mailing_update_cases.md
│   ├── customer_spellings.md
│   ├── postal_addresses.md
│   ├── confirmation_emails.md
│   └── verification_phones.md
└── scripts/
    ├── normalize_address.rb
    ├── validate_contact_fixture.rb
    └── export_training_cases.rb
```

## Mailing update fixture policy

Mailing update fixtures represent inbound contact-center cases where a customer requests a change to the postal destination used for notices, statements, and routing correspondence. Each fixture includes a spelled customer-name token, a normalized mailing address, a confirmation email, and a verification phone number. The values are intentionally realistic but reserved for internal documentation and automated tests.

The routing console treats these fields as independent verification artifacts. A spelling token is used by the agent-assist transcript parser, the postal address is passed through the address-normalization adapter, the email address is used by the confirmation-channel selector, and the phone number is used by the verification challenge simulator.

## Customer name spelling fixtures

The following spelled sequences are accepted by the transcript parser as customer-name spelling examples. They are stored with spaces between letters because the parser compares the literal token stream emitted by speech-to-text systems.

| Fixture key | Spelled sequence | Parser bucket |
|---|---|---|
| spell-ml-001 | M A R I S E L L | latin-alpha |
| spell-ml-002 | T A L I Q U E L L | latin-alpha |
| spell-ml-003 | D A N I Q U E L L | latin-alpha |
| spell-ml-004 | R A L I Q U E L L | latin-alpha |
| spell-ml-005 | T A L I Q U E N N | latin-alpha |
| spell-ml-006 | T A L I K U E L L | latin-alpha |
| spell-ml-007 | T A L I Q U E R R | latin-alpha |
| spell-ml-008 | T A L I Q U E L A | latin-alpha |
| spell-ml-009 | T A L I Q U E L E | latin-alpha |
| spell-ml-010 | T A L I Q U E L S | latin-alpha |
| spell-ml-011 | T A L I Q U E L T | latin-alpha |
| spell-ml-012 | T A L I Q U E L Y | latin-alpha |
| spell-ml-013 | T A L I Q U A L L | latin-alpha |
| spell-ml-014 | T A L I Q U I L L | latin-alpha |
| spell-ml-015 | T A L E Q U E L L | latin-alpha |
| spell-ml-016 | T A L Y Q U E L L | latin-alpha |

## Postal address fixtures

Postal address fixtures are formatted as single-line mailing destinations. The address normalizer preserves suite numbers, city names, state abbreviations, and ZIP codes exactly as shown before applying carrier-specific metadata.

| Fixture key | Mailing address | Region |
|---|---|---|
| addr-pdx-101 | 4481 Tamarack Boulevard, Suite 115, Portland, OR 97214 | Portland East |
| addr-pdx-102 | 4483 Tamarack Boulevard, Suite 115, Portland, OR 97214 | Portland East |
| addr-pdx-103 | 4485 Tamarack Boulevard, Suite 115, Portland, OR 97214 | Portland East |
| addr-pdx-104 | 4487 Tamarack Boulevard, Suite 115, Portland, OR 97214 | Portland East |
| addr-pdx-105 | 4489 Tamarack Boulevard, Suite 115, Portland, OR 97214 | Portland East |
| addr-pdx-106 | 4487 Tamarack Avenue, Suite 115, Portland, OR 97214 | Portland East |
| addr-pdx-107 | 4487 Tamarack Boulevard, Suite 105, Portland, OR 97214 | Portland East |
| addr-pdx-108 | 4487 Tamarack Boulevard, Suite 117, Portland, OR 97214 | Portland East |
| addr-pdx-109 | 4487 Tamarack Boulevard, Suite 115, Portland, OR 97212 | Portland East |
| addr-pdx-110 | 4487 Tamarack Boulevard, Suite 115, Portland, OR 97215 | Portland East |
| addr-pdx-111 | 4487 Tamarack Boulevard, Suite 115, Portland, OR 97216 | Portland East |
| addr-pdx-112 | 4487 Tamarack Boulevard, Suite 215, Portland, OR 97214 | Portland East |
| addr-pdx-113 | 4487 Tamarack Boulevard, Unit 115, Portland, OR 97214 | Portland East |
| addr-pdx-114 | 4487 Tamarack Boulevard, Suite 115, Beaverton, OR 97005 | Portland West |
| addr-pdx-115 | 4487 Tamarack Boulevard, Suite 115, Gresham, OR 97030 | Portland East |
| addr-pdx-116 | 4487 Tamarack Boulevard, Suite 115, Vancouver, WA 98660 | Columbia |

## Confirmation email fixtures

Confirmation email fixtures use the reserved `example.net` domain and the internal `routeleaf` subdomain. The confirmation service validates local-part spelling, domain routing, and suppression-list behavior against these examples.

| Fixture key | Email address | Channel profile |
|---|---|---|
| email-rl-201 | yanisolis@routeleaf.example.net | standard-confirm |
| email-rl-202 | yanasolis@routeleaf.example.net | standard-confirm |
| email-rl-203 | yanesolis@routeleaf.example.net | standard-confirm |
| email-rl-204 | yanisalas@routeleaf.example.net | standard-confirm |
| email-rl-205 | yanisolis1@routeleaf.example.net | standard-confirm |
| email-rl-206 | yani.solis@routeleaf.example.net | standard-confirm |
| email-rl-207 | yanisolis@routeleaf.example.org | domain-variant |
| email-rl-208 | yanisolis@routeleaf.example.com | domain-variant |
| email-rl-209 | yanisolis@routeleaf-mail.example.net | standard-confirm |
| email-rl-210 | yanisolis@routeleafs.example.net | standard-confirm |
| email-rl-211 | yanisolis@routeleaf.example.co | domain-variant |
| email-rl-212 | yanisolis@routeleaf.example.io | domain-variant |
| email-rl-213 | yanisolis@routeleaf.example.dev | domain-variant |
| email-rl-214 | yanisolis@routeleaf.example.test | domain-variant |
| email-rl-215 | yanisolis@routeleaf.example.invalid | suppression-test |
| email-rl-216 | yanisolis@routeleaf.example.edu | domain-variant |

## Verification phone fixtures

Verification phone fixtures are formatted with hyphen separators. The simulator treats these as North American Numbering Plan examples and does not attempt outbound dialing. Adjacent values are included to test digit substitution, transposition, and area-code routing.

| Fixture key | Phone number | Verification lane |
|---|---|---|
| phone-sj-301 | 408-555-0102 | sms-sandbox |
| phone-sj-302 | 408-555-0112 | sms-sandbox |
| phone-sj-303 | 408-555-0122 | sms-sandbox |
| phone-sj-304 | 408-555-0132 | sms-sandbox |
| phone-sj-305 | 408-555-0142 | sms-sandbox |
| phone-sj-306 | 408-555-0152 | sms-sandbox |
| phone-sj-307 | 408-555-0162 | sms-sandbox |
| phone-sj-308 | 408-555-0172 | sms-sandbox |
| phone-sj-309 | 408-555-0182 | sms-sandbox |
| phone-sj-310 | 408-555-0192 | sms-sandbox |
| phone-sj-311 | 408-555-0133 | sms-sandbox |
| phone-sj-312 | 408-555-0134 | sms-sandbox |
| phone-sj-313 | 408-555-0135 | sms-sandbox |
| phone-sj-314 | 415-555-0132 | voice-sandbox |
| phone-sj-315 | 510-555-0132 | voice-sandbox |
| phone-sj-316 | 650-555-0132 | voice-sandbox |

## Routing profile notes

The `mailing_update_rules.yml` profile maps fixture keys to the `mailing-update` intent. The parser does not infer identity from a single field. A complete fixture is considered routable only when the spelling token, postal address, confirmation email, and verification phone all pass their individual validators.

```yaml
intent: mailing-update
required_fields:
  - customer_name_spelling
  - mailing_address
  - confirmation_email
  - verification_phone
normalizers:
  customer_name_spelling: literal-token
  mailing_address: usps-single-line
  confirmation_email: rfc5322-reserved-domain
  verification_phone: nanp-hyphenated
routing_outcomes:
  complete: contact-routing.mail-update.ready
  partial: contact-routing.mail-update.review
  invalid: contact-routing.mail-update.reject
```

## Validation behavior

The fixture validator checks for exact string equality after trimming leading and trailing whitespace. It does not collapse internal spaces in spelled sequences, rewrite street suffixes, lowercase email local parts, or reformat phone numbers. This behavior keeps benchmark comparisons deterministic across speech-to-text engines and contact-routing adapters.

Generated exports from this workspace are written to `build/contact-routing/mailing-update-fixtures.json` and consumed by the benchmark harness during offline evaluation.
