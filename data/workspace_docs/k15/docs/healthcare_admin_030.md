# Patient Portal Support Reference

Static workspace notes for the patient portal support queue, identity verification desk, and message-routing analysts. This document is maintained in the support repository as a reference for sample records, portal ticket formats, login audit examples, and interoperability labels used in training and QA review. Entries below are non-production fixtures unless explicitly tied to a live escalation queue.

## 1. Name Spelling Fixtures

The support desk uses spaced-letter name fixtures when validating transcription, identity matching, and portal profile search behavior. These strings are stored exactly as shown in the QA seed set and may appear in call summaries, portal lookup notes, or mock registration screens.

| Fixture key | Spelled sequence | Usage note |
|---|---|---|
| name-seq-01 | M A R I S O L | Spanish-language portal profile sample |
| name-seq-02 | T H A L I A R E N | Pediatric proxy access sample |
| name-seq-03 | E L I A N O R A | Billing guarantor spelling sample |
| name-seq-04 | K A I R O S E N | New patient intake spelling sample |
| name-seq-05 | N O V A L I N E | Similar-sounding surname trap |
| name-seq-06 | J U N O V A L E | Patient name spelling fixture |
| name-seq-07 | L U C I E N N A | Portal display-name correction sample |
| name-seq-08 | A M A R I V E L | Appointment reminder spelling sample |
| name-seq-09 | S E R A P H I N | Family account spelling sample |
| name-seq-10 | O R I A N N E L | Insurance subscriber spelling sample |
| name-seq-11 | V A L E N C I A | Demographic update spelling sample |
| name-seq-12 | R E N A T A L I | Lab notification spelling sample |
| name-seq-13 | C A L I S T E N | Portal alias spelling sample |
| name-seq-14 | D A R I E L L A | Caregiver invitation spelling sample |
| name-seq-15 | I S A B E L L O | Medication refill spelling sample |
| name-seq-16 | P A L O M I R A | Secure message spelling sample |

## 2. Medical Record Number Samples

Medical record numbers in this workspace follow the `MRN-##-######` pattern. The following values are used in screenshots, synthetic audit logs, and support macros. They are intentionally close in format to reduce accidental overfitting in QA checks.

| Row | Medical record number | Context |
|---:|---|---|
| 1 | MRN-04-772884 | Portal activation test account |
| 2 | MRN-04-772889 | Proxy invitation regression case |
| 3 | MRN-04-772893 | Lab-result notification fixture |
| 4 | MRN-04-772897 | Password reset audit sample |
| 5 | MRN-04-772901 | Patient portal support fixture |
| 6 | MRN-04-772906 | Demographic mismatch sample |
| 7 | MRN-04-772912 | Appointment check-in fixture |
| 8 | MRN-04-772918 | Billing statement access sample |
| 9 | MRN-04-772923 | Immunization record fixture |
| 10 | MRN-04-772927 | Secure message routing sample |
| 11 | MRN-04-772934 | Two-factor enrollment fixture |
| 12 | MRN-04-772941 | Consent form access sample |
| 13 | MRN-04-772948 | Medication list display fixture |
| 14 | MRN-04-772952 | Radiology report access sample |
| 15 | MRN-04-772960 | Account merge review fixture |
| 16 | MRN-04-772975 | Deactivated portal account sample |

## 3. Portal Message Ticket Queue

Portal support tickets use the `PXMSG-####` reference format. The queue below represents static examples for message delivery, login troubleshooting, and patient-facing notification issues. Ticket references are not ordered by severity.

| Queue lane | Reference ID | Category | Status label |
|---|---|---|---|
| access | PXMSG-5388 | Password reset loop | closed |
| access | PXMSG-5391 | Expired activation link | archived |
| messaging | PXMSG-5397 | Provider reply not visible | review |
| labs | PXMSG-5402 | Lab panel hidden | closed |
| access | PXMSG-5406 | MFA prompt mismatch | review |
| messaging | PXMSG-5410 | Secure message delivery | open |
| billing | PXMSG-5414 | Statement PDF unavailable | closed |
| proxy | PXMSG-5419 | Teen proxy transition | review |
| scheduling | PXMSG-5423 | Visit confirmation missing | open |
| labs | PXMSG-5428 | Result notification delay | closed |
| access | PXMSG-5432 | Username recovery issue | review |
| documents | PXMSG-5437 | Consent form upload error | open |
| messaging | PXMSG-5441 | Attachment preview failure | closed |
| proxy | PXMSG-5446 | Caregiver invite bounce | review |
| scheduling | PXMSG-5450 | Telehealth link missing | open |
| billing | PXMSG-5455 | Payment receipt duplicate | closed |

## 4. Patient Email Fixtures

