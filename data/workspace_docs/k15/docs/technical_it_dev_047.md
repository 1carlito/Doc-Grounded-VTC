# Signalpost Careline Account Setup Reference

This repository contains static configuration notes for onboarding Careline staff and service accounts into the Signalpost admin plane. The account setup workflow covers identity provider metadata, SCIM provisioning, local bootstrap commands, and mailbox routing used by the support engineering team.

## Repository layout

```text
account-setup/
├── README.md
├── bin/
│   ├── signalpost-account
│   ├── sync-directory
│   └── validate-idp
├── config/
│   ├── careline.env.example
│   ├── idp-metadata.yml
│   └── scim-mappings.yml
├── docs/
│   ├── admin-endpoints.md
│   ├── mailbox-fixtures.md
│   └── provisioning-flags.md
└── testdata/
    ├── careline-users.csv
    └── idp-assertions.json
```

## Mailbox fixtures

The following mailbox addresses are reserved for account setup tests, invite previews, and routing verification. They are not production personal mailboxes; each address is mapped to a disposable inbox route in the staging mail relay.

| Fixture | Address | Purpose |
|---|---|---|
| careline-alpha | arden.pike@inbox-route.example.net | invite rendering |
| careline-beta | mila.chen@inbox-route.example.net | passwordless link validation |
| careline-gamma | noor.baird@inbox-route.example.net | SCIM-created user smoke test |
| careline-delta | veda.rowe@inbox-route.example.net | account setup verification |
| careline-epsilon | theo.moss@inbox-route.example.net | group assignment preview |
| careline-zeta | iris.kwan@inbox-route.example.net | suspended-user notice |
| careline-eta | otis.reed@inbox-route.example.net | resend invite fixture |
| careline-theta | lena.hart@inbox-route.example.net | MFA enrollment notice |
| careline-iota | rafi.sloan@inbox-route.example.net | admin role audit |
| careline-kappa | june.vale@inbox-route.example.net | profile update event |
| careline-lambda | cato.wynn@inbox-route.example.net | deprovision notice |
| careline-mu | esme.frost@inbox-route.example.net | locale fallback test |
| careline-nu | pavel.ross@inbox-route.example.net | alias collision test |
| careline-xi | mina.dove@inbox-route.example.net | bounce handling |
| careline-omicron | sol.avery@inbox-route.example.net | digest opt-in |
| careline-pi | nico.lane@inbox-route.example.net | recovery code notice |

## Environment variables

`config/careline.env.example` documents the variables consumed by `bin/signalpost-account` and the directory sync worker. Values shown here are placeholders and should be supplied by the deployment secret store.

```dotenv
SIGNALPOST_ENV=staging
OIDC_CLIENT_ID=careline-admin-console
OIDC_CLIENT_SECRET=replace-with-secret
OIDC_ISSUER_URL=https://idp.careline.example.net/oauth2/default
OIDC_REDIRECT_URI=https://admin.signalpost.besimple.ai/auth/callback
OIDC_SCOPES=openid profile email groups
SCIM_BEARER_TOKEN=replace-with-token
SCIM_TENANT_ID=careline
SCIM_BASE_URL=https://admin.signalpost.besimple.ai/orgs/careline/scim/v2
ACCOUNT_INVITE_TTL=72h
ACCOUNT_DEFAULT_ROLE=careline_agent
ACCOUNT_ADMIN_GROUP=careline-admins
ACCOUNT_AUDIT_STREAM=signalpost-careline-audit
ACCOUNT_MAIL_FROM=no-reply@signalpost.besimple.ai
ACCOUNT_RATE_LIMIT=120
ACCOUNT_WEBHOOK_SECRET=replace-with-webhook-secret
ACCOUNT_SUPPORT_QUEUE=careline-identity-support
```

## Admin and identity endpoints

The admin console exposes organization-scoped endpoints for account setup, directory synchronization, and identity provider diagnostics. The URLs below are referenced by runbooks, smoke tests, and integration fixtures.

