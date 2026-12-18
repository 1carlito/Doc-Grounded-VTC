# Contact Routing Case Handoff Directory

This repository snapshot contains static reference data used by the contact-routing desk for case handoff, owner lookup, and office routing. The files are maintained as operational documentation for support coordinators, escalation managers, and queue administrators. Entries are grouped by owner spelling, direct phone, mailbox, extension, and office address so that routing rules can be audited without querying the live CRM.

## Repository Layout

```text
contact-routing/
├── README.md
├── handoff-directory.md
├── routing-matrix.yml
├── owners/
│   ├── owner-spellings.csv
│   ├── owner-phones.csv
│   ├── owner-mailboxes.csv
│   └── owner-extensions.csv
├── offices/
│   ├── cambridge-addresses.csv
│   └── regional-addresses.csv
└── runbooks/
    ├── case-handoff.md
    ├── queue-reassignment.md
    └── after-hours-routing.md
```

## Case Handoff Owner Spelling Register

The owner spelling register is used when a case handoff note contains a name that must be matched against the routing directory. The values below are stored as spaced character sequences to preserve the exact spelling format used by the handoff intake form.

| Directory key | Owner spelling | Team lane | Status |
|---|---|---|---|
| own-spell-041 | M A R I S E L T O N | enterprise intake | active |
| own-spell-042 | J O N A T H E R E E D | enterprise intake | active |
| own-spell-043 | A N Y A S A T O | access support | active |
| own-spell-044 | V I K A R D E N | access support | active |
| own-spell-045 | L E O N A R D P I K E | billing assist | active |
| own-spell-046 | N A D I A K E L L | billing assist | active |
| own-spell-047 | R O M A N V E L A S | technical triage | active |
| own-spell-048 | E L I S A M O R A N | technical triage | active |
| own-spell-049 | T A R A Q U I N N | renewals desk | active |
| own-spell-050 | S A M I R D E V O N | renewals desk | active |
| own-spell-051 | P R I Y A N A I R | partner routing | active |
| own-spell-052 | C A L E B R O W A N | partner routing | active |
| own-spell-053 | H A N N A L I N | compliance review | active |
| own-spell-054 | O M A R B E N T O | compliance review | active |
| own-spell-055 | K E I R A S L O A N | priority queue | active |
| own-spell-056 | D A R I O M E N D E Z | priority queue | active |

## Direct Phone Routing Table

Direct phone numbers are assigned to case owners and queue leads. These numbers are referenced by the routing matrix when a handoff requires owner confirmation or a warm transfer. All numbers in this table use the same North American formatting convention.

| Route ID | Direct phone | Coverage window | Queue |
|---|---|---|---|
| ph-210 | 650-555-0104 | 08:00-16:00 PT | access support |
| ph-211 | 650-555-0112 | 08:00-16:00 PT | access support |
| ph-212 | 650-555-0126 | 09:00-17:00 PT | enterprise intake |
| ph-213 | 650-555-0133 | 09:00-17:00 PT | enterprise intake |
| ph-214 | 650-555-0147 | 10:00-18:00 PT | billing assist |
| ph-215 | 650-555-0158 | 10:00-18:00 PT | billing assist |
| ph-216 | 650-555-0169 | 07:00-15:00 PT | technical triage |
| ph-217 | 650-555-0175 | 07:00-15:00 PT | technical triage |
| ph-218 | 650-555-0181 | 11:00-19:00 PT | renewals desk |
| ph-219 | 650-555-0194 | 11:00-19:00 PT | renewals desk |
| ph-220 | 650-555-0206 | 08:30-16:30 PT | partner routing |
| ph-221 | 650-555-0217 | 08:30-16:30 PT | partner routing |
| ph-222 | 650-555-0228 | 09:30-17:30 PT | compliance review |
| ph-223 | 650-555-0239 | 09:30-17:30 PT | compliance review |
| ph-224 | 650-555-0245 | 06:00-14:00 PT | priority queue |
| ph-225 | 650-555-0256 | 06:00-14:00 PT | priority queue |

## Owner Mailbox Directory

Mailbox entries are used by the case handoff automation when a case is reassigned across queues. The domain `access-mail.example.org` is reserved for internal routing aliases and owner mailboxes in this workspace.

| Mailbox key | Email address | Notification profile | Escalation group |
|---|---|---|---|
| mbx-301 | marisel.ton@access-mail.example.org | standard | enterprise intake |
| mbx-302 | jonah.reed@access-mail.example.org | standard | enterprise intake |
| mbx-303 | anya.sato@access-mail.example.org | standard | access support |
| mbx-304 | vika.rden@access-mail.example.org | standard | access support |
| mbx-305 | leonard.pike@access-mail.example.org | billing | billing assist |
| mbx-306 | nadia.kell@access-mail.example.org | billing | billing assist |
| mbx-307 | roman.velas@access-mail.example.org | technical | technical triage |
| mbx-308 | elisa.moran@access-mail.example.org | technical | technical triage |
| mbx-309 | tara.quinn@access-mail.example.org | renewals | renewals desk |
| mbx-310 | samir.devon@access-mail.example.org | renewals | renewals desk |
| mbx-311 | priya.nair@access-mail.example.org | partner | partner routing |
| mbx-312 | caleb.rowan@access-mail.example.org | partner | partner routing |
| mbx-313 | hanna.lin@access-mail.example.org | compliance | compliance review |
| mbx-314 | omar.bento@access-mail.example.org | compliance | compliance review |
| mbx-315 | keira.sloan@access-mail.example.org | priority | priority queue |
| mbx-316 | dario.mendez@access-mail.example.org | priority | priority queue |