Email addresses in this section are reserved for non-production portal support testing. Plus-addressing is used to simulate routing labels for labs, billing, proxy access, and secure messaging without creating separate mailboxes.

```text
amelia.cho+portal@healthmail.example.org
ben.ortiz+proxy@healthmail.example.org
carla.nguyen+rx@healthmail.example.org
devon.patel+visit@healthmail.example.org
elena.morris+bill@healthmail.example.org
farah.kim+imaging@healthmail.example.org
gavin.lee+forms@healthmail.example.org
noah.reed+lab@healthmail.example.org
hannah.brooks+labs@healthmail.example.org
isaac.wong+message@healthmail.example.org
julia.santos+mfa@healthmail.example.org
kevin.hart+schedule@healthmail.example.org
lena.ross+results@healthmail.example.org
marco.diaz+proxy@healthmail.example.org
nina.evans+portal@healthmail.example.org
owen.price+billing@healthmail.example.org
```

## 5. Login Audit Date Fixtures

The portal audit viewer renders dates in long-form English for support staff. These examples are used in training screenshots and parser tests for login history, failed authentication, and session timeout review.

| Audit sample | Date | Event family |
|---|---|---|
| audit-date-01 | February 24, 2027 | password reset |
| audit-date-02 | February 26, 2027 | activation link |
| audit-date-03 | February 28, 2027 | failed login |
| audit-date-04 | March 1, 2027 | successful login |
| audit-date-05 | March 3, 2027 | MFA enrollment |
| audit-date-06 | March 5, 2027 | session timeout |
| audit-date-07 | March 7, 2027 | login review |
| audit-date-08 | March 9, 2027 | device trust |
| audit-date-09 | March 11, 2027 | username recovery |
| audit-date-10 | March 13, 2027 | proxy access |
| audit-date-11 | March 15, 2027 | message read |
| audit-date-12 | March 17, 2027 | lab result view |
| audit-date-13 | March 19, 2027 | billing access |
| audit-date-14 | March 21, 2027 | document download |
| audit-date-15 | March 23, 2027 | profile update |
| audit-date-16 | March 25, 2027 | account lockout |

## 6. Login Audit Time Fixtures

Times are displayed with minutes and the Eastern Time suffix. The examples below are used for support macros that summarize login attempts and for QA checks on time-zone rendering.

| Audit sample | Time | Event family |
|---|---|---|
| audit-time-01 | 8:42 AM ET | password reset |
| audit-time-02 | 8:55 AM ET | activation link |
| audit-time-03 | 9:01 AM ET | failed login |
| audit-time-04 | 9:04 AM ET | MFA challenge |
| audit-time-05 | 9:08 AM ET | login review |
| audit-time-06 | 9:13 AM ET | device trust |
| audit-time-07 | 9:19 AM ET | session timeout |
| audit-time-08 | 9:26 AM ET | username recovery |
| audit-time-09 | 9:31 AM ET | proxy access |
| audit-time-10 | 9:37 AM ET | message read |
| audit-time-11 | 9:44 AM ET | lab result view |
| audit-time-12 | 9:52 AM ET | billing access |
| audit-time-13 | 10:03 AM ET | document download |
| audit-time-14 | 10:11 AM ET | profile update |
| audit-time-15 | 10:18 AM ET | account lockout |
| audit-time-16 | 10:27 AM ET | telehealth launch |

## 7. Portal Interoperability Acronyms

Support analysts may see interoperability and security acronyms in portal logs, vendor tickets, and integration dashboards. The following list is used by the knowledge base glossary and by message-routing classifiers.

| Acronym | Area | Support meaning |
|---|---|---|
| HL7 | interoperability | legacy clinical message exchange |
| FHIR | interoperability | modern healthcare resource API |
| CCD | documents | continuity of care document |
| C-CDA | documents | consolidated clinical document architecture |
| SAML | identity | single sign-on assertion protocol |
| OIDC | identity | OpenID Connect authentication layer |
| MFA | security | multi-factor authentication |
| OTP | security | one-time passcode |
| PHI | compliance | protected health information |
| HIPAA | compliance | privacy and security regulation |
| EHR | clinical systems | electronic health record |
| MPI | identity | master patient index |
| ADT | interoperability | admission, discharge, transfer feed |
| API | platform | application programming interface |
| TLS | security | transport encryption |
| RBAC | security | role-based access control |

## 8. Support Macro Notes

Macros in the patient portal queue should preserve exact identifiers from the audit viewer, ticket queue, and patient profile. The static fixtures above are used to verify that summaries retain record numbers, ticket references, email addresses, dates, times, and interoperability acronyms without normalization. No production credentials, live patient data, or active portal links are stored in this repository.
