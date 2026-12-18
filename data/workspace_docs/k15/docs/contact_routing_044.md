# Contact Routing Escalation Desk Reference

This workspace contains static reference material used by the support escalation desk for contact-routing incidents, callback verification, and service-address normalization. The records below are synthetic training fixtures used by routing QA, escalation triage, and CRM synchronization tests. They are not production customer records.

## Repository Layout

```text
contact-routing-escalation/
├── README.md
├── fixtures/
│   ├── escalation_roster.md
│   ├── service_addresses.md
│   ├── primary_emails.md
│   └── callback_numbers.md
├── routing/
│   ├── escalation_rules.yaml
│   ├── queue_weights.yaml
│   └── callback_windows.yaml
└── scripts/
    ├── normalize-addresses.ts
    ├── validate-contact-fixtures.ts
    └── export-routing-snapshot.ts
```

## Escalation Roster Spelling Fixtures

The following spelled-name fixtures are used when validating agent transcription, CRM search fallback, and escalation ownership matching. Each entry is stored as a spaced uppercase sequence to match the legacy phonetic-spelling field in the routing console.

| Fixture ID | Spelled customer name | Escalation lane | Notes |
|---|---|---|---|
| SPN-4401 | M A R I N K E L L O | billing-support | legacy account alias |
| SPN-4402 | T E S S A V O R N E | technical-support | duplicate surname check |
| SPN-4403 | J U L I A N R E E D S | retention | short-name collision |
| SPN-4404 | O R L A P R Y C E | priority-support | escalation spelling fixture |
| SPN-4405 | N O R A H P R I C E | priority-support | near-match surname |
| SPN-4406 | A L E X I S C R A N E | onboarding | CRM import fixture |
| SPN-4407 | D A R I A S L O A N E | technical-support | queue transfer fixture |
| SPN-4408 | C A L E B R O W A N | billing-support | callback verification |
| SPN-4409 | E L I S A M O R R O W | retention | renewal escalation |
| SPN-4410 | P A U L A K E A T O N | priority-support | account merge fixture |
| SPN-4411 | R E N E E C A R V E R | onboarding | address normalization |
| SPN-4412 | S I M O N B L A I R E | technical-support | outage escalation |
| SPN-4413 | L I N A H A R P E R | billing-support | invoice dispute |
| SPN-4414 | V I C T O R H A L E Y | retention | cancellation save |
| SPN-4415 | A M I R A D E L A N E Y | priority-support | VIP routing fixture |
| SPN-4416 | G R A N T M E R C E R | onboarding | provisioning fixture |

## Service Address Normalization Fixtures

Address fixtures are formatted as single-line postal addresses for the routing address parser. Suite identifiers, city names, state abbreviations, and ZIP codes are intentionally varied to exercise normalization and duplicate-detection behavior.

| Address ID | Service address | Region bucket | Parser expectation |
|---|---|---|---|
| ADR-2201 | 1842 Amber Ridge, Suite 4A, Dallas, TX 75204 | north-texas | suite retained |
| ADR-2202 | 5698 Cobalt Loop, Suite 8B, Dallas, TX 75206 | north-texas | suite retained |
| ADR-2203 | 5702 Cobalt Loop, Suite 8C, Dallas, TX 75206 | north-texas | adjacent suite |
| ADR-2204 | 6110 Cedar Bend, Unit 12, Austin, TX 78731 | central-texas | unit retained |
| ADR-2205 | 9021 Silver Creek, Floor 3, Plano, TX 75024 | north-texas | floor retained |
| ADR-2206 | 4430 Maple Hollow, Suite 2D, Irving, TX 75038 | north-texas | suite retained |
| ADR-2207 | 1287 Briar Gate, Apt 6, Fort Worth, TX 76107 | north-texas | apartment retained |
| ADR-2208 | 7754 Indigo Pass, Suite 10A, Houston, TX 77056 | gulf-texas | suite retained |
| ADR-2209 | 3196 Quartz Meadow, Unit 5B, San Antonio, TX 78209 | south-texas | unit retained |
| ADR-2210 | 2468 Laurel Trace, Suite 1C, Richardson, TX 75080 | north-texas | suite retained |
| ADR-2211 | 8305 Garnet Crossing, Suite 7F, Garland, TX 75044 | north-texas | suite retained |
| ADR-2212 | 4920 Willow Crest, Apt 14, Denton, TX 76201 | north-texas | apartment retained |
| ADR-2213 | 1006 Harbor Point, Suite 9E, Frisco, TX 75034 | north-texas | suite retained |
| ADR-2214 | 6571 Copper Field, Unit 3A, McKinney, TX 75070 | north-texas | unit retained |
| ADR-2215 | 2884 Slate Terrace, Suite 11D, Arlington, TX 76011 | north-texas | suite retained |
| ADR-2216 | 7319 Opal Springs, Floor 2, Addison, TX 75001 | north-texas | floor retained |