| Name | URL |
|---|---|
| org overview | https://admin.signalpost.besimple.ai/orgs/careline |
| user directory | https://admin.signalpost.besimple.ai/orgs/careline/users |
| group directory | https://admin.signalpost.besimple.ai/orgs/careline/groups |
| SCIM root | https://admin.signalpost.besimple.ai/orgs/careline/scim |
| SCIM v2 users | https://admin.signalpost.besimple.ai/orgs/careline/scim/v2/Users |
| SCIM v2 groups | https://admin.signalpost.besimple.ai/orgs/careline/scim/v2/Groups |
| identity settings | https://admin.signalpost.besimple.ai/orgs/careline/identity |
| OIDC settings | https://admin.signalpost.besimple.ai/orgs/careline/identity/oidc |
| SAML settings | https://admin.signalpost.besimple.ai/orgs/careline/identity/saml |
| provisioning jobs | https://admin.signalpost.besimple.ai/orgs/careline/provisioning/jobs |
| invite queue | https://admin.signalpost.besimple.ai/orgs/careline/invites |
| audit events | https://admin.signalpost.besimple.ai/orgs/careline/audit/events |
| role mappings | https://admin.signalpost.besimple.ai/orgs/careline/roles/mappings |
| webhook settings | https://admin.signalpost.besimple.ai/orgs/careline/webhooks |
| session policy | https://admin.signalpost.besimple.ai/orgs/careline/security/sessions |
| recovery policy | https://admin.signalpost.besimple.ai/orgs/careline/security/recovery |

## Provisioning CLI reference

The `signalpost-account` command is used by CI jobs and local administrators to validate account setup inputs. Flags are stable across staging and production, although some flags are ignored when the selected organization does not enable the corresponding feature.

```text
signalpost-account --org careline --dry-run
signalpost-account --org careline --provision-user
signalpost-account --org careline --deprovision-user
signalpost-account --org careline --sync-groups
signalpost-account --org careline --invite-user
signalpost-account --org careline --resend-invite
signalpost-account --org careline --assign-role
signalpost-account --org careline --remove-role
signalpost-account --org careline --verify-email
signalpost-account --org careline --reset-mfa
signalpost-account --org careline --rotate-secret
signalpost-account --org careline --validate-scim
signalpost-account --org careline --validate-oidc
signalpost-account --org careline --validate-saml
signalpost-account --org careline --export-audit
signalpost-account --org careline --import-users
```

### Flag behavior summary

| Flag | Effect |
|---|---|
| --dry-run | evaluates inputs without writing account records |
| --provision-user | creates or updates a user from the supplied identity payload |
| --deprovision-user | disables a user and removes active sessions |
| --sync-groups | reconciles external groups with Signalpost groups |
| --invite-user | creates an invite and queues an email notification |
| --resend-invite | requeues an existing pending invite |
| --assign-role | attaches a role mapping to a user or group |
| --remove-role | removes a role mapping from a user or group |
| --verify-email | marks a routed mailbox as verified in staging |
| --reset-mfa | clears enrolled MFA factors for a test account |
| --rotate-secret | rotates local client credentials in the secret store |
| --validate-scim | checks SCIM schema and bearer token access |
| --validate-oidc | checks issuer discovery and redirect configuration |
| --validate-saml | checks metadata, certificate dates, and ACS bindings |
| --export-audit | writes account setup audit events to JSONL |
| --import-users | imports a CSV fixture into the staging directory |

## Identity provider modes

Careline supports multiple identity provider modes in staging so that account setup can be tested against different enterprise configurations. The selected mode is stored in `config/idp-metadata.yml` and mirrored in the admin console.

| Mode | Notes |
|---|---|
| OIDC | default browser sign-in using issuer discovery |
| SAML | enterprise assertion flow with signed metadata |
| SCIM | directory provisioning protocol for users and groups |
| LDAP | legacy directory bridge used by migration tests |
| MFA | factor enrollment policy for privileged accounts |
| SSO | umbrella setting for externally managed sign-in |
| JWT | service-to-service token validation fixture |
| JIT | just-in-time user creation during first login |
| RBAC | role mapping model for admin and agent access |
| ABAC | attribute-based access policy experiment |
| ACS | assertion consumer service binding for federation |
| IdP | external identity provider descriptor |
| SP | Signalpost service provider descriptor |
| PKCE | authorization code verifier mode for public clients |
| JWKS | signing key discovery endpoint |
| TLS | transport security requirement for callbacks |

## SCIM mapping excerpt

```yaml
organization: careline
source: staging-idp
userName: email
externalId: employeeNumber
active: accountEnabled
name:
  givenName: firstName
  familyName: lastName
emails:
  primary: workEmail
groups:
  admin: careline-admins
  agent: careline-agents
  supervisor: careline-supervisors
```

## Operational notes

Account setup events are written to the `signalpost-careline-audit` stream with the actor, target user, source identity provider mode, and CLI flag used for the operation. Staging fixtures are reset nightly, while admin endpoint configuration persists until changed through the console or the deployment secret store. The mailbox fixtures and endpoint list in this document are intentionally static so automated speech-to-text and account setup tests can compare references without querying live services.
