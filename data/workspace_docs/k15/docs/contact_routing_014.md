# Contact Routing Escalation Desk Reference

Repository: `contact-routing-ops`  
Scenario pack: support escalation  
Maintainer group: CX Routing Enablement

This static reference is used by escalation coordinators, QA reviewers, and routing analysts when validating customer identity fields captured during support handoffs. The entries below are synthetic workspace fixtures used for routing tests, queue simulations, and address normalization checks. They are not production customer records.

## Fixture Set: Name Spelling Tokens

The following spelled-name sequences are maintained as canonical fixtures for agent transcription, IVR fallback, and escalation note matching. Each sequence is stored with spaces between letters to mirror the normalized routing payload format.

| Fixture key | Spelled sequence | Routing note |
|---|---|---|
| spell-fixture-041 | A L I N D R A V E | standard surname spelling fixture |
| spell-fixture-042 | M A R C E L L O N | long-form given-name fixture |
| spell-fixture-043 | T H E R O N I C A | phonetic ambiguity fixture |
| spell-fixture-044 | B R I A N N E T T | repeated consonant fixture |
| spell-fixture-045 | C A S S I O P E R | queue note comparison fixture |
| spell-fixture-046 | E V A N Q U E L L | escalation identity fixture |
| spell-fixture-047 | D A R I E L L O S | agent correction fixture |
| spell-fixture-048 | N O V A L I S S A | callback verification fixture |
| spell-fixture-049 | R E M I N G T O N E | CRM merge review fixture |
| spell-fixture-050 | S A B R I E L L A | duplicate-contact fixture |
| spell-fixture-051 | K E L V A N D R A | IVR spelling fallback fixture |
| spell-fixture-052 | L O R E N Z I A N | manual escalation fixture |
| spell-fixture-053 | P A X T O N E L L | support appeal fixture |
| spell-fixture-054 | V I V I A N N O R | routing transcript fixture |
| spell-fixture-055 | G A B R I E L L E | name-token regression fixture |
| spell-fixture-056 | H A R M O N I Q U E | uncommon suffix fixture |

## Fixture Set: Service Addresses

Address fixtures are formatted as single-line postal addresses for the routing normalizer. Unit identifiers are intentionally varied to exercise apartment, suite, and unit parsing. ZIP codes remain within Arizona test ranges used by the support escalation sandbox.

| Address ID | Service address | Normalization profile |
|---|---|---|
| addr-az-2101 | 2214 Grayfen Loop, Unit L2, Tucson, AZ 85701 | loop-unit baseline |
| addr-az-2102 | 2220 Grayfen Loop, Unit L3, Tucson, AZ 85701 | adjacent unit fixture |
| addr-az-2103 | 2238 Grayfen Loop, Unit L4, Tucson, AZ 85701 | escalation service fixture |
| addr-az-2104 | 2246 Grayfen Loop, Unit L5, Tucson, AZ 85701 | sequential unit fixture |
| addr-az-2105 | 2252 Grayfen Loop, Unit M1, Tucson, AZ 85701 | unit-letter transition fixture |
| addr-az-2106 | 2268 Grayfen Loop, Unit M2, Tucson, AZ 85701 | loop continuation fixture |
| addr-az-2107 | 2274 Grayfen Loop, Unit M3, Tucson, AZ 85701 | address parser fixture |
| addr-az-2108 | 2280 Grayfen Loop, Unit N1, Tucson, AZ 85701 | unit normalization fixture |
| addr-az-2109 | 2296 Grayfen Loop, Unit N2, Tucson, AZ 85701 | escalation queue fixture |
| addr-az-2110 | 2302 Grayfen Loop, Unit N3, Tucson, AZ 85701 | CRM address fixture |
| addr-az-2111 | 2318 Grayfen Loop, Unit P1, Tucson, AZ 85701 | postal validation fixture |
| addr-az-2112 | 2324 Grayfen Loop, Unit P2, Tucson, AZ 85701 | serviceability fixture |
| addr-az-2113 | 2330 Grayfen Loop, Unit P3, Tucson, AZ 85701 | dispatch hold fixture |
| addr-az-2114 | 2346 Grayfen Loop, Unit Q1, Tucson, AZ 85701 | appeal routing fixture |
| addr-az-2115 | 2352 Grayfen Loop, Unit Q2, Tucson, AZ 85701 | duplicate address fixture |
| addr-az-2116 | 2368 Grayfen Loop, Unit Q3, Tucson, AZ 85701 | final parser fixture |

## Fixture Set: Primary Email Addresses

Email fixtures use the reserved `example.net` namespace and the mailbox-route subdomain. Plus-addressing is included because escalation appeals often preserve tags from intake forms, billing disputes, and account recovery flows.

