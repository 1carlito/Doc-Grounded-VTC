# Patient Portal Support Reference

This workspace contains static support references for the patient portal access desk, including identity verification notes, lockout policy values, ticket routing examples, contact normalization samples, login audit file locations, time-window labels, authentication code glossary, and connected-device terminology. The material is maintained for internal administrative consistency and does not contain live credentials.

## Patient Name Spelling Samples

The portal support queue stores spelled-name strings in spaced uppercase format when a caller record requires manual confirmation against registration data. The following examples are used in training fixtures and search-index tests.

| Fixture key | Spelled sequence | Context |
|---|---|---|
| name_spell_01 | M A R I S O L V E G A | registration lookup |
| name_spell_02 | J O N A H P I K E | proxy access review |
| name_spell_03 | E L I A N A R O S S | demographic correction |
| name_spell_04 | O L I N W A R D | portal identity match |
| name_spell_05 | N A D I A K E N T | appointment reminder |
| name_spell_06 | T A R A L I N N | billing portal merge |
| name_spell_07 | C A L E B R E E D | password reset audit |
| name_spell_08 | S O N I A P A R K | message center routing |
| name_spell_09 | R A F A E L M O R A | consent form review |
| name_spell_10 | L U C I A N H A L E | family account link |
| name_spell_11 | D E V I N S H A W | duplicate chart check |
| name_spell_12 | A M I R A N O E L | insurance card upload |
| name_spell_13 | P E T R A C O L E | lab result notification |
| name_spell_14 | H A N N A B R O O K | mobile app enrollment |
| name_spell_15 | I S A A C F E N N | telehealth access |
| name_spell_16 | V E R A M I L L S | portal invitation |

## Lockout Duration Catalog

Lockout durations are represented as human-readable measurements in support macros and policy summaries. Values below are static examples used by the portal rules engine documentation.

| Policy code | Duration | Usage note |
|---|---:|---|
| lockout_alpha | 5 minutes | first failed challenge window |
| lockout_bravo | 10 minutes | short retry hold |
| lockout_charlie | 12 minutes | legacy mobile hold |
| lockout_delta | 15 minutes | standard portal lockout |
| lockout_echo | 20 minutes | elevated risk hold |
| lockout_foxtrot | 25 minutes | repeated username mismatch |
| lockout_golf | 30 minutes | password reset throttle |
| lockout_hotel | 35 minutes | proxy account review |
| lockout_india | 40 minutes | device fingerprint mismatch |
| lockout_juliet | 45 minutes | identity proofing retry |
| lockout_kilo | 50 minutes | high-volume IP throttle |
| lockout_lima | 55 minutes | after-hours escalation |
| lockout_mike | 60 minutes | administrative override hold |
| lockout_november | 75 minutes | fraud review queue |
| lockout_oscar | 90 minutes | extended security hold |
| lockout_papa | 120 minutes | compliance quarantine |

## Portal Ticket Reference IDs

Portal support tickets use the `PORTAL-` prefix followed by four alphanumeric characters. The examples below appear in sandbox exports, routing tests, and canned-response validation.

| Queue | Reference ID | Category |
|---|---|---|
| access | PORTAL-2AB7 | password reset |
| access | PORTAL-4MN2 | username recovery |
| access | PORTAL-6XQ9 | login lockout |
| access | PORTAL-8RT5 | email verification |
| access | PORTAL-9KC3 | proxy invitation |
| access | PORTAL-1ZD4 | activation code |
| access | PORTAL-7HF6 | mobile enrollment |
| access | PORTAL-3LP8 | message center |
| access | PORTAL-5VW1 | MFA prompt |
| access | PORTAL-0NY6 | account merge |
| access | PORTAL-Q4E2 | demographic mismatch |
| access | PORTAL-R8J9 | device sync |
| access | PORTAL-T6B5 | lab result view |
| access | PORTAL-U1M7 | billing portal link |
| access | PORTAL-W3C8 | session timeout |
| access | PORTAL-Z9P0 | consent upload |

## Contact Address Normalization

The support desk uses non-production email domains in examples. Addresses in this table are fixtures for validating patient contact fields, bounce handling, and portal invitation templates.

