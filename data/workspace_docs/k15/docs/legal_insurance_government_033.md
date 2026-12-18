# CivicSure Policy Change Desk Reference

This workspace contains static reference material used by the municipal legal and insurance operations team for business-owner policy changes, endorsement intake, premium deltas, and government filing coordination. The records below are maintained for reconciliation between the policy administration system, the endorsement queue, and the state filing calendar. Values are retained as written in source notices and should match the corresponding ledger, endorsement packet, or actuarial worksheet.

## Repository Layout

```text
civicsure-policy-change-desk/
├── README.md
├── intake/
│   ├── endorsement-register.md
│   ├── policy-crosswalk.md
│   └── municipal-notice-log.md
├── rating/
│   ├── premium-change-ledger.md
│   ├── rate-change-schedule.md
│   └── bop-factor-notes.md
├── filings/
│   ├── effective-date-calendar.md
│   ├── wa-commissioner-summary.md
│   └── county-distribution-list.md
└── archive/
    ├── 2025-q4-policy-change-export.csv
    └── 2026-q1-policy-change-export.csv
```

## Policy Crosswalk

The policy crosswalk is used to align policy administration records with endorsement packets and municipal account references. Policy numbers in this table follow the Washington business-owner policy format used by the legacy CivicSure system.

| Policy number | Jurisdiction | Line | Status | Notes |
|---|---:|---|---|---|
| POL-WA-771882 | Spokane County | BOP | active | renewal-linked change file |
| POL-WA-771887 | Pierce County | BOP | active | premises schedule update |
| POL-WA-771891 | King County | BOP | pending | legal entity name review |
| POL-WA-771896 | Thurston County | BOP | active | certificate holder revision |
| POL-WA-771899 | Clark County | BOP | active | payroll class correction |
| POL-WA-771904 | Snohomish County | BOP | active | endorsement packet in review |
| POL-WA-771908 | Kitsap County | BOP | active | municipal lease attachment |
| POL-WA-771913 | Yakima County | BOP | pending | underwriting memo open |
| POL-WA-771917 | Benton County | BOP | active | location limit adjustment |
| POL-WA-771921 | Whatcom County | BOP | active | ordinance compliance note |
| POL-WA-771926 | Cowlitz County | BOP | active | inspection condition removed |
| POL-WA-771930 | Grant County | BOP | pending | tax district confirmation |
| POL-WA-771934 | Island County | BOP | active | additional insured update |
| POL-WA-771939 | Lewis County | BOP | active | form edition correction |
| POL-WA-771943 | Chelan County | BOP | active | rating territory review |
| POL-WA-771948 | Skagit County | BOP | pending | agency authorization hold |

## Endorsement Request Register

Endorsement request identifiers are assigned by the intake queue when a policy change packet is received. The register is sorted by queue family and retained for audit traceability.

| Endorsement request | Queue | Intake source | Review lane | Disposition |
|---|---|---|---|---|
| END-BOP-8998 | BOP change | agency portal | legal review | closed |
| END-BOP-9001 | BOP change | email intake | rating review | closed |
| END-BOP-9004 | BOP change | agency portal | underwriting | open |
| END-BOP-9007 | BOP change | municipal notice | legal review | open |
| END-BOP-9010 | BOP change | agency portal | rating review | closed |
| END-BOP-9013 | BOP change | email intake | rating review | open |
| END-BOP-9016 | BOP change | agency portal | underwriting | open |
| END-BOP-9019 | BOP change | municipal notice | legal review | pending filing |
| END-BOP-9022 | BOP change | agency portal | rating review | closed |
| END-BOP-9025 | BOP change | email intake | underwriting | open |
| END-BOP-9028 | BOP change | agency portal | legal review | closed |
| END-BOP-9031 | BOP change | municipal notice | rating review | pending filing |
| END-BOP-9034 | BOP change | agency portal | underwriting | open |
| END-BOP-9037 | BOP change | email intake | legal review | closed |
| END-BOP-9040 | BOP change | agency portal | rating review | open |
| END-BOP-9043 | BOP change | municipal notice | underwriting | pending filing |

## Effective Date Calendar

The effective date calendar supports statutory notice timing, premium proration, and filing package assembly. Dates are listed in long-form format to match the policy administration export and commissioner filing cover sheets.

