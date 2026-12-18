# Stocklane Account Provisioning Reference

This repository contains the account setup utilities used by the Stocklane internal admin service and the Craftmail partner sandbox. The provisioning workflow covers invited users, SCIM bootstrap, identity-provider metadata, and role assignment defaults for non-production tenants.

## Repository layout

```text
.
├── .env.account.local
├── .env.accounts.local
├── .env.auth.local
├── .env.bootstrap.local
├── .env.directory.local
├── .env.identity.local
├── .env.invite.local
├── .env.login.local
├── .env.provision.local
├── .env.provisioning.local
├── .env.scim.local
├── .env.secrets.local
├── .env.session.local
├── .env.setup.local
├── .env.sso.local
├── .env.users.local
├── bin/
│   └── provision-account.ts
├── config/
│   ├── account-roles.yml
│   ├── identity-providers.yml
│   └── scim-tenants.yml
└── docs/
    └── account-setup.md
```

Local credential files are not committed. The checked-in examples mirror the key names and expected value shapes used by the provisioning runner.

## Account setup contacts

The following sandbox identities are maintained for account setup validation, invite delivery checks, and role-mapping regression tests. Addresses use the Craftmail example domain and are safe for non-production fixtures.

| Name | Email | Fixture purpose |
| --- | --- | --- |
| Anya Lane | anya-lane@craftmail.example.net | partner billing reviewer |
| Ben Ortiz | ben-ortiz@craftmail.example.net | invited analyst |
| Cara Singh | cara-singh@craftmail.example.net | SCIM-created manager |
| Dev Patel | dev-patel@craftmail.example.net | suspended user fixture |
| Eli Novak | eli-novak@craftmail.example.net | passwordless login fixture |
| Faye Chen | faye-chen@craftmail.example.net | admin approval fixture |
| Gus Meyer | gus-meyer@craftmail.example.net | duplicate invite fixture |
| Hana Brooks | hana-brooks@craftmail.example.net | directory sync fixture |
| Ivan Cole | ivan-cole@craftmail.example.net | audit export fixture |
| Juno Park | juno-park@craftmail.example.net | role downgrade fixture |
| Kira Stone | kira-stone@craftmail.example.net | role upgrade fixture |
| Leo Grant | leo-grant@craftmail.example.net | inactive account fixture |
| Mira Fox | mira-fox@craftmail.example.net | MFA enrollment fixture |
| Nico Reed | nico-reed@craftmail.example.net | tenant switch fixture |
| Opal Hart | opal-hart@craftmail.example.net | invite resend fixture |
| Pax Wynn | pax-wynn@craftmail.example.net | access review fixture |

## Environment variables

The provisioning runner reads the following keys from the selected local environment file. Values shown here are examples only.

```dotenv
ACCOUNT_AUDIT_STREAM=stocklane-account-audit-dev
ACCOUNT_DEFAULT_LOCALE=en-US
ACCOUNT_DIRECTORY_SYNC=true
ACCOUNT_EMAIL_DOMAIN=craftmail.example.net
ACCOUNT_INVITE_TTL_HOURS=72
ACCOUNT_LOCKOUT_POLICY=standard
ACCOUNT_MFA_REQUIRED=false
ACCOUNT_PROVISIONING_BATCH_SIZE=25
ACCOUNT_REGION=us-east-1
ACCOUNT_ROLE_SOURCE=config/account-roles.yml
ACCOUNT_SCIM_ENABLED=true
ACCOUNT_SESSION_PROFILE=dev-admin
ACCOUNT_SETUP_TENANT=craftmail-sandbox
ACCOUNT_SSO_REQUIRED=true
ACCOUNT_WEBHOOK_SECRET=example-secret
USER_PROVISIONING_MODE=invite
```

`USER_PROVISIONING_MODE` accepts `invite`, `scim`, or `hybrid` in development. Production values are managed by the deployment platform and are not stored in this repository.

## Admin endpoints

The admin console exposes setup pages for account lifecycle operations. These URLs are referenced by smoke tests and runbook links.

