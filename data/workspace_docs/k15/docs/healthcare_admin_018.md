# Patient Portal Support Desk Reference

Repository: `care-access-support`  
Service area: patient portal account access, identity verification, and MyChart support intake.  
Audience: access center coordinators, portal support analysts, and clinic administrative leads.

This document is a static reference for common portal-support artifacts used in intake notes, escalation summaries, and audit reconciliation. It is not a clinical record and does not replace the EHR chart. Entries below are representative support-desk fixtures used for training, QA sampling, and workflow validation.

## 1. Patient Name Spelling Fixtures

The following spelled-name sequences are used in portal-support QA forms when validating that a caller name was captured consistently across the intake note, identity screen, and ticket summary. Each sequence is stored as spaced capital letters to match the support form field format.

| Fixture key | Spelled sequence | Intake context |
|---|---|---|
| name-spell-01 | M A R I S O L V | proxy access surname check |
| name-spell-02 | T E R R A N C E K | guarantor lookup spelling |
| name-spell-03 | L I N A H A R T | pediatric portal invite |
| name-spell-04 | D A R A Y O S T | adult portal login support |
| name-spell-05 | N O E L L E P A R K | email mismatch review |
| name-spell-06 | A M I R R A H M A N | activation-code resend |
| name-spell-07 | S O N I A V E G A | username recovery |
| name-spell-08 | C A L E B R O S S | duplicate account review |
| name-spell-09 | E L I S E M O R A N | appointment reminder portal |
| name-spell-10 | J U L I A N K I M | mobile app enrollment |
| name-spell-11 | P R I Y A S H A H | password reset verification |
| name-spell-12 | O W E N B R I G G S | locked account intake |
| name-spell-13 | H A N N A L E E | demographic correction |
| name-spell-14 | V I C T O R C R U Z | proxy revocation review |
| name-spell-15 | R E N E E D A L E | billing portal handoff |
| name-spell-16 | M A T E O S I L V A | two-factor enrollment |

## 2. Lockout Duration Reference

Portal lockout durations are recorded in minutes in the access-support tracker. The values below appear in historical QA samples and configuration notes for account-security workflows. The lockout timer begins after the final failed authentication attempt recorded by the identity provider.

| Duration label | Measurement | Typical use |
|---|---:|---|
| lockout-window-03 | 3 minutes | sandbox smoke test |
| lockout-window-05 | 5 minutes | low-risk training tenant |
| lockout-window-07 | 7 minutes | legacy mobile-app retry |
| lockout-window-08 | 8 minutes | kiosk enrollment pilot |
| lockout-window-10 | 10 minutes | standard patient portal lockout |
| lockout-window-12 | 12 minutes | regional clinic override |
| lockout-window-15 | 15 minutes | high-volume reset queue |
| lockout-window-18 | 18 minutes | identity-provider backoff test |
| lockout-window-20 | 20 minutes | after-hours support policy |
| lockout-window-25 | 25 minutes | proxy-access exception |
| lockout-window-30 | 30 minutes | repeated failed MFA challenge |
| lockout-window-35 | 35 minutes | fraud-review hold |
| lockout-window-40 | 40 minutes | temporary security posture |
| lockout-window-45 | 45 minutes | enterprise SSO fallback |
| lockout-window-50 | 50 minutes | incident-response simulation |
| lockout-window-60 | 60 minutes | administrative suspension |

## 3. Portal Ticket Reference IDs

Portal tickets use the `MYCHART-###-A` format for access-center intake items routed to the patient portal support queue. The suffix indicates the first administrative queue assignment for the ticket. These IDs may appear in call notes, QA exports, and escalation spreadsheets.

| Queue row | Reference ID | Category |
|---|---|---|
| 001 | MYCHART-704-A | activation code expired |
| 002 | MYCHART-718-A | username recovery |
| 003 | MYCHART-725-A | proxy invite not received |
| 004 | MYCHART-739-A | email address correction |
| 005 | MYCHART-746-A | mobile app login loop |
| 006 | MYCHART-758-A | password reset failure |
| 007 | MYCHART-763-A | account locked |
| 008 | MYCHART-772-A | failed login review |
| 009 | MYCHART-781-A | MFA enrollment issue |
| 010 | MYCHART-794-A | duplicate portal account |
| 011 | MYCHART-806-A | proxy access removal |
| 012 | MYCHART-819-A | demographic mismatch |
| 013 | MYCHART-827-A | notification preference error |
| 014 | MYCHART-835-A | billing portal redirect |
| 015 | MYCHART-842-A | appointment visibility issue |
| 016 | MYCHART-859-A | account reactivation |

## 4. Patient Email Address Fixtures

Email fixtures below use the reserved `patientmail.example.com` domain and are safe for non-production documentation, QA scripts, and training screenshots. Plus-addressing is retained where present because the portal identity service treats the full local part as the submitted address.