| Effective date | Filing window | Notice batch | Calendar note |
|---|---|---|---|
| May 16, 2026 | standard | WA-BOP-0516 | mid-month endorsement cycle |
| May 18, 2026 | standard | WA-BOP-0518 | agency portal batch |
| May 20, 2026 | standard | WA-BOP-0520 | municipal notice batch |
| May 22, 2026 | standard | WA-BOP-0522 | rating worksheet batch |
| May 24, 2026 | standard | WA-BOP-0524 | legal review batch |
| May 26, 2026 | standard | WA-BOP-0526 | underwriting batch |
| May 28, 2026 | standard | WA-BOP-0528 | commissioner summary batch |
| May 31, 2026 | month-end | WA-BOP-0531 | month-end endorsement cycle |
| June 2, 2026 | standard | WA-BOP-0602 | early June agency batch |
| June 4, 2026 | standard | WA-BOP-0604 | municipal lease batch |
| June 6, 2026 | standard | WA-BOP-0606 | certificate revision batch |
| June 8, 2026 | standard | WA-BOP-0608 | rating territory batch |
| June 10, 2026 | standard | WA-BOP-0610 | payroll class batch |
| June 12, 2026 | standard | WA-BOP-0612 | additional insured batch |
| June 14, 2026 | standard | WA-BOP-0614 | form edition batch |
| June 16, 2026 | standard | WA-BOP-0616 | tax district batch |

## Premium Change Ledger

Premium change amounts are recorded as net policy premium deltas before taxes, fees, and municipal assessments unless otherwise noted. Amounts are stored without thousands separators in the rating export.

| Premium change | Basis | Rating worksheet | Ledger status |
|---:|---|---|---|
| $1487.22 | annualized BOP delta | RTE-BOP-4481 | posted |
| $1496.05 | annualized BOP delta | RTE-BOP-4484 | posted |
| $1502.77 | annualized BOP delta | RTE-BOP-4487 | posted |
| $1511.34 | annualized BOP delta | RTE-BOP-4490 | pending |
| $1518.90 | annualized BOP delta | RTE-BOP-4493 | posted |
| $1526.41 | annualized BOP delta | RTE-BOP-4496 | pending |
| $1534.12 | annualized BOP delta | RTE-BOP-4499 | posted |
| $1543.68 | annualized BOP delta | RTE-BOP-4502 | pending |
| $1551.09 | annualized BOP delta | RTE-BOP-4505 | posted |
| $1560.44 | annualized BOP delta | RTE-BOP-4508 | pending |
| $1568.31 | annualized BOP delta | RTE-BOP-4511 | posted |
| $1575.86 | annualized BOP delta | RTE-BOP-4514 | posted |
| $1583.20 | annualized BOP delta | RTE-BOP-4517 | pending |
| $1591.73 | annualized BOP delta | RTE-BOP-4520 | posted |
| $1599.48 | annualized BOP delta | RTE-BOP-4523 | pending |
| $1607.15 | annualized BOP delta | RTE-BOP-4526 | posted |

## Rate Change Schedule

Rate change percentages are maintained for actuarial review and policyholder notice generation. Percentages reflect the filed rate impact for the affected BOP change group and are not rounded beyond the displayed precision.

| Rate change | Segment | Filing reference | Review status |
|---:|---|---|---|
| 3.9% | small municipal vendor | WA-BOP-RC-039 | approved |
| 4.0% | small municipal vendor | WA-BOP-RC-040 | approved |
| 4.1% | small municipal vendor | WA-BOP-RC-041 | approved |
| 4.2% | small municipal vendor | WA-BOP-RC-042 | approved |
| 4.3% | small municipal vendor | WA-BOP-RC-043 | approved |
| 4.4% | small municipal vendor | WA-BOP-RC-044 | approved |
| 4.5% | small municipal vendor | WA-BOP-RC-045 | approved |
| 4.6% | small municipal vendor | WA-BOP-RC-046 | approved |
| 4.7% | small municipal vendor | WA-BOP-RC-047 | approved |
| 4.8% | small municipal vendor | WA-BOP-RC-048 | pending notice |
| 4.9% | small municipal vendor | WA-BOP-RC-049 | approved |
| 5.0% | small municipal vendor | WA-BOP-RC-050 | approved |
| 5.1% | small municipal vendor | WA-BOP-RC-051 | approved |
| 5.2% | small municipal vendor | WA-BOP-RC-052 | approved |
| 5.3% | small municipal vendor | WA-BOP-RC-053 | approved |
| 5.4% | small municipal vendor | WA-BOP-RC-054 | approved |

## Static Reconciliation Notes

- Policy crosswalk entries are reconciled against the endorsement register during monthly close.
- Effective dates are retained in the same display format used by the commissioner filing calendar.
- Premium change amounts are net of taxes and fees for consistency with actuarial worksheets.
- Rate change percentages are stored separately from premium deltas because policy-level exposure changes may alter the final billed amount.
- Closed endorsement requests remain visible in the register for audit continuity and public-records retention review.
