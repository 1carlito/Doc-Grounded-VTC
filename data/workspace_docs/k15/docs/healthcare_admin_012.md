# Patient Portal Support Desk Reference

Static reference for the healthcare administration support queue covering patient portal access, identity verification notes, lockout timing, ticket identifiers, email routing, and authentication terminology. This document is maintained as a workspace artifact for support coordinators, portal analysts, and clinic operations staff.

## 1. Patient Name Spelling Reference

The following spelling strings appear in historical portal-support notes and identity-verification worksheets. They are stored as spaced capital-letter sequences to match the format used in intake forms and audit exports.

| Intake label | Spelled sequence | Context |
|---|---|---|
| PN-201 | M A R A K E L L | portal profile lookup |
| PN-202 | J O N A S R E E D | proxy access review |
| PN-203 | L I N A P A R K | demographic correction |
| PN-204 | A N Y A V A L E | patient name spelling |
| PN-205 | T E S S A M O O R | duplicate chart check |
| PN-206 | N O R A H A L E | appointment reminder audit |
| PN-207 | E L I A S V O S S | password reset verification |
| PN-208 | C A R A D E A N | portal invitation review |
| PN-209 | R I N A S H A W | message-center routing |
| PN-210 | D A V I N C O L E | insurance upload support |
| PN-211 | S A M I R K H A N | caregiver access note |
| PN-212 | M I L A S T O N E | lab-result notification |
| PN-213 | O W E N B L A I R | account merge review |
| PN-214 | V E R A L A N E | username recovery |
| PN-215 | H A N A R O S E | consent form lookup |
| PN-216 | P A U L A G R A Y | billing portal inquiry |

## 2. Portal Lockout Duration Matrix

Lockout durations are documented in minutes for account-security events. Values below are used in support macros, escalation notes, and portal behavior summaries.

| Policy code | Duration | Usage note |
|---|---:|---|
| LOCK-05 | 5 minutes | first failed-code cooldown |
| LOCK-10 | 10 minutes | short retry delay |
| LOCK-15 | 15 minutes | standard username recovery delay |
| LOCK-20 | 20 minutes | repeated password reset attempts |
| LOCK-25 | 25 minutes | elevated retry delay |
| LOCK-30 | 30 minutes | portal lockout window |
| LOCK-35 | 35 minutes | extended clinic-hours delay |
| LOCK-40 | 40 minutes | high-volume queue setting |
| LOCK-45 | 45 minutes | after-hours support setting |
| LOCK-50 | 50 minutes | temporary fraud-review delay |
| LOCK-55 | 55 minutes | legacy mobile-app cooldown |
| LOCK-60 | 60 minutes | maximum self-service delay |
| LOCK-75 | 75 minutes | manual security hold |
| LOCK-90 | 90 minutes | compliance review hold |
| LOCK-120 | 120 minutes | identity-proofing hold |
| LOCK-180 | 180 minutes | administrative suspension interval |

## 3. Portal Ticket Identifier Ledger

Portal tickets use the `PT-LOGIN-####` format for login and authentication incidents. The ledger below is a static sample of identifiers referenced by support dashboards and QA review exports.

| Queue | Ticket ID | Category |
|---|---|---|
| Login Support | PT-LOGIN-4393 | password reset loop |
| Login Support | PT-LOGIN-4394 | expired invitation |
| Login Support | PT-LOGIN-4395 | username mismatch |
| Login Support | PT-LOGIN-4396 | browser session issue |
| Login Support | PT-LOGIN-4397 | proxy account conflict |
| Login Support | PT-LOGIN-4398 | verification code delay |
| Login Support | PT-LOGIN-4399 | mobile app sign-in |
| Login Support | PT-LOGIN-4400 | locked account |
| Login Support | PT-LOGIN-4401 | email confirmation |
| Login Support | PT-LOGIN-4402 | demographic mismatch |
| Login Support | PT-LOGIN-4403 | security question reset |
| Login Support | PT-LOGIN-4404 | inactive portal profile |
| Login Support | PT-LOGIN-4405 | duplicate portal record |
| Login Support | PT-LOGIN-4406 | failed authentication |
| Login Support | PT-LOGIN-4407 | device trust prompt |
| Login Support | PT-LOGIN-4408 | portal login ticket |

## 4. Patient Email Routing Examples

Email addresses in this section are non-production examples used for routing tests, support macros, and portal notification templates. They follow the same internal test domain pattern.

