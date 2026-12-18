# Contact Routing Escalation Desk Reference

This workspace contains static reference material used by the support escalation desk for contact-routing incidents, callback verification, and service-address normalization. The records below are maintained as fixture data for routing simulations, QA review, and escalation handoff validation. Entries are not production customer records and are used to keep agent tooling, IVR routing, and CRM synchronization tests consistent across environments.

## Escalation Fixture Directory

The escalation fixture set is organized by scenario and includes customer-name spelling prompts, service-address examples, primary email identities, and callback-number routing samples. The same values may appear in CRM seed files, call-flow tests, and address-verification snapshots.

```text
contact-routing/
  escalation-desk/
    README.md
    fixtures/
      support_escalation_customers.yml
      support_escalation_addresses.yml
      support_escalation_contacts.yml
      support_escalation_callbacks.yml
    scripts/
      normalize-addresses.ts
      validate-callbacks.ts
      seed-routing-fixtures.ts
    reports/
      escalation-routing-matrix.md
      callback-verification-summary.md
```

## Customer Name Spelling Fixtures

The following spelled-name sequences are used by the speech capture and CRM matching tests. Each sequence is stored exactly as rendered so that transcription comparison, phonetic matching, and manual review screens use the same spacing convention.

| fixture_key | spelled_sequence | routing_note |
|---|---|---|
| cust_spell_001 | M A R I S A K E N T | standard customer-name spelling sample |
| cust_spell_002 | D A N I E L R O W E | standard customer-name spelling sample |
| cust_spell_003 | L E O N A H A R T | standard customer-name spelling sample |
| cust_spell_004 | P R I Y A V A L E | standard customer-name spelling sample |
| cust_spell_005 | S A M I R A N A S H | standard customer-name spelling sample |
| cust_spell_006 | T O B I A S G R A Y | standard customer-name spelling sample |
| cust_spell_007 | E L I S E M O R A N | standard customer-name spelling sample |
| cust_spell_008 | N A D I A C R U Z | standard customer-name spelling sample |
| cust_spell_009 | R A F A E L S O T O | standard customer-name spelling sample |
| cust_spell_010 | K I R A N P A T E L | standard customer-name spelling sample |
| cust_spell_011 | A M A R A L I N | standard customer-name spelling sample |
| cust_spell_012 | J U L I A N V E G A | standard customer-name spelling sample |
| cust_spell_013 | C A M I L A R E E D | standard customer-name spelling sample |
| cust_spell_014 | O M A R B E N T O N | standard customer-name spelling sample |
| cust_spell_015 | V I V I A N C H O | standard customer-name spelling sample |
| cust_spell_016 | H A N N A M I L E S | standard customer-name spelling sample |

## Service Address Normalization Fixtures

Address fixtures are used by the routing desk to validate service-region assignment, technician-zone lookup, and escalation ownership. The examples intentionally include suite numbers, plaza names, and Tucson ZIP codes to exercise address parsing and normalization behavior.

| address_id | service_address | region_bucket | normalized_status |
|---|---|---|---|
| addr_tuc_001 | 4288 Solace Plaza, Suite 12, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_002 | 4302 Solace Plaza, Suite 18, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_003 | 4314 Solace Plaza, Suite 90, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_004 | 4320 Solace Plaza, Suite 22, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_005 | 4336 Solace Plaza, Suite 24, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_006 | 4348 Solace Plaza, Suite 26, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_007 | 4360 Solace Plaza, Suite 28, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_008 | 4372 Solace Plaza, Suite 30, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_009 | 4384 Solace Plaza, Suite 32, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_010 | 4396 Solace Plaza, Suite 34, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_011 | 4408 Solace Plaza, Suite 36, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_012 | 4420 Solace Plaza, Suite 38, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_013 | 4432 Solace Plaza, Suite 40, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_014 | 4444 Solace Plaza, Suite 42, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_015 | 4456 Solace Plaza, Suite 44, Tucson, AZ 85719 | tucson-central | verified |
| addr_tuc_016 | 4468 Solace Plaza, Suite 46, Tucson, AZ 85719 | tucson-central | verified |

