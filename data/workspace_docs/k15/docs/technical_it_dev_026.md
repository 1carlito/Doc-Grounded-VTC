# Pinevector Account Provisioning Reference

This repository contains the account setup utilities used by the Pinevector operations team for organization onboarding, SCIM-backed user creation, and invitation delivery. The scripts are intended for internal administrative workflows and are normally executed from the `ops-accounting` runner image after environment configuration has been loaded from Vault or a local `.env.account-setup` file.

## Scope

The account setup workflow covers:

- creating or locating an organization record;
- validating the user directory source for the organization;
- staging user identities for SCIM synchronization;
- issuing invitation links when the organization policy allows email-based onboarding;
- recording audit metadata for support and compliance review.

The Riverbend tenant is managed through the Pinevector admin console and the same provisioning CLI used for other Besimple-hosted tenants.

## Repository Layout

```text
account-setup/
├── README.md
├── bin/
│   ├── provision-account
│   ├── reconcile-scim
│   └── resend-invites
├── config/
│   ├── account-setup.env.example
│   ├── org-routing.yml
│   └── invite-policies.yml
├── docs/
│   ├── admin-console.md
│   ├── scim-directory.md
│   └── troubleshooting.md
└── fixtures/
    ├── riverbend-users.csv
    ├── sandbox-users.csv
    └── suspended-users.csv
```

## Account Environment Variables

The following keys are recognized by `bin/provision-account` and the SCIM reconciliation worker. Values are normally injected by the deployment profile; the example file keeps only names and safe defaults. All keys in this table belong to the account setup namespace and may appear in `.env.account-setup`, CI variables, or the Vault path `secret/pinevector/account-setup`.

| Variable | Purpose | Example value |
|---|---|---|
| `ACCOUNT_SETUP_REGION` | Region selector for tenant bootstrap jobs. | `us-central` |
| `ACCOUNT_SETUP_PROFILE` | Named profile used by the provisioning runner. | `riverbend-admin` |
| `SCIM_DIRECTORY_ID` | Directory identifier used for SCIM lookups. | `dir_riverbend_01` |
| `SCIM_TENANT_SLUG` | Tenant slug sent to the SCIM gateway. | `riverbend` |
| `SCIM_INVITE_MODE` | Invitation behavior for SCIM-created users. | `restricted` |
| `SCIM_SYNC_WINDOW` | Maximum age of directory records considered fresh. | `15m` |
| `SCIM_RETRY_LIMIT` | Retry count for transient directory failures. | `4` |
| `SCIM_BATCH_SIZE` | Number of users submitted per SCIM batch. | `50` |
| `SCIM_AUDIT_STREAM` | Audit stream name for account events. | `acct-riverbend` |
| `SCIM_DEFAULT_ROLE` | Default role assigned when no group mapping exists. | `member` |
| `SCIM_GROUP_FILTER` | Group filter expression for eligible users. | `pinevector-enabled` |
| `SCIM_EMAIL_DOMAIN` | Expected email domain for imported identities. | `patchbay.example.net` |
| `SCIM_DEPROVISION_MODE` | Behavior for users removed from the directory. | `suspend` |
| `SCIM_WEBHOOK_SECRET` | Secret reference for SCIM webhook verification. | `vault:scim/webhook` |
| `SCIM_ADMIN_CONTACT` | Operational contact for directory exceptions. | `ops-admin@patchbay.example.net` |
| `SCIM_PROVISION_TIMEOUT` | Timeout for a single provisioning transaction. | `90s` |

## User Import Fixture

The CSV fixture below is representative of the Riverbend account setup import format. The `email` column is the immutable login identifier. The `external_id` column must match the upstream directory record when SCIM is enabled.

```csv
email,display_name,external_id,role,status
mara-lin@patchbay.example.net,Mara Lin,rb-usr-1001,admin,active
noel-park@patchbay.example.net,Noel Park,rb-usr-1002,member,active
dima-yost@patchbay.example.net,Dima Yost,rb-usr-1003,member,pending
soren-kai@patchbay.example.net,Soren Kai,rb-usr-1004,member,active
ivana-reed@patchbay.example.net,Ivana Reed,rb-usr-1005,billing,active
teo-malik@patchbay.example.net,Teo Malik,rb-usr-1006,member,pending
lena-cho@patchbay.example.net,Lena Cho,rb-usr-1007,member,active
omar-voss@patchbay.example.net,Omar Voss,rb-usr-1008,viewer,active
nina-bell@patchbay.example.net,Nina Bell,rb-usr-1009,member,suspended
pavel-ross@patchbay.example.net,Pavel Ross,rb-usr-1010,member,active
rhea-stone@patchbay.example.net,Rhea Stone,rb-usr-1011,admin,active
cato-wynn@patchbay.example.net,Cato Wynn,rb-usr-1012,member,pending
mina-hale@patchbay.example.net,Mina Hale,rb-usr-1013,viewer,active
eli-frost@patchbay.example.net,Eli Frost,rb-usr-1014,member,active
talia-moss@patchbay.example.net,Talia Moss,rb-usr-1015,member,pending
jules-arden@patchbay.example.net,Jules Arden,rb-usr-1016,billing,active
```

