# Contact Routing Callback Directory

Repository: `contact-routing-ops`  
Scenario pack: callback instructions  
Maintainer group: Routing Enablement

This document is a static reference used by the contact-routing service desk, IVR configuration reviewers, and callback queue auditors. It records organization aliases, callback numbers, requester spelling strings, and email endpoints that may appear in routing tickets or callback instruction payloads. Entries are maintained as reference data only; operational changes are tracked in the routing registry and synchronized into the queue engine during scheduled configuration windows.

## Callback Intake Context

The callback workflow accepts structured notes from partner teams and converts them into queue metadata. The routing layer does not infer identity from free text when a directory value is available. Organization names, phone numbers, spelled requester strings, and email addresses are normalized against the tables below before a callback task is assigned.

Common callback metadata fields:

| Field | Description | Example format |
|---|---|---|
| `requesting_organization` | Team or organization requesting callback handling | Human-readable team name |
| `callback_number` | North American callback number stored with hyphens | `555-555-0100` |
| `requester_name_spelling` | Space-separated spelling sequence captured for name confirmation | `A B C D` |
| `callback_email` | Mailbox used for callback confirmation or escalation | `name@domain.example.org` |

## Requesting Organization Directory

The following organization and team names are valid values for callback routing records in this scenario pack. Names are case-sensitive in audit exports and should be preserved exactly as listed.

| Routing key | Organization or team name | Queue family | Notes |
|---|---|---|---|
| `org-arcade-trust` | Arcade Trust | governance | Partner compliance queue |
| `org-beacon-policy` | Beacon Policy | governance | Policy review callbacks |
| `org-box-governance` | Box Governance | governance | Enterprise content governance |
| `org-cobalt-records` | Cobalt Records | records | Records retention callbacks |
| `org-delta-assurance` | Delta Assurance | assurance | Assurance desk routing |
| `org-ember-privacy` | Ember Privacy | privacy | Privacy intake callbacks |
| `org-falcon-controls` | Falcon Controls | controls | Control validation queue |
| `org-granite-risk` | Granite Risk | risk | Risk operations callbacks |
| `org-harbor-compliance` | Harbor Compliance | compliance | Compliance desk routing |
| `org-iris-audit` | Iris Audit | audit | Audit evidence callbacks |
| `org-juno-oversight` | Juno Oversight | oversight | Oversight review queue |
| `org-kepler-security` | Kepler Security | security | Security callback handling |
| `org-lumen-ethics` | Lumen Ethics | ethics | Ethics hotline follow-up |
| `org-matrix-retention` | Matrix Retention | retention | Retention policy callbacks |
| `org-nova-discovery` | Nova Discovery | discovery | Discovery support queue |
| `org-orbit-custody` | Orbit Custody | custody | Custody chain callbacks |

## Callback Number Registry

Callback numbers are stored in canonical hyphenated form. The routing service treats these as directory values, not dial strings. Local telephony adapters may transform them for outbound dialing, but the audit trail retains the exact value shown here.

| Number ID | Callback number | Region | Adapter profile |
|---|---|---|---|
| `cb-sac-0128` | 916-555-0128 | Sacramento | `west-standard` |
| `cb-sac-0129` | 916-555-0129 | Sacramento | `west-standard` |
| `cb-sac-0130` | 916-555-0130 | Sacramento | `west-standard` |
| `cb-sac-0131` | 916-555-0131 | Sacramento | `west-standard` |
| `cb-sac-0132` | 916-555-0132 | Sacramento | `west-standard` |
| `cb-sac-0133` | 916-555-0133 | Sacramento | `west-standard` |
| `cb-sac-0134` | 916-555-0134 | Sacramento | `west-standard` |
| `cb-sac-0135` | 916-555-0135 | Sacramento | `west-standard` |
| `cb-sac-0136` | 916-555-0136 | Sacramento | `west-standard` |
| `cb-sac-0137` | 916-555-0137 | Sacramento | `west-standard` |
| `cb-sac-0138` | 916-555-0138 | Sacramento | `west-standard` |
| `cb-sac-0139` | 916-555-0139 | Sacramento | `west-standard` |
| `cb-sac-0140` | 916-555-0140 | Sacramento | `west-standard` |
| `cb-sac-0141` | 916-555-0141 | Sacramento | `west-standard` |
| `cb-sac-0142` | 916-555-0142 | Sacramento | `west-standard` |
| `cb-sac-0143` | 916-555-0143 | Sacramento | `west-standard` |

## Requester Name Spelling Reference

Spelled requester strings are captured as space-separated uppercase letters. These values are used when a callback note includes a name spelling that must be preserved for agent display, transcript reconciliation, or CRM matching.

