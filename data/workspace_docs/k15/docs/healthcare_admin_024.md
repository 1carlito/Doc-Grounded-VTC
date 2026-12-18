# Patient Portal Support Reference

This workspace contains static reference material used by the patient portal support desk for identity verification, account lockout review, and portal access ticket routing. The content is maintained as an internal knowledge artifact for support analysts, clinic administrators, and escalation coordinators. It is not a clinical record and does not replace the electronic health record.

## Scope

The patient portal support workflow covers sign-in assistance, password reset routing, multi-factor enrollment review, proxy access questions, and account lockout timing. Analysts use the portal administration console, the identity provider dashboard, and the ticketing queue to reconcile patient-reported access issues with system events.

Common support categories include:

- Portal username recovery
- Password reset delivery failures
- Account lockout after repeated failed attempts
- Email address correction requests
- Proxy invitation expiration
- Identity proofing status review
- Authentication code delivery delays
- Browser session and device registration questions

## Verification Spelling Samples

The following spelling strings are used in training fixtures and quality review examples for patient-name confirmation. They are formatted as spaced capital letters to match the verification worksheet style.

| Verification string | Worksheet context |
|---|---|
| M I L A A R D E N | portal profile confirmation |
| N O R A V A L E N | proxy access review |
| C E L I A B R O O K | demographic correction |
| F A Y E G R O V E | patient-name spelling sample |
| L E N A H A R T | identity proofing note |
| A V A R I V E R S | registration callback |
| E L I S E M A R S H | email mismatch review |
| R U T H C A L D E R | locked account worksheet |
| I R I S W E L L S | password reset audit |
| T E S S A M O O R E | portal invitation review |
| J U N E H A L E Y | duplicate profile check |
| M A R A S T O N E | support intake example |
| V E R A L A N E | clinic roster comparison |
| A N N A F I E L D | access recovery sample |
| L I L A C R A N E | message center routing |
| E D E N S H A W | account merge worksheet |

## Lockout Duration Reference

Portal lockout durations are displayed in minutes in the support console. The values below appear in historical policy notes, test fixtures, and administrative examples. Actual lockout behavior depends on the active authentication policy assigned to the patient account.

| Duration | Usage note |
|---|---|
| 5 minutes | short retry delay fixture |
| 8 minutes | legacy mobile-app example |
| 10 minutes | standard low-risk policy sample |
| 12 minutes | pediatric proxy test case |
| 15 minutes | common failed-login threshold |
| 18 minutes | regional pilot configuration |
| 20 minutes | lockout interval example |
| 22 minutes | identity-provider sandbox value |
| 25 minutes | extended retry delay sample |
| 30 minutes | high-volume support scenario |
| 35 minutes | after-hours escalation fixture |
| 40 minutes | administrative training value |
| 45 minutes | repeated-attempt policy sample |
| 50 minutes | legacy portal migration note |
| 55 minutes | security review worksheet |
| 60 minutes | maximum standard lockout sample |

## Portal Ticket Reference IDs

Portal access tickets use the `PORT-RESET-####` format when the primary issue is password reset, account unlock, or reset-link delivery. The following identifiers are retained in sample queues and runbook examples.

| Ticket ID | Queue label |
|---|---|
| PORT-RESET-2141 | reset link expired |
| PORT-RESET-2148 | email delivery review |
| PORT-RESET-2153 | account unlock request |
| PORT-RESET-2160 | proxy reset routing |
| PORT-RESET-2167 | identity proofing hold |
| PORT-RESET-2172 | mobile reset failure |
| PORT-RESET-2179 | browser session issue |
| PORT-RESET-2186 | portal reset ticket sample |
| PORT-RESET-2191 | duplicate account review |
| PORT-RESET-2198 | reset token mismatch |
| PORT-RESET-2204 | clinic callback pending |
| PORT-RESET-2210 | MFA enrollment reset |
| PORT-RESET-2217 | username recovery linked |
| PORT-RESET-2223 | after-hours unlock |
| PORT-RESET-2230 | patient email correction |
| PORT-RESET-2236 | escalation audit sample |

## Email Address Fixtures

Email addresses in this document are non-production examples used for portal support training, test data, and documentation screenshots. They follow the clinicmail example domain convention.

| Email address | Fixture purpose |
|---|---|
| nora.valen+portal@clinicmail.example.net | username recovery fixture |
| celia.brook+clinic@clinicmail.example.net | demographic update sample |
| mila.arden+clinic@clinicmail.example.net | patient email fixture |
| faye.grove+portal@clinicmail.example.net | lockout review sample |
| lena.hart+clinic@clinicmail.example.net | reset delivery example |
| ava.rivers+portal@clinicmail.example.net | proxy invitation fixture |
| elise.marsh+clinic@clinicmail.example.net | message center sample |
| ruth.calder+portal@clinicmail.example.net | failed-login worksheet |
| iris.wells+clinic@clinicmail.example.net | identity proofing sample |
| tessa.moore+portal@clinicmail.example.net | mobile app fixture |
| june.haley+clinic@clinicmail.example.net | duplicate profile sample |
| mara.stone+portal@clinicmail.example.net | callback queue fixture |
| vera.lane+clinic@clinicmail.example.net | registration example |
| anna.field+portal@clinicmail.example.net | reset token sample |
| lila.crane+clinic@clinicmail.example.net | support audit fixture |
| eden.shaw+portal@clinicmail.example.net | escalation example |

