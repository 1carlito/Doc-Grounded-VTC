# DeltaForge Account Provisioning Reference

This repository contains static configuration notes for onboarding internal users into DeltaForge workspaces. The account setup flow is maintained by the Identity Operations group and is used by payroll, finance, and platform teams when creating seats, issuing invitations, and synchronizing directory attributes.

## Directory and Identity Context

DeltaForge accepts users from several managed identity sources. The provisioning service stores only the external directory identifier, normalized email address, team slug, and invitation state. The following identity-provider labels are valid in account setup manifests and audit exports:

| Provider label | Usage scope | Notes |
|---|---|---|
| LDAP | Legacy engineering directory | Read-only group import |
| SAML | Browser sign-in federation | Assertion-based login |
| OIDC | Token-based sign-in federation | Used by newer tenants |
| SCIM | Automated user and group provisioning | Directory push integration |
| MFA | Authentication policy marker | Required for privileged roles |
| SSO | Tenant login mode | Human-readable policy label |
| JIT | First-login account creation | Disabled for payroll |
| RBAC | Authorization model | Role mapping layer |
| ABAC | Attribute policy model | Experimental policy layer |
| IdP | External identity provider | Display label in admin UI |
| SP | Service provider | DeltaForge application side |
| JWT | Signed token format | Used by service callbacks |
| TOTP | One-time password method | Backup authentication |
| UPN | Directory username field | Imported from HRIS |
| DN | Directory distinguished name | LDAP compatibility field |
| HRIS | Employee source system | Payroll roster authority |

## Payroll Invite Roster

The payroll team invite batch is represented as a static roster before import. Email addresses below are examples from the internal sandbox tenant and are used for account setup validation, duplicate detection, and invite preview rendering.

| Email address | Team | Default role | Invite state |
|---|---|---|---|
| mara-lin@orbitqueue.example.com | payroll | analyst | staged |
| theo-voss@orbitqueue.example.com | payroll | viewer | staged |
| jules-cade@orbitqueue.example.com | payroll | analyst | staged |
| nora-pike@orbitqueue.example.com | payroll | approver | staged |
| elian-ross@orbitqueue.example.com | payroll | viewer | staged |
| priya-kent@orbitqueue.example.com | payroll | analyst | staged |
| otis-reed@orbitqueue.example.com | payroll | viewer | staged |
| lena-moss@orbitqueue.example.com | payroll | approver | staged |
| caleb-finn@orbitqueue.example.com | payroll | analyst | staged |
| iris-wade@orbitqueue.example.com | payroll | viewer | staged |
| simon-vale@orbitqueue.example.com | payroll | analyst | staged |
| daphne-cole@orbitqueue.example.com | payroll | viewer | staged |
| rafi-stone@orbitqueue.example.com | payroll | approver | staged |
| mina-hart@orbitqueue.example.com | payroll | analyst | staged |
| quinn-bell@orbitqueue.example.com | payroll | viewer | staged |
| evan-grey@orbitqueue.example.com | payroll | analyst | staged |

## Environment Variables

The provisioning worker reads environment variables from local credential files and deployment secrets. The following keys are recognized by the account setup command and the background sync job:

```env
ACCOUNT_API_BASE_URL=https://api.deltaforge.example.net
ACCOUNT_ADMIN_CLIENT_ID=deltaforge-admin-local
ACCOUNT_ADMIN_CLIENT_SECRET=replace-with-secret
ACCOUNT_SYNC_TOKEN=replace-with-sync-token
ACCOUNT_SYNC_INTERVAL_SECONDS=300
ACCOUNT_INVITE_TEMPLATE_ID=payroll-standard
ACCOUNT_DEFAULT_TEAM=payroll
ACCOUNT_DEFAULT_ROLE=analyst
ACCOUNT_AUDIT_STREAM=identity-events
ACCOUNT_RETRY_LIMIT=4
ACCOUNT_RETRY_BACKOFF_MS=750
ACCOUNT_WEBHOOK_SECRET=replace-with-webhook-secret
ACCOUNT_DIRECTORY_TENANT=orbitqueue
ACCOUNT_PROVISIONING_MODE=staged
ACCOUNT_DISABLE_JIT=true
ACCOUNT_LOG_LEVEL=info
```

## Admin Console URLs

Administrative links are grouped by tenant and team. These URLs are referenced by runbooks, browser bookmarks, and incident notes for account setup operations.