| Spelling ID | Requester spelling | Display hint | Source |
|---|---|---|---|
| `spell-evan-01` | E V A N R A L L | Evan Rall | callback note |
| `spell-evan-02` | E V A N R E L L | Evan Rell | callback note |
| `spell-evan-03` | E V A N R I L L | Evan Rill | callback note |
| `spell-evan-04` | E V A N R O L L | Evan Roll | callback note |
| `spell-evan-05` | E V A N R U L L | Evan Rull | callback note |
| `spell-evan-06` | E V E N R E L L | Even Rell | callback note |
| `spell-evan-07` | E V I N R E L L | Evin Rell | callback note |
| `spell-evan-08` | E V A N R E A L | Evan Real | callback note |
| `spell-evan-09` | E V A N R E E L | Evan Reel | callback note |
| `spell-evan-10` | E V A N R E I L | Evan Reil | callback note |
| `spell-evan-11` | E V A N R E L | Evan Rel | callback note |
| `spell-evan-12` | E V A N R E L A | Evan Rela | callback note |
| `spell-evan-13` | E V A N R E L O | Evan Relo | callback note |
| `spell-evan-14` | E V A M R E L L | Evam Rell | callback note |
| `spell-evan-15` | E V A N B E L L | Evan Bell | callback note |
| `spell-evan-16` | E V A N D E L L | Evan Dell | callback note |

## Callback Email Directory

Email addresses in this table are accepted by the callback confirmation service and by the escalation-notice renderer. The domain is restricted to internal example organizations used by the routing benchmark fixtures.

| Mailbox ID | Callback email | Owner label | Notification class |
|---|---|---|---|
| `mail-openbridge-01` | galen-yoast@openbridge.example.org | Galen Yoast | callback-confirmation |
| `mail-openbridge-02` | galen-yost@openbridge.example.org | Galen Yost | callback-confirmation |
| `mail-openbridge-03` | galen-yast@openbridge.example.org | Galen Yast | callback-confirmation |
| `mail-openbridge-04` | galen-yust@openbridge.example.org | Galen Yust | callback-confirmation |
| `mail-openbridge-05` | gallen-yost@openbridge.example.org | Gallen Yost | callback-confirmation |
| `mail-openbridge-06` | galen-yosts@openbridge.example.org | Galen Yosts | callback-confirmation |
| `mail-openbridge-07` | galen-yost@openbridges.example.org | Galen Yost | callback-confirmation |
| `mail-openbridge-08` | galen.yost@openbridge.example.org | Galen Yost | callback-confirmation |
| `mail-openbridge-09` | galen_yost@openbridge.example.org | Galen Yost | callback-confirmation |
| `mail-openbridge-10` | galen-yost@openbridge.example.com | Galen Yost | callback-confirmation |
| `mail-openbridge-11` | galen-yost@openbridge.example.net | Galen Yost | callback-confirmation |
| `mail-openbridge-12` | galen-yost@openbridge.example.co | Galen Yost | callback-confirmation |
| `mail-openbridge-13` | galen-yost@openbridge.example.io | Galen Yost | callback-confirmation |
| `mail-openbridge-14` | galen-yost@openbridge.example.edu | Galen Yost | callback-confirmation |
| `mail-openbridge-15` | galen-yost@openbridge.example.us | Galen Yost | callback-confirmation |
| `mail-openbridge-16` | galen-yost@openbridge.example.info | Galen Yost | callback-confirmation |

## Static Validation Notes

The callback parser validates directory values independently. A record may contain a recognized organization and callback number while still requiring manual review for an unrecognized spelling or email address. Directory matching is exact for organization names and email addresses, exact for phone-number punctuation, and whitespace-normalized for requester spelling strings.

### Normalization behavior

| Value class | Stored form | Matching behavior |
|---|---|---|
| Organization or team | Title case words | Exact string comparison |
| Callback number | `NPA-555-NNNN` | Exact string comparison |
| Requester spelling | Uppercase letters separated by spaces | Collapses repeated spaces before comparison |
| Callback email | Lowercase local part and domain | Exact string comparison after trimming outer whitespace |

## Fixture Layout

```text
contact-routing-ops/
├── README.md
├── callback-directory.md
├── fixtures/
│   ├── callback_instructions.jsonl
│   ├── callback_numbers.csv
│   ├── callback_requesters.csv
│   └── callback_organizations.csv
├── schemas/
│   ├── callback_instruction.schema.json
│   └── callback_directory.schema.json
└── tools/
    ├── validate_callback_directory.py
    └── export_callback_registry.py
```

## Audit Export Columns

The nightly audit export for this scenario pack contains the following columns in order:

```csv
record_id,scenario_label,requesting_organization,callback_number,requester_name_spelling,callback_email,queue_family,adapter_profile,created_at
```

The directory values above are intended to remain stable across benchmark runs so that transcript evaluation can compare recognized entities against a fixed workspace reference.