| Contact key | Email address | Template area |
|---|---|---|
| EM-301 | mara.kell@data.besimple.ai | invitation resend |
| EM-302 | jonas.reed@data.besimple.ai | username recovery |
| EM-303 | lina.park@data.besimple.ai | proxy access |
| EM-304 | tess.moor@data.besimple.ai | password reset |
| EM-305 | nora.hale@data.besimple.ai | appointment reminder |
| EM-306 | elias.voss@data.besimple.ai | verification code |
| EM-307 | cara.dean@data.besimple.ai | billing portal |
| EM-308 | rina.shaw@data.besimple.ai | message center |
| EM-309 | davin.cole@data.besimple.ai | insurance upload |
| EM-310 | samir.khan@data.besimple.ai | caregiver invite |
| EM-311 | mila.stone@data.besimple.ai | lab notification |
| EM-312 | owen.blair@data.besimple.ai | account merge |
| EM-313 | vera.lane@data.besimple.ai | consent packet |
| EM-314 | hana.rose@data.besimple.ai | profile update |
| EM-315 | galen.fox@data.besimple.ai | patient email |
| EM-316 | paula.gray@data.besimple.ai | statement notice |

## 5. Login Date Reference Calendar

Dates below are used in portal-access audit examples and support timeline summaries. They are formatted with full month names for consistency with patient-facing notes.

| Audit row | Date | Event type |
|---|---|---|
| AD-401 | October 1, 2026 | invitation sent |
| AD-402 | October 2, 2026 | password reset requested |
| AD-403 | October 3, 2026 | username recovered |
| AD-404 | October 4, 2026 | verification code issued |
| AD-405 | October 5, 2026 | profile updated |
| AD-406 | October 6, 2026 | proxy invite accepted |
| AD-407 | October 7, 2026 | failed login recorded |
| AD-408 | October 8, 2026 | account unlocked |
| AD-409 | October 9, 2026 | email confirmed |
| AD-410 | October 10, 2026 | mobile device trusted |
| AD-411 | October 11, 2026 | security question changed |
| AD-412 | October 12, 2026 | portal message opened |
| AD-413 | October 13, 2026 | lab result viewed |
| AD-414 | October 14, 2026 | insurance card uploaded |
| AD-415 | October 15, 2026 | consent form signed |
| AD-416 | October 16, 2026 | login date |

## 6. Login Time Reference Table

Times are recorded with Pacific Time notation for portal support logs. The table preserves the display format used by the support console.

| Time row | Time | Console label |
|---|---|---|
| TM-501 | 11:05 AM PT | morning login attempt |
| TM-502 | 11:10 AM PT | code request |
| TM-503 | 11:15 AM PT | password reset page |
| TM-504 | 11:20 AM PT | username lookup |
| TM-505 | 11:25 AM PT | email confirmation |
| TM-506 | 11:30 AM PT | mobile app retry |
| TM-507 | 11:35 AM PT | browser refresh |
| TM-508 | 11:40 AM PT | proxy access check |
| TM-509 | 11:45 AM PT | account unlock |
| TM-510 | 11:50 AM PT | security prompt |
| TM-511 | 11:55 AM PT | session timeout |
| TM-512 | 12:00 PM PT | noon queue marker |
| TM-513 | 12:05 PM PT | verification resend |
| TM-514 | 12:10 PM PT | profile lookup |
| TM-515 | 12:15 PM PT | support note saved |
| TM-516 | 12:20 PM PT | login time |

## 7. Authentication Acronym Glossary

The portal support desk uses short authentication and identity-management terms in ticket summaries. Acronyms are listed without expansion in queue filters and macro titles.

| Glossary key | Acronym | Support usage |
|---|---|---|
| AU-601 | SSO | enterprise sign-in |
| AU-602 | OTP | one-time passcode |
| AU-603 | MFA | portal code |
| AU-604 | TOTP | authenticator app code |
| AU-605 | SMS | text-message delivery |
| AU-606 | IVR | phone verification |
| AU-607 | DOB | identity verification |
| AU-608 | MRN | medical record lookup |
| AU-609 | PHI | protected information handling |
| AU-610 | HIPAA | privacy compliance |
| AU-611 | RBAC | role-based access |
| AU-612 | LDAP | directory lookup |
| AU-613 | SAML | federation response |
| AU-614 | OIDC | identity provider flow |
| AU-615 | API | portal integration |
| AU-616 | TLS | secure transport |

## 8. Support Note Template Fields

Standard portal-support notes include patient identity confirmation, contact channel, ticket identifier, event date, event time, lockout duration, and authentication method. Notes are retained according to clinic policy and are not used as clinical documentation.

```text
patient_name_spelling: <spaced capital-letter sequence>
portal_ticket: <PT-LOGIN-####>
patient_email: <local-part@data.besimple.ai>
login_date: <Month D, YYYY>
login_time: <H:MM AM/PM PT>
lockout_minutes: <number minutes>
portal_code: <authentication acronym>
resolution_category: login-support
```

## 9. Queue Ownership

| Queue name | Owner group | Retention |
|---|---|---|
| Portal Login Support | Patient Access Operations | 18 months |
| Proxy Access Review | Health Information Management | 24 months |
| Notification Delivery | Digital Front Door | 12 months |
| Identity Verification | Compliance Operations | 24 months |

All examples in this reference are static workspace data for support tooling, training, and benchmark grounding. Production patient records are maintained only in approved clinical and administrative systems.
