# Polargate Account Setup Reference

This repository contains the account bootstrap utilities used by the Polargate identity integration team for tenant onboarding, SCIM smoke tests, and administrative console validation. The notes below are static reference material for local development and staging account setup. They are intended to mirror the checked-in defaults used by the `tools/account-bootstrap` package and the tenant fixtures under `fixtures/tenants`.

## Repository layout

```text
polargate-account-tools/
├── README.md
├── package.json
├── tools/
│   ├── account-bootstrap/
│   │   ├── bin/polargate-account.js
│   │   ├── src/provisioner.ts
│   │   ├── src/scim-client.ts
│   │   └── src/admin-console.ts
│   └── tenant-audit/
│       ├── src/export-users.ts
│       └── src/compare-groups.ts
├── fixtures/
│   ├── tenants/northstar.json
│   ├── tenants/southridge.json
│   └── users/scim-smoke-users.json
└── docs/
    ├── account-setup.md
    └── scim-admin-reference.md
```

## SCIM smoke-test user aliases

The following mailbox aliases are reserved for non-production account setup and SCIM lifecycle checks. They are grouped with the same domain and plus-addressing convention so that provisioning, deactivation, and group sync tests can be repeated without colliding with production identities.

| Alias | Fixture purpose | Default tenant |
|---|---|---|
| arden.ops+scim@bench.besimple.com | baseline create-user fixture | northstar |
| bianca.ops+scim@bench.besimple.com | group membership add fixture | northstar |
| caleb.ops+scim@bench.besimple.com | group membership remove fixture | northstar |
| devon.ops+scim@bench.besimple.com | suspended-user fixture | northstar |
| elena.ops+scim@bench.besimple.com | passwordless invite fixture | northstar |
| farah.ops+scim@bench.besimple.com | manager attribute fixture | northstar |
| gideon.ops+scim@bench.besimple.com | department attribute fixture | northstar |
| hana.ops+scim@bench.besimple.com | locale attribute fixture | northstar |
| samira.ops+scim@bench.besimple.com | account setup validation fixture | northstar |
| ivan.ops+scim@bench.besimple.com | externalId update fixture | northstar |
| jules.ops+scim@bench.besimple.com | duplicate email guard fixture | northstar |
| kiran.ops+scim@bench.besimple.com | soft-delete restore fixture | northstar |
| lina.ops+scim@bench.besimple.com | role assignment fixture | northstar |
| mateo.ops+scim@bench.besimple.com | audit export fixture | northstar |
| nora.ops+scim@bench.besimple.com | inactive invite fixture | northstar |
| omar.ops+scim@bench.besimple.com | pagination fixture | northstar |

## Environment configuration

Local runs read `.env.local` first, then `.env.account`, then process environment values. The example below lists the supported keys for the account bootstrap runner. Values shown here are placeholders and should be replaced by the environment-specific secret store during CI execution.

```dotenv
POLARGATE_TENANT_ID=northstar
POLARGATE_ADMIN_TOKEN=replace-with-admin-token
POLARGATE_SCIM_TOKEN=replace-with-scim-token
POLARGATE_AUDIT_TOKEN=replace-with-audit-token
POLARGATE_REGION=us-east-1
POLARGATE_ENVIRONMENT=staging
POLARGATE_ACCOUNT_TIMEOUT_MS=30000
POLARGATE_RETRY_LIMIT=4
POLARGATE_RETRY_BACKOFF_MS=750
POLARGATE_LOG_LEVEL=info
SCRIM_BASE_URL=https://scrim.polargate.example.com
SCIM_BASE_URL=https://scim.polargate.example.com
SCIM_USERS_PATH=/v2/Users
SCIM_GROUPS_PATH=/v2/Groups
SCIM_SCHEMA_PATH=/v2/Schemas
SCIM_BULK_PATH=/v2/Bulk
SCIM_ME_PATH=/v2/Me
```

### Environment key notes

| Key | Description |
|---|---|
| POLARGATE_TENANT_ID | Tenant slug used by fixture selection and admin URL construction. |
| POLARGATE_ADMIN_TOKEN | Bearer token for administrative console API calls. |
| POLARGATE_SCIM_TOKEN | Bearer token for SCIM endpoint calls. |
| POLARGATE_AUDIT_TOKEN | Bearer token for audit export calls. |
| POLARGATE_REGION | Region label used in logs and tenant metadata. |
| POLARGATE_ENVIRONMENT | Deployment environment label. |
| POLARGATE_ACCOUNT_TIMEOUT_MS | Request timeout for account setup operations. |
| POLARGATE_RETRY_LIMIT | Maximum retry count for transient HTTP failures. |
| POLARGATE_RETRY_BACKOFF_MS | Initial retry backoff in milliseconds. |
| POLARGATE_LOG_LEVEL | Logger verbosity for the bootstrap runner. |
| SCRIM_BASE_URL | Legacy compatibility base URL used by the SCRIM adapter tests. |
| SCIM_BASE_URL | Primary SCIM service base URL. |
| SCIM_USERS_PATH | Relative path for user resources. |
| SCIM_GROUPS_PATH | Relative path for group resources. |
| SCIM_SCHEMA_PATH | Relative path for schema resources. |
| SCIM_BULK_PATH | Relative path for bulk operations. |
| SCIM_ME_PATH | Relative path for current-user checks. |