| Contact fixture | Primary email | Use case |
|---|---|---|
| email-fixture-301 | ellen.cho+aintake@mailbox-route.example.net | intake tag fixture |
| email-fixture-302 | ellen.cho+areview@mailbox-route.example.net | review tag fixture |
| email-fixture-303 | ellen.cho+adispute@mailbox-route.example.net | dispute tag fixture |
| email-fixture-304 | ellen.cho+acallback@mailbox-route.example.net | callback tag fixture |
| email-fixture-305 | ellen.cho+averify@mailbox-route.example.net | verification tag fixture |
| email-fixture-306 | ellen.cho+aappeal@mailbox-route.example.net | appeal tag fixture |
| email-fixture-307 | ellen.cho+aresolve@mailbox-route.example.net | resolution tag fixture |
| email-fixture-308 | ellen.cho+areopen@mailbox-route.example.net | reopen tag fixture |
| email-fixture-309 | ellen.cho+abilling@mailbox-route.example.net | billing tag fixture |
| email-fixture-310 | ellen.cho+acredit@mailbox-route.example.net | credit tag fixture |
| email-fixture-311 | ellen.cho+aservice@mailbox-route.example.net | service tag fixture |
| email-fixture-312 | ellen.cho+arouting@mailbox-route.example.net | routing tag fixture |
| email-fixture-313 | ellen.cho+apriority@mailbox-route.example.net | priority tag fixture |
| email-fixture-314 | ellen.cho+amanual@mailbox-route.example.net | manual review tag fixture |
| email-fixture-315 | ellen.cho+ahandoff@mailbox-route.example.net | handoff tag fixture |
| email-fixture-316 | ellen.cho+aclosure@mailbox-route.example.net | closure tag fixture |

## Fixture Set: Callback Numbers

Callback numbers are reserved North American test numbers. They are grouped by routing lane so that QA can compare callback capture, redial suppression, and escalation ownership without using live subscriber data.

| Phone fixture | Callback number | Lane |
|---|---|---|
| phone-fixture-501 | 720-555-0101 | Denver escalation lane A |
| phone-fixture-502 | 720-555-0102 | Denver escalation lane A |
| phone-fixture-503 | 720-555-0103 | Denver escalation lane A |
| phone-fixture-504 | 720-555-0104 | Denver escalation lane A |
| phone-fixture-505 | 720-555-0105 | Denver escalation lane B |
| phone-fixture-506 | 720-555-0106 | Denver escalation lane B |
| phone-fixture-507 | 720-555-0107 | Denver escalation lane B |
| phone-fixture-508 | 720-555-0108 | Denver escalation lane B |
| phone-fixture-509 | 720-555-0109 | Denver escalation lane C |
| phone-fixture-510 | 720-555-0110 | Denver escalation lane C |
| phone-fixture-511 | 720-555-0111 | Denver escalation lane C |
| phone-fixture-512 | 720-555-0112 | Denver escalation lane C |
| phone-fixture-513 | 720-555-0113 | Denver escalation lane D |
| phone-fixture-514 | 720-555-0114 | Denver escalation lane D |
| phone-fixture-515 | 720-555-0115 | Denver escalation lane D |
| phone-fixture-516 | 720-555-0116 | Denver escalation lane D |

## Escalation Routing Notes

Support escalation fixtures are loaded into the sandbox contact router through the nightly seed job. The router treats name spelling, service address, primary email, and callback number as independent match dimensions. A fixture may be used to test exact-match routing, partial-match routing, or conflict resolution when one field differs from the intake payload.

The escalation desk uses the following static matching priorities in the sandbox:

1. Active appeal marker on the contact fixture.
2. Exact service address match after postal normalization.
3. Primary email match including plus-address tag.
4. Callback number match after punctuation normalization.
5. Spelled-name sequence match after whitespace normalization.

## Data Handling Constraints

- Fixture values are synthetic and must remain within reserved domains, reserved phone ranges, or non-production address sets.
- Plus-address tags are preserved in routing logs because they identify the intake source.
- Unit identifiers are not stripped during address comparison.
- Spelled sequences are stored as uppercase letters separated by single spaces.
- Callback numbers are stored in hyphenated format for desk review exports.

## Related Workspace Files

```text
contact-routing-ops/
  README.md
  fixtures/
    support-escalation-names.csv
    support-escalation-addresses.csv
    support-escalation-emails.csv
    support-escalation-phones.csv
  routing/
    escalation-priority.yaml
    appeal-lane-map.yaml
    callback-normalization.yaml
  qa/
    transcript-field-audit.md
    sandbox-seed-checklist.md
```

## Revision Log

| Date | Change |
|---|---|
| 2026-01-08 | Added plus-addressing fixtures for appeal and handoff routing. |
| 2026-01-15 | Expanded Grayfen Loop unit coverage for Tucson sandbox normalization. |
| 2026-01-22 | Aligned Denver callback fixtures with escalation lane labels. |
| 2026-02-02 | Added spelled-name fixtures for whitespace normalization regression tests. |