## Admin Console Routes

The admin console is hosted under `admin.pinevector.besimple.com`. Routes listed here are stable bookmarks used by support, implementation engineering, and tenant operations. Access is controlled by the `pinevector-admin` SSO group and audited per route.

| Route | Description |
|---|---|
| `https://admin.pinevector.besimple.com/orgs/riverbend/overview` | Organization summary and plan metadata. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/settings` | Tenant-level settings and feature gates. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/users` | User list, invitation state, and role assignment. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/groups` | Group mapping and SCIM group visibility. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/invitations` | Invitation queue and delivery history. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/scim` | SCIM connector status and directory metadata. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/audit` | Account setup and administrative audit events. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/billing` | Billing contacts and subscription state. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/domains` | Verified email domains and login restrictions. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/roles` | Role templates and permission bundles. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/security` | Security policy, MFA, and session controls. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/webhooks` | Webhook endpoints and delivery attempts. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/api-keys` | API key inventory and rotation metadata. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/imports` | CSV and directory import job history. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/support` | Support notes and escalation ownership. |
| `https://admin.pinevector.besimple.com/orgs/riverbend/exports` | Export jobs for compliance and reporting. |

## Provisioning CLI Reference

The `provision-account` command accepts a tenant slug, an input source, and one or more behavior flags. Flags are parsed by the internal runner before the job is submitted to the account setup queue.

```text
Usage:
  bin/provision-account --org <slug> --source <path> [flags]

Flags:
  --dry-run                 Validate input and policy without writing records.
  --apply                   Commit staged account changes.
  --invite-only             Create invitations without activating direct login.
  --sync-scim               Reconcile users against the configured SCIM directory.
  --skip-email              Suppress outbound invitation email delivery.
  --force-domain            Require imported users to match the verified domain.
  --allow-external          Permit users outside the tenant email domain.
  --role-map                Apply role mappings from config/invite-policies.yml.
  --no-role-map             Ignore configured role mappings for this run.
  --audit-log               Emit detailed audit events for each user mutation.
  --quiet                   Reduce console output to warnings and errors.
  --verbose                 Include request identifiers and timing details.
  --resume                  Continue from the last checkpoint for the same job key.
  --reset-checkpoint        Clear the checkpoint before staging users.
  --notify-admins           Send completion summary to tenant administrators.
  --suspend-missing         Suspend users absent from the import source.
```

Example job manifest:

```yaml
job: riverbend-account-setup
org: riverbend
source: fixtures/riverbend-users.csv
profile: riverbend-admin
flags:
  - --apply
  - --sync-scim
  - --invite-only
  - --audit-log
  - --notify-admins
```

## Operational Notes

- Account setup jobs write checkpoints under `s3://pinevector-ops-checkpoints/account-setup/` using the organization slug and source checksum.
- Invitation delivery is idempotent for the same user email and organization pair.
- SCIM reconciliation treats `pending` users as eligible for invitation refresh but not for automatic suspension.
- Admin console changes made outside the CLI are still captured in the audit stream when the route is listed in the console route registry.
- The import fixture is not authoritative after the first successful synchronization; the directory source becomes the system of record when `SCIM_DIRECTORY_ID` is configured.

## Troubleshooting Matrix

| Symptom | Likely area | Reference |
|---|---|---|
| Imported user remains pending | Invitation policy or email delivery | `docs/troubleshooting.md#pending-invites` |
| User appears twice in audit events | Retry after checkpoint resume | `docs/troubleshooting.md#audit-duplicates` |
| SCIM group is ignored | Group filter or role map | `docs/scim-directory.md#group-filtering` |
| Admin route returns 403 | SSO group or route permission | `docs/admin-console.md#access-control` |
| Domain validation fails | Verified domain registry | `docs/admin-console.md#domains` |