## Primary Email Fixtures

The escalation desk uses these email fixtures for identity confirmation, notification routing, and CRM contact-card reconciliation. All addresses use the reserved internal benchmark domain and are safe for automated tests.

| Contact ID | Primary email | Queue affinity | Verification state |
|---|---|---|---|
| EML-3101 | marcus.reed@contact-routing.example.net | billing-support | verified |
| EML-3102 | priya.nolan@contact-routing.example.net | technical-support | verified |
| EML-3103 | hanna.choi@contact-routing.example.net | priority-support | verified |
| EML-3104 | elena.price@contact-routing.example.net | retention | pending |
| EML-3105 | victor.hale@contact-routing.example.net | onboarding | verified |
| EML-3106 | simon.blair@contact-routing.example.net | technical-support | verified |
| EML-3107 | amira.delaney@contact-routing.example.net | priority-support | verified |
| EML-3108 | grant.mercer@contact-routing.example.net | onboarding | pending |
| EML-3109 | julian.reeds@contact-routing.example.net | retention | verified |
| EML-3110 | tessa.vorne@contact-routing.example.net | technical-support | verified |
| EML-3111 | caleb.rowan@contact-routing.example.net | billing-support | pending |
| EML-3112 | daria.sloane@contact-routing.example.net | technical-support | verified |
| EML-3113 | lina.harper@contact-routing.example.net | billing-support | verified |
| EML-3114 | renee.carver@contact-routing.example.net | onboarding | verified |
| EML-3115 | paula.keaton@contact-routing.example.net | priority-support | pending |
| EML-3116 | elisa.morrow@contact-routing.example.net | retention | verified |

## Callback Number Fixtures

Callback numbers are stored in NANP hyphenated format for routing tests. The fixture set includes adjacent exchanges and similar endings to validate exact-match behavior in escalation notes and callback scheduling.

| Callback ID | Callback number | Time-zone bucket | Callback policy |
|---|---|---|---|
| CBN-5101 | 214-555-0186 | central | standard |
| CBN-5102 | 469-555-0128 | central | standard |
| CBN-5103 | 972-555-0194 | central | priority |
| CBN-5104 | 719-555-0142 | mountain | priority |
| CBN-5105 | 719-555-0143 | mountain | standard |
| CBN-5106 | 720-555-0142 | mountain | standard |
| CBN-5107 | 303-555-0175 | mountain | priority |
| CBN-5108 | 512-555-0169 | central | standard |
| CBN-5109 | 817-555-0117 | central | standard |
| CBN-5110 | 682-555-0136 | central | priority |
| CBN-5111 | 713-555-0158 | central | standard |
| CBN-5112 | 281-555-0104 | central | standard |
| CBN-5113 | 210-555-0181 | central | priority |
| CBN-5114 | 806-555-0122 | central | standard |
| CBN-5115 | 915-555-0199 | mountain | standard |
| CBN-5116 | 970-555-0164 | mountain | priority |

## Routing Snapshot Fields

Escalation snapshots exported from this workspace use the following field order:

```yaml
snapshot_fields:
  - fixture_id
  - spelled_customer_name
  - service_address
  - primary_email
  - callback_number
  - escalation_lane
  - queue_affinity
  - verification_state
  - callback_policy
  - parser_expectation
```

## Validation Notes

The fixture validator checks that spelled-name sequences contain only uppercase letters separated by single spaces, service addresses include city and state tokens, email addresses remain under `contact-routing.example.net`, and callback numbers match the `NXX-555-01XX` benchmark pattern. The validator also confirms that no fixture row is marked as production data and that all escalation lanes map to a configured queue in `routing/escalation_rules.yaml`.

## Queue Mapping Reference

| Escalation lane | Default queue | Overflow queue | SLA class |
|---|---|---|---|
| billing-support | cr-billing-l1 | cr-billing-l2 | standard |
| technical-support | cr-tech-l1 | cr-tech-l2 | standard |
| priority-support | cr-priority-l1 | cr-priority-l2 | expedited |
| retention | cr-retention-l1 | cr-retention-l2 | standard |
| onboarding | cr-onboarding-l1 | cr-onboarding-l2 | standard |

## Fixture Export Metadata

```yaml
fixture_pack: contact-routing-escalation-support
scenario: support_escalation
owner_team: routing-quality
last_schema_review: 2026-01-14
retention_class: synthetic-training
crm_sync_mode: dry-run
```