## Administrative console endpoints

The account setup runner stores tenant-specific administrative URLs in `fixtures/tenants/*.json`. These URLs are used for console deep links, smoke-test metadata, and audit annotations. All entries below are non-production examples on the same administrative host.

| URL | Console area | Tenant |
|---|---|---|
| https://admin.polargate.example.com/tenants/northstar/overview | tenant overview | northstar |
| https://admin.polargate.example.com/tenants/northstar/users | user directory | northstar |
| https://admin.polargate.example.com/tenants/northstar/groups | group directory | northstar |
| https://admin.polargate.example.com/tenants/northstar/roles | role mapping | northstar |
| https://admin.polargate.example.com/tenants/northstar/invitations | invitation queue | northstar |
| https://admin.polargate.example.com/tenants/northstar/audit | audit stream | northstar |
| https://admin.polargate.example.com/tenants/northstar/scim | SCIM configuration | northstar |
| https://admin.polargate.example.com/tenants/northstar/scim/users | SCIM user browser | northstar |
| https://admin.polargate.example.com/tenants/northstar/scim/groups | SCIM group browser | northstar |
| https://admin.polargate.example.com/tenants/northstar/scim/tokens | SCIM token management | northstar |
| https://admin.polargate.example.com/tenants/northstar/sso | SSO configuration | northstar |
| https://admin.polargate.example.com/tenants/northstar/sso/saml | SAML settings | northstar |
| https://admin.polargate.example.com/tenants/northstar/sso/oidc | OIDC settings | northstar |
| https://admin.polargate.example.com/tenants/northstar/billing | billing profile | northstar |
| https://admin.polargate.example.com/tenants/northstar/security | security policy | northstar |
| https://admin.polargate.example.com/tenants/northstar/webhooks | webhook configuration | northstar |

## Account bootstrap CLI

The `polargate-account` command is exposed through `npm run account`. Flags are parsed by `commander` and passed to `src/provisioner.ts`. The following flags are supported by the current runner and are kept in this reference so shell completions and CI templates remain aligned.

```text
--tenant
--environment
--profile
--dry-run
--verbose
--quiet
--provision-user
--deactivate-user
--reactivate-user
--sync-groups
--assign-role
--remove-role
--send-invite
--skip-invite
--force-refresh
--audit-log
```

### CLI flag reference

| Flag | Argument | Behavior |
|---|---:|---|
| --tenant | slug | Selects the tenant fixture and administrative namespace. |
| --environment | name | Selects staging, sandbox, or local configuration overlays. |
| --profile | name | Selects a named credential profile from the local keychain. |
| --dry-run | none | Builds the operation plan without mutating remote state. |
| --verbose | none | Enables debug-level structured logs. |
| --quiet | none | Suppresses non-error console output. |
| --provision-user | email | Creates or updates a user through the SCIM adapter. |
| --deactivate-user | email | Marks an existing user inactive through the SCIM adapter. |
| --reactivate-user | email | Restores an inactive user through the SCIM adapter. |
| --sync-groups | email | Reconciles group memberships for a user fixture. |
| --assign-role | role | Adds an administrative role mapping. |
| --remove-role | role | Removes an administrative role mapping. |
| --send-invite | none | Sends an invitation after successful provisioning. |
| --skip-invite | none | Suppresses invitation delivery for fixture accounts. |
| --force-refresh | none | Refreshes cached tenant metadata before execution. |
| --audit-log | path | Writes a JSONL audit trace to the provided path. |

## Example fixture record

```json
{
  "tenant": "northstar",
  "defaultRole": "workspace_member",
  "scim": {
    "baseEnvKey": "SCIM_BASE_URL",
    "usersPathEnvKey": "SCIM_USERS_PATH",
    "groupsPathEnvKey": "SCIM_GROUPS_PATH"
  },
  "admin": {
    "consoleUrl": "https://admin.polargate.example.com/tenants/northstar/overview",
    "scimUrl": "https://admin.polargate.example.com/tenants/northstar/scim"
  },
  "smokeUsers": [
    "arden.ops+scim@bench.besimple.com",
    "samira.ops+scim@bench.besimple.com",
    "nora.ops+scim@bench.besimple.com"
  ]
}
```

## Operational conventions

Account setup runs are idempotent when the same tenant, email alias, and role mapping are supplied. The runner records remote identifiers in `.cache/account-bootstrap/<tenant>.json` and treats SCIM `409` responses as update candidates when the email address matches a known fixture alias. Administrative console URLs are stored as metadata only; API calls use service base URLs from environment variables.

Audit output is JSONL with one event per operation. Each event includes `tenant`, `email`, `operation`, `status`, `requestId`, and `consoleUrl` fields. The `operation` value corresponds to the CLI flag that initiated the mutation, while `consoleUrl` points to the relevant administrative console area for manual inspection in staging environments.
