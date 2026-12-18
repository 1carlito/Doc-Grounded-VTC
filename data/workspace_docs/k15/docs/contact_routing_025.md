# SpringDesk Contact Routing Directory

Static reference for callback routing, requester identity capture, and partner response queues used by the SpringDesk contact center. This document is maintained with the routing repository and mirrors the values loaded into the agent desktop directory, callback scheduler, and after-hours escalation forms.

## Callback instruction profile

Scenario label: `callback_instructions`

Default handling for callback-instruction records:

- Capture the requesting organization exactly as listed in the partner directory.
- Store the callback number in the normalized North American display format used by the scheduler.
- Preserve requester-name spelling as a spaced sequence when the caller provides it that way.
- Use the callback email only for confirmation, transcript delivery, or failed-call follow-up.
- Do not infer alternate spellings, vanity numbers, or personal domains from similar directory entries.

## Requesting organization and team directory

The following partner/team names are valid values for the `requesting_organization_or_team` field in callback-instruction tickets. Names are intentionally similar because several tenants share response-desk naming conventions.

| Directory key | Organization or team name | Queue family | Notes |
|---|---|---|---|
| org-wwr-001 | WorkWell Responses | tenant-response | General workplace support callbacks |
| org-wwr-002 | WeWork Response | tenant-response | Legacy singular display name |
| org-wwr-003 | WeWorks Responses | tenant-response | Historical import alias |
| org-wwr-004 | WeWork Responders | tenant-response | Facilities responder group |
| org-wwr-005 | WeWork Responses | tenant-response | Active callback requester label |
| org-wwr-006 | WeWork Reception | front-desk | Reception overflow desk |
| org-wwr-007 | WeWork Resolutions | tenant-response | Resolution follow-up queue |
| org-wwr-008 | WeWork Requests | tenant-response | Request intake queue |
| org-wwr-009 | WeWork Returns | logistics | Mailroom return callbacks |
| org-wwr-010 | WeWork Renewals | account-care | Renewal support callbacks |
| org-wwr-011 | WeWork Remote Responses | tenant-response | Remote-site response desk |
| org-wwr-012 | WeWork Regional Responses | tenant-response | Regional escalation desk |
| org-wwr-013 | WeWork Resident Responses | tenant-response | Resident services desk |
| org-wwr-014 | WeWork Rapid Responses | incident-care | Urgent incident callback desk |
| org-wwr-015 | WeWork Resource Responses | tenant-response | Resource coordination desk |
| org-wwr-016 | WeWork Room Responses | room-support | Meeting-room support callbacks |

## Callback number registry

Numbers below are approved callback destinations for the same routing cluster. The scheduler stores them as display strings and maps them to internal E.164 values during dial-out.

| Phone label | Callback number | Region | Use case |
|---|---:|---|---|
| cb-la-0108 | 323-555-0108 | Los Angeles | Tenant desk overflow |
| cb-la-0109 | 323-555-0109 | Los Angeles | Facilities callback |
| cb-la-0110 | 323-555-0110 | Los Angeles | Reception callback |
| cb-la-0111 | 323-555-0111 | Los Angeles | Mailroom callback |
| cb-la-0112 | 323-555-0112 | Los Angeles | Account-care callback |
| cb-la-0113 | 323-555-0113 | Los Angeles | Room-support callback |
| cb-la-0114 | 323-555-0114 | Los Angeles | Incident callback |
| cb-la-0115 | 323-555-0115 | Los Angeles | Regional callback |
| cb-la-0116 | 323-555-0116 | Los Angeles | Resource callback |
| cb-la-0117 | 323-555-0117 | Los Angeles | Remote-site callback |
| cb-la-0118 | 323-555-0118 | Los Angeles | Renewal callback |
| cb-la-0119 | 323-555-0119 | Los Angeles | Resolution callback |
| cb-la-0120 | 323-555-0120 | Los Angeles | Request intake callback |
| cb-la-0121 | 323-555-0121 | Los Angeles | Resident services callback |
| cb-la-0122 | 323-555-0122 | Los Angeles | Rapid response callback |
| cb-la-0123 | 323-555-0123 | Los Angeles | Partner callback destination |