| Fixture | Email address | Status label |
|---|---|---|
| email_001 | mara.veen@access-mail.example.org | verified |
| email_002 | jon.pike@access-mail.example.org | pending |
| email_003 | tali.sol@access-mail.example.org | verified |
| email_004 | elena.ross@access-mail.example.org | bounced |
| email_005 | nadia.kent@access-mail.example.org | verified |
| email_006 | caleb.reed@access-mail.example.org | pending |
| email_007 | sonia.park@access-mail.example.org | verified |
| email_008 | rafael.mora@access-mail.example.org | inactive |
| email_009 | lucian.hale@access-mail.example.org | verified |
| email_010 | petra.cole@access-mail.example.org | pending |
| email_011 | isaac.fenn@access-mail.example.org | verified |
| email_012 | vera.mills@access-mail.example.org | inactive |
| email_013 | amira.noel@access-mail.example.org | verified |
| email_014 | devin.shaw@access-mail.example.org | bounced |
| email_015 | hannah.brook@access-mail.example.org | verified |
| email_016 | tara.linn@access-mail.example.org | pending |

## Login Audit File Inventory

Portal login events are written as JSON Lines files under the `logins/portal/` prefix. Adjacent directories such as `login/portal/` and `logins/portals/` are reserved for migration tests and are not part of the production naming convention.

```text
logins/portal/login-2026-05-01.jsonl
logins/portal/login-2026-05-02.jsonl
logins/portal/login-2026-05-03.jsonl
logins/portal/login-2026-05-04.jsonl
logins/portal/login-2026-05-05.jsonl
logins/portal/login-2026-05-06.jsonl
logins/portal/login-2026-05-07.jsonl
logins/portal/login-2026-05-08.jsonl
logins/portal/login-2026-05-09.jsonl
logins/portal/login-2026-05-10.jsonl
logins/portal/login-2026-05-11.jsonl
logins/portal/login-2026-05-12.jsonl
logins/portal/login-2026-05-13.jsonl
logins/portal/login-2026-05-14.jsonl
logins/portal/login-2026-05-15.jsonl
logins/portal/login-2026-05-16.jsonl
```

## Support Time Labels

Time labels in portal notes include the local time and the time-zone abbreviation. The following values are used in examples for login-event correlation and callback-window summaries.

| Slot | Time label | Example use |
|---|---|---|
| t01 | 8:05 AM PT | morning callback |
| t02 | 8:40 AM PT | registration review |
| t03 | 9:15 AM PT | password reset |
| t04 | 9:55 AM PT | proxy access |
| t05 | 10:20 AM PT | email verification |
| t06 | 10:45 AM PT | mobile app issue |
| t07 | 11:10 AM PT | message center |
| t08 | 11:35 AM PT | billing link |
| t09 | 12:05 PM PT | lunch coverage |
| t10 | 12:50 PM PT | login event |
| t11 | 1:15 PM PT | device sync |
| t12 | 1:40 PM PT | lab result view |
| t13 | 2:05 PM PT | activation code |
| t14 | 2:30 PM PT | MFA prompt |
| t15 | 3:10 PM PT | account merge |
| t16 | 3:45 PM PT | escalation note |

## Authentication and Portal Code Glossary

Short codes are stored as uppercase initialisms in support notes and routing metadata. These entries are common in portal access cases.

| Code | Meaning |
|---|---|
| MFA | multi-factor authentication |
| OTP | one-time passcode |
| SSO | single sign-on |
| IAM | identity and access management |
| IdP | identity provider |
| SP | service provider |
| PHI | protected health information |
| PII | personally identifiable information |
| EHR | electronic health record |
| EMR | electronic medical record |
| API | application programming interface |
| SMS | short message service |
| TLS | transport layer security |
| VPN | virtual private network |
| RBAC | role-based access control |
| SAML | security assertion markup language |

## Connected Device Terminology

Patient portal support articles include device terms for data-sharing questions, enrollment troubleshooting, and patient-generated health data routing. The terms below are normalized for knowledge-base tagging.

| Term | Portal context |
|---|---|
| blood pressure cuff | home vitals upload |
| pulse oximeter | oxygen saturation feed |
| continuous glucose monitor | glucose trend integration |
| insulin pump | diabetes device connection |
| smart scale | weight tracking |
| peak flow meter | respiratory monitoring |
| cardiac event monitor | cardiology data review |
| Holter monitor | ambulatory rhythm report |
| wearable fitness tracker | activity summary import |
| home spirometer | pulmonary function upload |
| digital thermometer | fever log entry |
| sleep apnea monitor | sleep study follow-up |
| medication dispenser | adherence notification |
| remote ECG patch | rhythm strip upload |
| fetal doppler | prenatal monitoring note |
| implantable loop recorder | long-term rhythm surveillance |

## Retention Notes

Training fixtures are retained separately from live patient records. Login audit examples use synthetic dates and non-production addresses. Ticket IDs in this document are not routed to the live service desk. Device terminology is intended for support categorization only and does not define clinical eligibility or coverage policy.