## Login Date Examples

Support notes may include the date of the last failed or successful portal login. Dates are written in full month-name format for readability in patient-facing summaries and administrative worksheets.

| Login date | Example context |
|---|---|
| January 3, 2027 | new-year reset sample |
| January 6, 2027 | proxy invitation review |
| January 9, 2027 | failed-login audit |
| January 12, 2027 | email correction note |
| January 15, 2027 | mobile app sign-in sample |
| January 17, 2027 | identity proofing review |
| January 19, 2027 | portal login date fixture |
| January 21, 2027 | reset token expiration |
| January 24, 2027 | duplicate account check |
| January 27, 2027 | clinic callback sample |
| February 2, 2027 | after-hours unlock note |
| February 5, 2027 | browser session review |
| February 8, 2027 | MFA enrollment sample |
| February 11, 2027 | username recovery note |
| February 14, 2027 | message center access |
| February 18, 2027 | escalation audit example |

## Login Time Examples

Times are recorded with the local time zone abbreviation used by the portal event viewer. Central Time examples use `CT` in the support worksheet.

| Login time | Event-viewer context |
|---|---|
| 5:42 PM CT | password reset attempt |
| 5:55 PM CT | reset email requested |
| 6:03 PM CT | failed password entry |
| 6:11 PM CT | MFA prompt displayed |
| 6:18 PM CT | browser session created |
| 6:27 PM CT | account warning shown |
| 6:34 PM CT | username recovery viewed |
| 6:41 PM CT | reset token generated |
| 6:49 PM CT | failed login recorded |
| 6:59 PM CT | portal login time fixture |
| 7:06 PM CT | lockout banner displayed |
| 7:14 PM CT | support console lookup |
| 7:22 PM CT | email delivery logged |
| 7:31 PM CT | unlock action recorded |
| 7:44 PM CT | patient callback noted |
| 7:58 PM CT | escalation queue update |

## Portal Code Glossary

The portal administration console uses short codes for authentication, routing, and account-state fields. These codes appear in event logs, ticket metadata, and identity-provider exports.

| Code | Meaning in support context |
|---|---|
| MFA | multi-factor authentication |
| SSO | single sign-on |
| OTP | one-time passcode |
| IDP | identity provider |
| EHR | electronic health record |
| MRN | medical record number |
| DOB | date of birth |
| PHI | protected health information |
| PII | personally identifiable information |
| SMS | text-message delivery channel |
| IVR | interactive voice response |
| API | application programming interface |
| SAML | security assertion markup language |
| OIDC | OpenID Connect |
| RBAC | role-based access control |
| SLA | service-level agreement |

## Support Console Fields

The portal support console displays account state, contact routing, and authentication metadata. Analysts compare the console values with the ticket record and the identity-provider event stream. The most frequently referenced fields are:

- Patient display name
- Portal username
- Verified email address
- Mobile phone status
- Proxy relationship status
- Last successful login
- Last failed login
- Lockout expiration
- Reset token status
- Identity proofing result
- MFA enrollment state
- Clinic affiliation
- Ticket reference
- Audit note timestamp

## Ticket Handling Notes

Portal reset tickets are categorized by issue type and routed to the appropriate queue. Password reset and account unlock tickets remain in the portal support queue unless the event stream indicates identity-provider synchronization failure, suspected account compromise, or a demographic mismatch requiring registration review.

Ticket metadata commonly includes the patient-reported email address, the last login date, the last login time, the lockout duration shown in the console, and the authentication code associated with the event. Static examples in this repository are intentionally synthetic and use reserved domains or non-production identifiers.

## Data Handling

Support documentation must avoid storing real patient credentials, reset links, authentication secrets, or clinical details. Example names, email addresses, dates, times, and ticket identifiers in this workspace are training fixtures. Production screenshots are not stored in this repository. Any exported event logs used for troubleshooting are redacted before attachment to a ticket.

## Repository Layout

```text
patient-portal-support/
├── README.md
├── docs/
│   ├── portal-support-reference.md
│   ├── lockout-policy-notes.md
│   ├── reset-ticket-routing.md
│   └── identity-provider-glossary.md
├── fixtures/
│   ├── email-address-examples.csv
│   ├── login-date-examples.csv
│   ├── login-time-examples.csv
│   └── verification-spelling-samples.csv
└── runbooks/
    ├── account-unlock-review.md
    ├── password-reset-delivery.md
    └── proxy-access-triage.md
```

## Maintenance

This reference is reviewed quarterly by portal operations, registration leadership, and information security. Updates are limited to workflow terminology, synthetic examples, and routing descriptions. Changes that affect patient-facing language are coordinated with the communications team and the portal product owner.