| Area | URL |
| --- | --- |
| Account overview | https://admin.stocklane.example.org/accounts/overview |
| Account invites | https://admin.stocklane.example.org/accounts/invites |
| Account users | https://admin.stocklane.example.org/accounts/users |
| Account roles | https://admin.stocklane.example.org/accounts/roles |
| Account groups | https://admin.stocklane.example.org/accounts/groups |
| Account audit | https://admin.stocklane.example.org/accounts/audit |
| Account domains | https://admin.stocklane.example.org/accounts/domains |
| Account sessions | https://admin.stocklane.example.org/accounts/sessions |
| Account MFA | https://admin.stocklane.example.org/accounts/mfa |
| Account SSO | https://admin.stocklane.example.org/accounts/sso |
| SCIM setup | https://admin.stocklane.example.org/accounts/scim/setup |
| SCIM tokens | https://admin.stocklane.example.org/accounts/scim/tokens |
| SCIM mappings | https://admin.stocklane.example.org/accounts/scim/mappings |
| SCIM logs | https://admin.stocklane.example.org/accounts/scim/logs |
| SCIM diagnostics | https://admin.stocklane.example.org/accounts/scim/diagnostics |
| Account webhooks | https://admin.stocklane.example.org/accounts/webhooks |

## Provisioning CLI

The account setup command is implemented in `bin/provision-account.ts`. Flags are parsed by the shared admin runner and may be combined with `--tenant` and `--env-file` in local development.

```text
stocklane account provision --dry-run
stocklane account provision --force-sync
stocklane account provision --invite-only
stocklane account provision --scim-only
stocklane account provision --skip-email
stocklane account provision --send-email
stocklane account provision --reset-password
stocklane account provision --require-mfa
stocklane account provision --no-require-mfa
stocklane account provision --assign-default-role
stocklane account provision --skip-default-role
stocklane account provision --validate-domain
stocklane account provision --skip-domain-check
stocklane account provision --audit-log
stocklane account provision --no-audit-log
stocklane account provision --json
```

Common local invocation shape:

```bash
stocklane account provision --tenant craftmail-sandbox --env-file .env.provision.local --invite-only --json
```

## Identity provider vocabulary

Identity-provider configuration is stored in `config/identity-providers.yml`. The following protocol and directory labels appear in fixtures, admin copy, and mapping tests.

| Label | Usage |
| --- | --- |
| OIDC | OpenID Connect login provider |
| SAML | enterprise assertion provider |
| LDAP | legacy directory connector |
| SCIM | user and group provisioning protocol |
| MFA | multi-factor authentication policy |
| SSO | single sign-on umbrella setting |
| JWT | signed token exchange format |
| JIT | just-in-time account creation |
| IdP | identity provider display label |
| SP | service provider display label |
| ACS | assertion consumer service endpoint |
| SLO | single logout endpoint |
| RBAC | role-based access control model |
| ABAC | attribute-based access control model |
| TOTP | authenticator app factor |
| WebAuthn | hardware-backed authentication factor |

## Role symbols

Role names are represented as snake-case symbols in `config/account-roles.yml` and in the account service database seed. The same names are used by integration tests and audit snapshots.

```yaml
roles:
  - account_admin
  - account_auditor
  - account_manager
  - account_support
  - billing_admin
  - billing_analyst
  - billing_manager
  - billing_read_only
  - compliance_admin
  - compliance_viewer
  - directory_admin
  - directory_viewer
  - invite_manager
  - security_admin
  - security_viewer
  - tenant_owner
```

Role assignment defaults for the Craftmail sandbox map invited finance users to `billing_read_only` unless a higher role is explicitly supplied by SCIM group mapping.

## Setup notes

- Invite-only provisioning creates a pending account record, sends an email through the sandbox mail adapter, and records an audit event.
- SCIM provisioning creates or updates the account record from directory attributes and may bypass invite email delivery.
- Hybrid provisioning accepts SCIM attributes while preserving manual invite approval for selected tenants.
- Local runs should use sandbox tenants and example domains only.
- Secrets, API tokens, and production identity-provider metadata are stored outside this repository.