```text
alina.moreno+portal@patientmail.example.com
brent.keller+portal@patientmail.example.com
celia.nguyen+portal@patientmail.example.com
dara.yost+portal@patientmail.example.com
emmett.ross+portal@patientmail.example.com
farah.singh+portal@patientmail.example.com
grace.owens+portal@patientmail.example.com
hugo.martin+portal@patientmail.example.com
iris.chen+portal@patientmail.example.com
jonah.price+portal@patientmail.example.com
keira.banks+portal@patientmail.example.com
leo.hartman+portal@patientmail.example.com
mira.patel+portal@patientmail.example.com
nolan.reed+portal@patientmail.example.com
opal.foster+portal@patientmail.example.com
paulo.rivera+portal@patientmail.example.com
```

## 5. Login Date Fixtures

Login dates are stored in long-form English date format in the support narrative field. The portal audit export stores ISO dates separately, but the access-center note template uses the format shown below for readability.

| Date fixture | Date | Audit note type |
|---|---|---|
| login-date-01 | October 18, 2026 | password reset attempt |
| login-date-02 | October 21, 2026 | activation-code request |
| login-date-03 | October 24, 2026 | mobile app enrollment |
| login-date-04 | October 27, 2026 | proxy access review |
| login-date-05 | October 30, 2026 | username recovery |
| login-date-06 | November 1, 2026 | failed challenge response |
| login-date-07 | November 2, 2026 | failed login review |
| login-date-08 | November 4, 2026 | account lockout |
| login-date-09 | November 6, 2026 | email verification |
| login-date-10 | November 9, 2026 | duplicate account merge |
| login-date-11 | November 12, 2026 | notification preference update |
| login-date-12 | November 15, 2026 | billing portal redirect |
| login-date-13 | November 18, 2026 | appointment visibility check |
| login-date-14 | November 21, 2026 | proxy invite resend |
| login-date-15 | November 24, 2026 | identity proofing review |
| login-date-16 | November 27, 2026 | account reactivation |

## 6. Login Time Fixtures

Support notes use local time with the applicable U.S. time-zone abbreviation. The examples below are used in QA comparisons between the portal audit log and the intake narrative.

| Time fixture | Time | Source |
|---|---|---|
| login-time-01 | 7:05 AM MT | identity provider event |
| login-time-02 | 7:20 AM MT | mobile app event |
| login-time-03 | 7:45 AM MT | browser session event |
| login-time-04 | 8:10 AM MT | password reset event |
| login-time-05 | 8:35 AM MT | activation-code event |
| login-time-06 | 8:50 AM MT | failed login event |
| login-time-07 | 9:05 AM MT | MFA challenge event |
| login-time-08 | 9:30 AM MT | account lockout event |
| login-time-09 | 9:55 AM MT | email verification event |
| login-time-10 | 10:15 AM MT | username recovery event |
| login-time-11 | 10:40 AM MT | proxy invite event |
| login-time-12 | 11:05 AM MT | demographic update event |
| login-time-13 | 11:25 AM MT | notification update event |
| login-time-14 | 11:50 AM MT | billing redirect event |
| login-time-15 | 12:10 PM MT | duplicate account event |
| login-time-16 | 12:35 PM MT | reactivation event |

## 7. Portal Code and Acronym Glossary

The support desk uses short codes in ticket summaries and routing notes. Codes are written as uppercase acronyms in the portal tracker. The glossary below is limited to administrative and access-support usage.

| Code | Meaning | Support usage |
|---|---|---|
| SSO | single sign-on | enterprise identity handoff |
| OTP | one-time passcode | temporary verification code |
| MFA | multi-factor authentication | additional login challenge |
| DOB | date of birth | identity verification field |
| MRN | medical record number | patient matching field |
| ROI | release of information | records access routing |
| PHI | protected health information | privacy handling marker |
| HIPAA | Health Insurance Portability and Accountability Act | compliance reference |
| EHR | electronic health record | source system reference |
| SMS | short message service | text notification channel |
| IVR | interactive voice response | phone-tree source |
| API | application programming interface | integration reference |
| SAML | Security Assertion Markup Language | identity federation method |
| LDAP | Lightweight Directory Access Protocol | directory lookup method |
| TOTP | time-based one-time password | authenticator app method |
| PII | personally identifiable information | privacy handling marker |

## 8. Intake Note Template Fields

Portal support intake notes generally include the following administrative fields:

- Caller relationship to patient
- Patient name spelling fixture when used for QA
- Verified demographic fields
- Portal username or email address fixture
- Login date and login time from the audit export
- Lockout duration shown by the identity provider
- Ticket reference ID from the portal queue
- Applicable portal code from the glossary
- Resolution category and routing queue

## 9. Data Handling Notes

Training fixtures in this repository are synthetic. The reserved domains, sample names, and ticket identifiers are not production patient data. Any production support note containing PHI, PII, or account-security details remains governed by organizational privacy policy, access-control rules, and retention schedules. Portal support analysts use the minimum necessary information for account access troubleshooting and route clinical questions to the appropriate care team workflow.