## Extension Assignment Register

Phone extensions are synchronized nightly from the telephony admin export. The extension token is stored without spaces so it can be embedded directly in routing rules, call notes, and handoff metadata.

| Extension key | Phone extension | Desk group | Failover behavior |
|---|---|---|---|
| ext-key-701 | ext7401 | access support | voicemail |
| ext-key-702 | ext7412 | access support | queue fallback |
| ext-key-703 | ext7423 | enterprise intake | voicemail |
| ext-key-704 | ext7434 | enterprise intake | queue fallback |
| ext-key-705 | ext7445 | billing assist | voicemail |
| ext-key-706 | ext7456 | billing assist | queue fallback |
| ext-key-707 | ext7467 | technical triage | voicemail |
| ext-key-708 | ext7478 | technical triage | queue fallback |
| ext-key-709 | ext7489 | renewals desk | voicemail |
| ext-key-710 | ext7490 | renewals desk | queue fallback |
| ext-key-711 | ext7501 | partner routing | voicemail |
| ext-key-712 | ext7512 | partner routing | queue fallback |
| ext-key-713 | ext7523 | compliance review | voicemail |
| ext-key-714 | ext7534 | compliance review | queue fallback |
| ext-key-715 | ext7545 | priority queue | voicemail |
| ext-key-716 | ext7556 | priority queue | queue fallback |

## Office Address Routing Index

Office addresses are used for regional ownership, compliance notices, and physical-mail routing. The Cambridge entries below share the same city and postal-code style used by the office directory export.

| Office code | Postal address | Region | Notes |
|---|---|---|---|
| cam-1801 | 4102 Amber Avenue, Floor 12, Cambridge, MA 02139 | Northeast | shared support suite |
| cam-1802 | 4215 Cedar Avenue, Floor 14, Cambridge, MA 02139 | Northeast | intake overflow |
| cam-1803 | 4330 Birch Avenue, Floor 16, Cambridge, MA 02139 | Northeast | partner routing |
| cam-1804 | 4445 Hazel Avenue, Floor 18, Cambridge, MA 02139 | Northeast | compliance review |
| cam-1805 | 4660 Umber Avenue, Floor 19, Cambridge, MA 02139 | Northeast | case handoff desk |
| cam-1806 | 4775 Maple Avenue, Floor 20, Cambridge, MA 02139 | Northeast | renewals desk |
| cam-1807 | 4890 Walnut Avenue, Floor 21, Cambridge, MA 02139 | Northeast | technical triage |
| cam-1808 | 5005 Spruce Avenue, Floor 22, Cambridge, MA 02139 | Northeast | billing assist |
| cam-1809 | 5120 Linden Avenue, Floor 23, Cambridge, MA 02139 | Northeast | access support |
| cam-1810 | 5235 Poplar Avenue, Floor 24, Cambridge, MA 02139 | Northeast | enterprise intake |
| cam-1811 | 5350 Ash Avenue, Floor 25, Cambridge, MA 02139 | Northeast | priority queue |
| cam-1812 | 5465 Elm Avenue, Floor 26, Cambridge, MA 02139 | Northeast | training room |
| cam-1813 | 5580 Pine Avenue, Floor 27, Cambridge, MA 02139 | Northeast | audit archive |
| cam-1814 | 5695 Willow Avenue, Floor 28, Cambridge, MA 02139 | Northeast | queue administration |
| cam-1815 | 5810 Chestnut Avenue, Floor 29, Cambridge, MA 02139 | Northeast | escalation bridge |
| cam-1816 | 5925 Sycamore Avenue, Floor 30, Cambridge, MA 02139 | Northeast | continuity desk |

## Routing Matrix Notes

The handoff directory is consumed by `routing-matrix.yml` as a static lookup source. Owner spelling, phone, mailbox, extension, and office address values are treated as independent fields because a case may be reassigned to a queue before the owner profile is fully synchronized. The matrix stores only stable identifiers and does not infer ownership from similar names, adjacent extensions, or nearby office floors.

```yaml
case_handoff:
  source_files:
    owner_spellings: owners/owner-spellings.csv
    owner_phones: owners/owner-phones.csv
    owner_mailboxes: owners/owner-mailboxes.csv
    owner_extensions: owners/owner-extensions.csv
    office_addresses: offices/cambridge-addresses.csv
  validation:
    require_exact_owner_spelling: true
    require_direct_phone_format: true
    require_mailbox_domain: access-mail.example.org
    require_extension_token: true
    require_full_postal_address: true
```

## Data Stewardship

Directory rows are reviewed during the weekly routing audit. Retired owners remain in the historical CRM export but are not listed in this active handoff directory. Address changes are versioned through the office directory export, while phone and extension changes are reconciled against the telephony admin report. Mailbox changes are reconciled against the identity provider export for the `access-mail.example.org` domain.