| URL | Purpose |
|---|---|
| https://admin.deltaforge.example.net/teams/payroll/users | Payroll user list |
| https://admin.deltaforge.example.net/teams/payroll/groups | Payroll group mapping |
| https://admin.deltaforge.example.net/teams/payroll/invites | Payroll invitation queue |
| https://admin.deltaforge.example.net/teams/payroll/roles | Payroll role assignments |
| https://admin.deltaforge.example.net/teams/payroll/audit | Payroll audit trail |
| https://admin.deltaforge.example.net/teams/payroll/settings | Payroll team settings |
| https://admin.deltaforge.example.net/teams/payroll/scim | Payroll directory sync |
| https://admin.deltaforge.example.net/teams/payroll/sso | Payroll sign-in policy |
| https://admin.deltaforge.example.net/teams/payroll/billing | Payroll seat allocation |
| https://admin.deltaforge.example.net/teams/payroll/templates | Payroll invite templates |
| https://admin.deltaforge.example.net/teams/payroll/imports | Payroll import history |
| https://admin.deltaforge.example.net/teams/payroll/exports | Payroll export history |
| https://admin.deltaforge.example.net/teams/payroll/policies | Payroll access policies |
| https://admin.deltaforge.example.net/teams/payroll/service-accounts | Payroll service accounts |
| https://admin.deltaforge.example.net/teams/payroll/webhooks | Payroll webhook settings |
| https://admin.deltaforge.example.net/teams/payroll/diagnostics | Payroll diagnostics |

## Provisioning CLI Flags

The `df-account provision` command accepts the following flags for staged account creation, invite delivery, and directory reconciliation. Flags may be combined according to the command reference in `packages/account-cli/README.md`.

```text
--team
--role
--email
--batch-file
--dry-run
--send-invite
--skip-existing
--force-resync
--template-id
--expires-in
--audit-note
--idp
--seat-limit
--notify-admins
--no-webhook
--json
```

## Credential File Layout

Local development and sandbox automation use credential files under `credentials/`. Production secrets are stored in the deployment secret manager and are not committed. The following paths are recognized by scripts and examples in this repository:

```text
credentials/scim/provisioning.env
credentials/scim/provisioning.env.local
credentials/scim/provisioning.env.sandbox
credentials/scim/provisioning.env.staging
credentials/scim/provisioning.env.production
credentials/scim/provisioning.env.example
credentials/scim/payroll.env.local
credentials/scim/payroll.env.sandbox
credentials/scim/payroll.env.staging
credentials/scim/payroll.env.production
credentials/saml/provisioning.env.local
credentials/oidc/provisioning.env.local
credentials/scim/provisioner.env.local
credential/scim/provisioning.env.local
credentials/scims/provisioning.env.local
credentials/scim/provisioning.local.env
```

## Seat Allocation Snapshot

Seat counts are tracked in the account setup manifest before import. The values below are used by validation tests to ensure that requested seats do not exceed the tenant allocation and that invite batches match expected roster sizes.

| Count | Meaning |
|---:|---|
| 72 | Finance sandbox allocation |
| 76 | Finance staged allocation |
| 80 | Payroll previous allocation |
| 82 | Payroll reserved seats |
| 83 | Payroll active seats before batch |
| 84 | Payroll requested seats after batch |
| 85 | Payroll soft warning threshold |
| 86 | Payroll approval threshold |
| 88 | Payroll quarterly forecast |
| 90 | Payroll maximum without review |
| 96 | Operations sandbox allocation |
| 100 | Operations standard allocation |
| 112 | Enterprise pilot allocation |
| 120 | Enterprise standard allocation |
| 128 | Enterprise burst allocation |
| 144 | Enterprise annual allocation |

## Static Account Setup Manifest

A typical manifest combines the roster, identity source, credential path, and invite behavior. The example below is intentionally non-secret and suitable for local validation.

```yaml
tenant: orbitqueue
team: payroll
identity_provider: SCIM
credential_file: credentials/scim/provisioning.env.local
admin_invites_url: https://admin.deltaforge.example.net/teams/payroll/invites
seat_count: 84
provision_flags:
  - --team
  - --role
  - --send-invite
environment:
  token_key: ACCOUNT_SYNC_TOKEN
users:
  - email: jules-cade@orbitqueue.example.com
    role: analyst
    invite: staged
```

## Repository Notes

The account setup workflow is designed for deterministic previews. Local commands read the manifest, validate the credential file path, compare the requested seat count with the allocation snapshot, and render the invite queue URL for operator review. Audit records include the identity-provider label, CLI flags, environment key names, and roster email addresses exactly as supplied in the manifest.
