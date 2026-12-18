# Benefits Administration Case Ledger

Static reference extract for the Benefits Administration unit covering unemployment insurance intake, applicant identity records, monthly benefit calculations, eligibility milestones, caseworker contact routing, program codes, and household composition values. This document is maintained as a repository artifact for reconciliation jobs, audit sampling, and downstream reporting fixtures.

## Case Reference Register

The following case references are used by the UI intake reconciliation fixture. Each identifier follows the same `UI-CLAIM-NNNN` format and may appear in batch manifests, appeal packets, or payment authorization logs.

| Case reference | Queue | Status | Last ledger note |
|---|---|---|---|
| UI-CLAIM-7704 | Initial review | Open | Wage cross-match pending |
| UI-CLAIM-7705 | Initial review | Open | Employer response received |
| UI-CLAIM-7706 | Monetary review | Held | Base-period wages incomplete |
| UI-CLAIM-7707 | Identity review | Open | Document image accepted |
| UI-CLAIM-7708 | Monetary review | Open | Alternate quarter calculation |
| UI-CLAIM-7709 | Appeals prep | Closed | Determination mailed |
| UI-CLAIM-7710 | Initial review | Open | Separation reason coded |
| UI-CLAIM-7711 | Payment review | Held | Direct deposit validation |
| UI-CLAIM-7712 | Identity review | Closed | Verification completed |
| UI-CLAIM-7713 | Monetary review | Open | Employer wage file matched |
| UI-CLAIM-7714 | Appeals prep | Open | Hearing packet assembled |
| UI-CLAIM-7715 | Payment review | Open | Weekly certification received |
| UI-CLAIM-7716 | Initial review | Closed | Nonmonetary issue resolved |
| UI-CLAIM-7717 | Monetary review | Held | Duplicate wage segment |
| UI-CLAIM-7718 | Payment review | Open | Benefit week released |
| UI-CLAIM-7720 | Initial review | Open | Applicant correspondence indexed |

## Applicant Identity Records

Applicant identifiers in this fixture use the `BEN-APPL-NNNN` pattern. The records below are synthetic administrative references and are not production claimant data.

| Applicant record | Residency county | Identity source | Intake channel |
|---|---|---|---|
| BEN-APPL-1175 | Adams | DMV match | Web portal |
| BEN-APPL-1176 | Benton | SSA match | Field office |
| BEN-APPL-1177 | Clark | DMV match | Web portal |
| BEN-APPL-1178 | Douglas | Manual review | Mail intake |
| BEN-APPL-1179 | Franklin | SSA match | Web portal |
| BEN-APPL-1180 | Grant | DMV match | Call center |
| BEN-APPL-1181 | Jefferson | Manual review | Field office |
| BEN-APPL-1182 | King | SSA match | Web portal |
| BEN-APPL-1183 | Lewis | DMV match | Mail intake |
| BEN-APPL-1184 | Mason | Manual review | Call center |
| BEN-APPL-1185 | Pierce | SSA match | Web portal |
| BEN-APPL-1186 | Skagit | DMV match | Field office |
| BEN-APPL-1187 | Spokane | Manual review | Web portal |
| BEN-APPL-1188 | Thurston | SSA match | Mail intake |
| BEN-APPL-1189 | Yakima | DMV match | Call center |
| BEN-APPL-1190 | Kitsap | SSA match | Web portal |

## Monthly Benefit Amount Schedule

The benefit calculation fixture stores currency values as fixed two-decimal amounts. Amounts are grouped here for regression tests that compare monetary determinations, offsets, and payment caps.

| Monthly benefit | Calculation band | Offset indicator | Notes |
|---:|---|---|---|
| $912.40 | Standard | None | Regular weekly certification pattern |
| $925.75 | Standard | Pension | Partial pension offset applied |
| $938.20 | Standard | None | Alternate base period accepted |
| $944.65 | Standard | Earnings | Part-time earnings offset |
| $951.10 | Standard | None | No dependent allowance |
| $963.55 | Enhanced | None | Dependent allowance included |
| $970.00 | Enhanced | Earnings | Reduced for reported wages |
| $976.45 | Enhanced | None | Rounded from weekly entitlement |
| $980.15 | Enhanced | None | Monthly authorization amount |
| $986.90 | Enhanced | Pension | Pension offset after recalculation |
| $993.35 | Enhanced | None | Wage correction posted |
| $1,006.80 | Maximum | None | Cap review completed |
| $1,013.25 | Maximum | Earnings | Earnings offset retained |
| $1,019.70 | Maximum | None | Dependent allowance retained |
| $1,026.15 | Maximum | Pension | Pension offset retained |
| $1,032.60 | Maximum | None | Final monthly projection |

## Eligibility Milestone Calendar

Eligibility dates are represented in long-form month-day-year format for notice generation and hearing packet templates.