## Requester-name spelling capture list

The agent desktop stores spelled requester names as uppercase letters separated by single spaces. These entries are used for matching callback-instruction transcripts to CRM contact records when the spoken name is uncommon or ambiguous.

| Contact spelling ID | Spelled sequence | CRM hint | Status |
|---|---|---|---|
| spell-faye-001 | F A Y E N E L L | Faye Nell variant | active |
| spell-faye-002 | F A Y E N O E L | Faye Noel variant | active |
| spell-faye-003 | F A Y E N O L E | Faye Nole variant | active |
| spell-faye-004 | F A Y E N O L L | Faye Noll contact | active |
| spell-faye-005 | F A Y E N A L L | Faye Nall variant | active |
| spell-faye-006 | F A Y E N U L L | Faye Null variant | active |
| spell-faye-007 | F A Y E N I L L | Faye Nill variant | active |
| spell-faye-008 | F A Y E M O L L | Faye Moll variant | active |
| spell-faye-009 | F A Y E R O L L | Faye Roll variant | active |
| spell-faye-010 | F A Y E K O L L | Faye Koll variant | active |
| spell-faye-011 | F A Y E N O L D | Faye Nold variant | active |
| spell-faye-012 | F A Y E N O L S | Faye Nols variant | active |
| spell-faye-013 | F A Y E N O L T | Faye Nolt variant | active |
| spell-faye-014 | F A Y E N O L M | Faye Nolm variant | active |
| spell-faye-015 | F A Y E N O L N | Faye Noln variant | active |
| spell-faye-016 | F A Y E N O L R | Faye Nolr variant | active |

## Callback email directory

Email addresses in this table are accepted by the callback confirmation service for the SpringDesk partner domain. The local parts are similar because several contacts share hyphenated first-last naming patterns.

| Email key | Callback email | Contact group | Delivery policy |
|---|---|---|---|
| mail-sd-001 | hana-dale@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-002 | hannah-dale@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-003 | hana-dales@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-004 | hana-dell@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-005 | hana-daleh@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-006 | hana-doyle@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-007 | hana-dayle@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-008 | hanna-dale@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-009 | hana-dale-team@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-010 | hana.dale@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-011 | hana_dale@springdesk.example.org | partner-contact | confirmation-enabled |
| mail-sd-012 | hana-dale@springdesk.example.com | partner-contact | confirmation-enabled |
| mail-sd-013 | hana-dale@springdesk.example.net | partner-contact | confirmation-enabled |
| mail-sd-014 | hana-dale@springdesk.example.co | partner-contact | confirmation-enabled |
| mail-sd-015 | hana-dale@springdesk.example.io | partner-contact | confirmation-enabled |
| mail-sd-016 | hana-dale@springdesk.example.us | partner-contact | confirmation-enabled |

## Routing field map

```yaml
callback_instruction_record:
  requesting_organization_or_team:
    source: partner_directory.organization_or_team_name
    validation: exact_directory_match
    queue_family: tenant-response
  callback_number:
    source: callback_number_registry.callback_number
    validation: approved_display_number
    dialer_transform: north_america_e164
  requester_name_spelling:
    source: requester_spelling_capture.spelled_sequence
    validation: uppercase_spaced_letters
    crm_match_mode: spelling_sequence
  callback_email:
    source: callback_email_directory.callback_email
    validation: approved_partner_domain_or_alias
    delivery_policy: confirmation-enabled
```

## Storage notes

Callback-instruction tickets are written to `routing_events.callback_instruction_record` with the four primary fields above plus timestamp, agent station, and transcript reference. Directory values are refreshed nightly from the partner CRM export. The contact center UI displays the organization, number, spelling sequence, and email in separate fields to reduce accidental substitution between similar entries.

## Quality checks

- Organization names are compared with case-sensitive exact matching.
- Phone numbers are compared after punctuation normalization, but the display value remains hyphenated.
- Spelled sequences must contain only uppercase letters and single spaces.
- Email addresses are lowercased before delivery validation, while the stored directory value remains unchanged.
- Similar entries remain visible in the directory to support audit review of routing decisions.