## Primary Email Identity Fixtures

The routing simulator uses these email identities to test CRM lookup, escalation ownership, and notification suppression. All addresses use the same fixture mail domain and are safe for non-production environments.

| contact_id | primary_email | crm_lookup_mode |
|---|---|---|
| email_001 | maya.chen@routingmail.example.com | exact |
| email_002 | leo.martin@routingmail.example.com | exact |
| email_003 | nina.ortiz@routingmail.example.com | exact |
| email_004 | priya.vale@routingmail.example.com | exact |
| email_005 | samir.nash@routingmail.example.com | exact |
| email_006 | elise.moran@routingmail.example.com | exact |
| email_007 | tobias.gray@routingmail.example.com | exact |
| email_008 | nadia.cruz@routingmail.example.com | exact |
| email_009 | rafael.soto@routingmail.example.com | exact |
| email_010 | kiran.patel@routingmail.example.com | exact |
| email_011 | amara.lin@routingmail.example.com | exact |
| email_012 | julian.vega@routingmail.example.com | exact |
| email_013 | camila.reed@routingmail.example.com | exact |
| email_014 | omar.benton@routingmail.example.com | exact |
| email_015 | vivian.cho@routingmail.example.com | exact |
| email_016 | hanna.miles@routingmail.example.com | exact |

## Callback Number Routing Fixtures

Callback numbers are reserved fixture values used by the escalation desk to validate outbound queue selection, retry windows, and caller-ID masking. The numbers below follow the same formatting convention used by the agent desktop.

| callback_id | callback_number | queue_profile | retry_policy |
|---|---|---|---|
| cb_001 | 858-555-0101 | west-support | standard |
| cb_002 | 858-555-0104 | west-support | standard |
| cb_003 | 858-555-0107 | west-support | standard |
| cb_004 | 858-555-0110 | west-support | standard |
| cb_005 | 858-555-0113 | west-support | standard |
| cb_006 | 858-555-0116 | west-support | standard |
| cb_007 | 858-555-0119 | west-support | standard |
| cb_008 | 858-555-0122 | west-support | standard |
| cb_009 | 858-555-0125 | west-support | standard |
| cb_010 | 858-555-0128 | west-support | standard |
| cb_011 | 858-555-0130 | west-support | standard |
| cb_012 | 858-555-0131 | west-support | standard |
| cb_013 | 858-555-0134 | west-support | standard |
| cb_014 | 858-555-0137 | west-support | standard |
| cb_015 | 858-555-0140 | west-support | standard |
| cb_016 | 858-555-0143 | west-support | standard |

## Escalation Handoff Fields

The support escalation workflow expects the following fields to be present in the handoff payload. Fixture values from the tables above are combined during automated tests to confirm that the routing engine can preserve customer spelling, address, email, and callback details without changing punctuation or spacing.

```yaml
handoff_schema:
  scenario: support_escalation
  required_fields:
    - customer_name_spelling
    - service_address
    - primary_email
    - callback_number
    - escalation_reason
    - routing_queue
    - agent_notes
  routing_defaults:
    queue: west-support-escalation
    priority: normal
    callback_window_minutes: 45
    address_region: tucson-central
```

## Validation Notes

The fixture loader treats spelled sequences as literal strings and does not collapse spaces between letters. Address normalization preserves suite numbers while standardizing city, state, and ZIP fields. Email matching is case-insensitive for lookup but stores the fixture value in lowercase. Callback numbers are compared after punctuation normalization, while the display layer keeps the hyphenated format shown in this document.

## Related Test Coverage

```text
spec/contact-routing/support-escalation/name-spelling.spec.ts
spec/contact-routing/support-escalation/address-normalization.spec.ts
spec/contact-routing/support-escalation/email-identity.spec.ts
spec/contact-routing/support-escalation/callback-routing.spec.ts
spec/contact-routing/support-escalation/handoff-payload.spec.ts
```

The escalation desk reference is versioned with the contact-routing repository and is intended to remain stable across benchmark runs unless fixture coverage changes require a coordinated update.