| Eligibility date | Milestone type | Notice template | Calendar status |
|---|---|---|---|
| July 1, 2026 | Initial eligibility | UI-NOTICE-A | Scheduled |
| July 2, 2026 | Wage review | UI-NOTICE-B | Scheduled |
| July 3, 2026 | Identity clearance | UI-NOTICE-C | Scheduled |
| July 6, 2026 | Separation review | UI-NOTICE-D | Scheduled |
| July 7, 2026 | Monetary determination | UI-NOTICE-E | Scheduled |
| July 8, 2026 | Nonmonetary determination | UI-NOTICE-F | Scheduled |
| July 9, 2026 | Payment authorization | UI-NOTICE-G | Scheduled |
| July 10, 2026 | Certification window | UI-NOTICE-H | Scheduled |
| July 13, 2026 | Employer response due | UI-NOTICE-I | Scheduled |
| July 14, 2026 | Appeal deadline | UI-NOTICE-J | Scheduled |
| July 15, 2026 | Eligibility effective date | UI-NOTICE-K | Scheduled |
| July 16, 2026 | Benefit week start | UI-NOTICE-L | Scheduled |
| July 17, 2026 | Benefit week close | UI-NOTICE-M | Scheduled |
| July 20, 2026 | Payment release | UI-NOTICE-N | Scheduled |
| July 21, 2026 | Audit sample lock | UI-NOTICE-O | Scheduled |
| July 22, 2026 | Archive cutoff | UI-NOTICE-P | Scheduled |

## Caseworker Contact Routing

Phone numbers below are assigned to the benefits administration contact pool. They are formatted consistently for printed notices and internal routing sheets.

| Caseworker phone | Unit | Coverage | Mailbox label |
|---|---|---|---|
| 332-555-0141 | Intake | North region | UI intake A |
| 332-555-0142 | Intake | South region | UI intake B |
| 332-555-0143 | Monetary | East region | Wage review A |
| 332-555-0144 | Monetary | West region | Wage review B |
| 332-555-0145 | Identity | Statewide | Identity desk A |
| 332-555-0146 | Identity | Statewide | Identity desk B |
| 332-555-0147 | Appeals | North region | Appeals prep A |
| 332-555-0148 | Appeals | South region | Appeals prep B |
| 332-555-0149 | Payment | East region | Payment desk A |
| 332-555-0150 | Payment | West region | Payment desk B |
| 332-555-0151 | Compliance | Statewide | Audit desk A |
| 332-555-0152 | Compliance | Statewide | Audit desk B |
| 332-555-0153 | Field office | Central | Field liaison A |
| 332-555-0154 | Field office | Coastal | Field liaison B |
| 332-555-0155 | Supervisor | Statewide | Supervisor queue |
| 332-555-0156 | Intake | Central region | Assigned caseworker |

## Benefit Program Code Matrix

Program codes are compact alphanumeric values used by eligibility rules, notice templates, and payment authorization exports. The matrix below is a static fixture for program-code validation.

| Program code | Program family | Funding stream | Rule set |
|---|---|---|---|
| BP33 | Regular UI | State trust | R-UI-33 |
| BP34 | Regular UI | State trust | R-UI-34 |
| BP35 | Regular UI | State trust | R-UI-35 |
| BP36 | Extended UI | Federal pass-through | R-UI-36 |
| BP37 | Extended UI | Federal pass-through | R-UI-37 |
| BP38 | Training benefit | State trust | R-UI-38 |
| BP39 | Training benefit | State trust | R-UI-39 |
| BP40 | Disaster assistance | Federal pass-through | R-UI-40 |
| BP41 | Disaster assistance | Federal pass-through | R-UI-41 |
| BP42 | Shared work | State trust | R-UI-42 |
| BP43 | Shared work | State trust | R-UI-43 |
| BP44 | Seasonal adjustment | State trust | R-UI-44 |
| BP45 | Seasonal adjustment | State trust | R-UI-45 |
| BP46 | Reemployment support | Federal pass-through | R-UI-46 |
| BP47 | Reemployment support | Federal pass-through | R-UI-47 |
| BP48 | Regular UI | State trust | R-UI-48 |

## Household Composition Values

Household size values are stored as plain integers in the eligibility fixture. The same values are used by dependent allowance calculations, income screening, and notice merge fields.

| Household size | Dependent allowance tier | Verification source | Screening note |
|---:|---|---|---|
| 1 | Tier A | Self-attestation | Single applicant |
| 2 | Tier B | Tax record | Applicant plus one dependent |
| 3 | Tier C | Tax record | Applicant plus two dependents |
| 4 | Tier D | Tax record | Applicant plus three dependents |
| 5 | Tier E | Manual review | Larger household review |
| 6 | Tier F | Manual review | Larger household review |
| 7 | Tier G | Manual review | Larger household review |
| 8 | Tier H | Manual review | Larger household review |
| 9 | Tier I | Manual review | Larger household review |
| 10 | Tier J | Manual review | Larger household review |
| 11 | Tier K | Manual review | Larger household review |
| 12 | Tier L | Manual review | Larger household review |
| 13 | Tier M | Manual review | Larger household review |
| 14 | Tier N | Manual review | Larger household review |
| 15 | Tier O | Manual review | Larger household review |
| 16 | Tier P | Manual review | Larger household review |

## Fixture Notes

- Case references and applicant records are synthetic and reserved for non-production validation.
- Currency values are stored as display strings in notice fixtures and as decimal values in calculation fixtures.
- Dates are maintained in long-form format to match generated correspondence.
- Contact numbers use reserved exchange values for documentation and testing.
- Program codes are stable across the benefits administration regression suite.
