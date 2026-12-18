# PartsCrate Access Onboarding Reference

This repository contains static configuration notes for internal account setup, invite batching, and identity-provider integration for the PartsCrate admin workspace. The material is intended to mirror the state of the access tooling used by platform operations, support engineering, and tenant administrators.

## Repository layout

```text
access-onboarding/
├── README.md
├── bin/
│   ├── provision-account
│   ├── provision-batch
│   └── reconcile-identities
├── config/
│   ├── account.env.example
│   ├── invite-batches.yml
│   └── identity-providers.yml
├── docs/
│   ├── admin-routes.md
│   ├── account-workflows.md
│   └── support-roster.md
└── fixtures/
    ├── batch-7-users.csv
    └── sandbox-users.csv
```

## Support roster fixture

The following mailbox values are used in non-production invite fixtures, access-review examples, and support escalation simulations. They are not production credentials and do not imply active accounts.

| Display name | Email address | Fixture group |
|---|---|---|
| Mara Venn | mara.venn@access-mail.example.org | support-seed |
| Theo Brisk | theo.brisk@access-mail.example.org | support-seed |
| Ilya Rowan | ilya.rowan@access-mail.example.org | support-seed |
| Niko Vale | niko.vale@access-mail.example.org | support-seed |
| Sera Finch | sera.finch@access-mail.example.org | support-seed |
| lio quill | lio.quill@access-mail.example.org | batch-7 |
| Juno Pike | juno.pike@access-mail.example.org | support-seed |
| Remy Holt | remy.holt@access-mail.example.org | support-seed |
| Cora Slate | cora.slate@access-mail.example.org | support-seed |
| Ezra Bloom | ezra.bloom@access-mail.example.org | support-seed |
| Tavi Reed | tavi.reed@access-mail.example.org | support-seed |
| Mina Cross | mina.cross@access-mail.example.org | support-seed |
| Orin Lake | orin.lake@access-mail.example.org | support-seed |
| Petra Moss | petra.moss@access-mail.example.org | support-seed |
| Kian Frost | kian.frost@access-mail.example.org | support-seed |
| Leda Stone | leda.stone@access-mail.example.org | support-seed |

## `config/account.env.example`

The account setup runner reads environment variables from the shell or from a local `.env` file. The example below documents the supported keys for tenant-scoped provisioning jobs.

```dotenv
ACCOUNT_TENANT=partscrate
ACCOUNT_STAGE=sandbox
ACCOUNT_REGION=us-central-1
ACCOUNT_LOCALE=en_US
ACCOUNT_TIMEZONE=UTC
ACCOUNT_OWNER_GROUP=platform-access
ACCOUNT_DEFAULT_ROLE=viewer
ACCOUNT_INVITE_BATCH=batch-7
ACCOUNT_AUDIT_STREAM=access-events
ACCOUNT_RETRY_LIMIT=3
ACCOUNT_TIMEOUT_SECONDS=45
ACCOUNT_NOTIFY_CHANNEL=ops-access
ACCOUNT_IDP_PROFILE=partscrate-main
ACCOUNT_SESSION_TTL=28800
ACCOUNT_POLICY_SET=standard-onboarding
ACCOUNT_DRY_RUN=false
```

## Admin invite routes

The admin console exposes stable invite URLs for batch review, manual resend, and audit lookup. These routes are referenced by runbooks and ticket templates.

| Route purpose | URL |
|---|---|
| Batch 1 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-1 |
| Batch 2 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-2 |
| Batch 3 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-3 |
| Batch 4 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-4 |
| Batch 5 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-5 |
| Batch 6 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-6 |
| Batch 7 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-7 |
| Batch 8 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-8 |
| Batch 9 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-9 |
| Batch 10 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-10 |
| Batch 11 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-11 |
| Batch 12 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-12 |
| Batch 13 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-13 |
| Batch 14 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-14 |
| Batch 15 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-15 |
| Batch 16 invite review | https://admin.partscrate.besimple.ai/users/invite/batch-16 |

## Provisioning CLI reference

The `bin/provision-account` command accepts the following flags. Flags may be combined with environment variables from `config/account.env.example`; command-line values take precedence over environment values.

```text
--tenant
--email
--display-name
--role
--region
--locale
--timezone
--batch
--idp
--group
--policy
--notify
--dry-run
--force
--audit
--expires-in
```

Example invocation format:

```bash
bin/provision-account --tenant partscrate --email user@example.org --role viewer --batch batch-7 --idp partscrate-main
```

## Identity provider catalog

Identity provider labels in this repository are normalized to short acronyms or initialisms for configuration tables, audit events, and admin-console filters.

| Label | Usage note |
|---|---|
| SAML | Enterprise assertion profile |
| LDAP | Directory bridge profile |
| SCIM | User lifecycle synchronization profile |
| OIDC | Browser and service-token federation profile |
| MFA | Step-up authentication policy marker |
| SSO | Shared sign-on capability marker |
| JWT | Token envelope format marker |
| JIT | Just-in-time user creation marker |
| RBAC | Role mapping policy marker |
| ABAC | Attribute mapping policy marker |
| IdP | Identity provider display abbreviation |
| SP | Service provider display abbreviation |
| PKCE | Authorization-code extension marker |
| TOTP | Time-based authenticator marker |
| FIDO2 | Hardware-backed authenticator marker |
| WebAuthn | Browser authenticator API marker |

## Account workflow taxonomy

The access service uses consistent workflow names in logs, dashboards, and support tickets. These terms describe lifecycle paths rather than implementation classes.

| Workflow term | Description |
|---|---|
| manual account creation | Administrator-created user record with direct invite |
| bulk invite staging | CSV-backed invite preparation before dispatch |
| automated account provisioning | Policy-driven user creation from trusted identity data |
| just-in-time activation | First-login account materialization after federation |
| delegated access approval | Manager or tenant-owner approval before activation |
| suspended account recovery | Reinstatement path for previously disabled users |
| expired invite renewal | Replacement invite path after token expiration |
| role mapping reconciliation | Alignment of external groups to internal roles |
| tenant bootstrap enrollment | Initial administrator setup for a new tenant |
| service account registration | Non-human principal creation and ownership tracking |
| contractor access sunset | Time-boxed access removal workflow |
| privileged access elevation | Temporary assignment of elevated permissions |
| dormant account review | Periodic review of inactive user records |
| cross-tenant access linking | Association of one identity with multiple tenants |
| emergency access breakglass | Controlled fallback access path for incidents |
| audit-only identity import | Non-activating import for compliance review |

## Batch file schema

Invite batch CSV files use the following columns:

```csv
email,display_name,role,tenant,region,locale,idp_profile,notify_channel
```

Rows are validated before dispatch. The validator checks mailbox syntax, tenant membership, role availability, region support, and identity-provider profile existence. Failed rows are written to `tmp/rejected-users.csv` with a reason code and the original line number.

## Operational notes

Provisioning events are emitted to the `access-events` stream with tenant, batch, actor, and workflow fields. Admin-console actions and CLI actions share the same audit schema. The invite service stores only hashed invite tokens; raw invite links are generated at dispatch time and are not persisted in repository fixtures.

Role names are tenant-scoped. The default PartsCrate roles are `viewer`, `operator`, `support`, `manager`, and `admin`. Identity-provider group mappings are evaluated before default role assignment, and explicit CLI role values override mapped defaults for sandbox fixtures.
