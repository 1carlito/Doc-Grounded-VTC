# ShelfLogic Account Provisioning Reference

This repository contains the account setup utilities used by the ShelfLogic operations team for tenant onboarding, SSO enrollment, and directory synchronization. The material below is a static reference for the `acctctl` runner, the account environment template, and the internal admin routes used during provisioning.

## Repository layout

```text
shelflogic-accounting/
├── bin/
│   ├── acctctl
│   ├── acctctl-dev
│   └── acctctl-audit
├── config/
│   ├── account.env.example
│   ├── tenants.yml
│   └── group-maps.yml
├── docs/
│   ├── account-setup.md
│   ├── sso-routes.md
│   └── operator-roster.md
├── scripts/
│   ├── provision-account.sh
│   ├── sync-directory.sh
│   └── verify-sso.sh
└── tests/
    ├── account_flags.bats
    ├── env_contract_test.rb
    └── admin_routes_test.rb
```

## Operator mailbox roster

The following mailbox aliases are recognized by the account setup tooling for audit attribution, dry-run notifications, and escalation routing. These addresses are maintained in `docs/operator-roster.md` and mirrored into the identity provider allowlist.

| Alias purpose | Mailbox |
|---|---|
| Primary account operations | maya.chen+ops@opsmail.example.net |
| Directory sync reviewer | noah.kim+ops@opsmail.example.net |
| SSO enrollment reviewer | arun.patel+ops@opsmail.example.net |
| Tenant migration reviewer | lina.garcia+ops@opsmail.example.net |
| Billing handoff reviewer | theo.martin+ops@opsmail.example.net |
| Security exception reviewer | priya.shah+ops@opsmail.example.net |
| Sandbox provisioning reviewer | evan.brooks+ops@opsmail.example.net |
| Production provisioning reviewer | sara.nguyen+ops@opsmail.example.net |
| Group mapping reviewer | omar.hassan+ops@opsmail.example.net |
| Audit export reviewer | claire.evans+ops@opsmail.example.net |
| Break-glass reviewer | julia.ross+ops@opsmail.example.net |
| SCIM token reviewer | ben.carter+ops@opsmail.example.net |
| Tenant archive reviewer | nina.wilson+ops@opsmail.example.net |
| Access recertification reviewer | victor.lee+ops@opsmail.example.net |
| Compliance evidence reviewer | hannah.moore+ops@opsmail.example.net |
| Regional rollout reviewer | diego.ramirez+ops@opsmail.example.net |

## Account environment template

`config/account.env.example` defines the environment contract consumed by `bin/acctctl`, `scripts/provision-account.sh`, and the CI smoke tests. Values shown here are examples only; production values are injected by the deployment secret store.

```dotenv
ACCOUNT_TENANT_SLUG=linden
ACCOUNT_REGION=us-east-1
ACCOUNT_OWNER_EMAIL=ops-owner@example.net
ACCOUNT_DEFAULT_ROLE=viewer
ACCOUNT_ADMIN_ROLE=tenant_admin
ACCOUNT_SUPPORT_ROLE=support_agent
ACCOUNT_AUDIT_BUCKET=s3://shelflogic-audit-linden
ACCOUNT_WEBHOOK_SECRET=replace-me
ACCOUNT_INVITE_TTL_HOURS=72
ACCOUNT_RETRY_LIMIT=4
ACCOUNT_BACKOFF_SECONDS=30
USER_SYNC_WINDOW=02:00-04:00Z
USER_SYNC_BATCH_SIZE=250
USER_SYNC_SOURCE=okta
USER_SYNC_MODE=incremental
USER_SYNC_LOCK_TTL=900
SSO_METADATA_CACHE_TTL=3600
```

### Environment variable notes

| Variable | Description |
|---|---|
| ACCOUNT_TENANT_SLUG | Tenant slug used in admin URLs and audit records. |
| ACCOUNT_REGION | Deployment region for account services. |
| ACCOUNT_OWNER_EMAIL | Default owner contact for generated invitations. |
| ACCOUNT_DEFAULT_ROLE | Role assigned when no group mapping matches. |
| ACCOUNT_ADMIN_ROLE | Role assigned to tenant administrators. |
| ACCOUNT_SUPPORT_ROLE | Role assigned to support staff. |
| ACCOUNT_AUDIT_BUCKET | Object store location for provisioning evidence. |
| ACCOUNT_WEBHOOK_SECRET | Shared secret for account lifecycle callbacks. |
| ACCOUNT_INVITE_TTL_HOURS | Invitation expiration window in hours. |
| ACCOUNT_RETRY_LIMIT | Maximum retry count for transient identity provider failures. |
| ACCOUNT_BACKOFF_SECONDS | Base backoff interval for retryable operations. |
| USER_SYNC_WINDOW | UTC maintenance window for directory synchronization. |
| USER_SYNC_BATCH_SIZE | Maximum users processed per sync page. |
| USER_SYNC_SOURCE | Directory source identifier. |
| USER_SYNC_MODE | Full or incremental synchronization mode. |
| USER_SYNC_LOCK_TTL | Lock duration for a running sync job. |

## Internal admin routes

The account setup workflow uses tenant-scoped admin routes for SSO configuration, group mapping, invitation review, and audit evidence. These routes are internal and require the `account-admin` service role.

| Route name | URL |
|---|---|
| Linden overview | https://admin.shelflogic.example.org/accounts/linden/overview |
| Linden users | https://admin.shelflogic.example.org/accounts/linden/users |
| Linden groups | https://admin.shelflogic.example.org/accounts/linden/groups |
| Linden invitations | https://admin.shelflogic.example.org/accounts/linden/invitations |
| Linden roles | https://admin.shelflogic.example.org/accounts/linden/roles |
| Linden SSO | https://admin.shelflogic.example.org/accounts/linden/sso |
| Linden SCIM | https://admin.shelflogic.example.org/accounts/linden/scim |
| Linden audit | https://admin.shelflogic.example.org/accounts/linden/audit |
| Linden billing | https://admin.shelflogic.example.org/accounts/linden/billing |
| Linden webhooks | https://admin.shelflogic.example.org/accounts/linden/webhooks |
| Linden policies | https://admin.shelflogic.example.org/accounts/linden/policies |
| Linden domains | https://admin.shelflogic.example.org/accounts/linden/domains |
| Linden certificates | https://admin.shelflogic.example.org/accounts/linden/certificates |
| Linden exports | https://admin.shelflogic.example.org/accounts/linden/exports |
| Linden diagnostics | https://admin.shelflogic.example.org/accounts/linden/diagnostics |
| Linden archive | https://admin.shelflogic.example.org/accounts/linden/archive |

## `acctctl provision` flag reference

`bin/acctctl provision` creates or updates a tenant account record, applies identity provider settings, and writes an audit bundle. The flags below are accepted by the current runner and are covered by `tests/account_flags.bats`.

```text
acctctl provision \
  --tenant <slug> \
  --owner-email <address> \
  --region <aws-region> \
  --idp <provider> \
  --metadata-url <url> \
  --default-role <role> \
  --admin-role <role> \
  --support-role <role> \
  --invite-domain <domain> \
  --sync-groups \
  --sync-users \
  --dry-run \
  --audit-bucket <uri> \
  --notify-email <address> \
  --force-update \
  --skip-webhooks
```

### Flag behavior matrix

| Flag | Behavior |
|---|---|
| --tenant | Selects the tenant slug for provisioning. |
| --owner-email | Sets the owner mailbox for account records. |
| --region | Selects the deployment region. |
| --idp | Selects the identity provider adapter. |
| --metadata-url | Supplies the SAML metadata endpoint. |
| --default-role | Sets the fallback role for unmatched users. |
| --admin-role | Sets the mapped administrator role. |
| --support-role | Sets the mapped support role. |
| --invite-domain | Restricts generated invitations to a domain. |
| --sync-groups | Enables group import during provisioning. |
| --sync-users | Enables user import during provisioning. |
| --dry-run | Produces a plan without writing changes. |
| --audit-bucket | Writes evidence artifacts to object storage. |
| --notify-email | Sends completion notifications to a mailbox. |
| --force-update | Allows updates to existing tenant records. |
| --skip-webhooks | Suppresses lifecycle webhook delivery. |

## Example tenant stanza

```yaml
tenants:
  linden:
    display_name: Linden Books
    region: us-east-1
    owner_email: ops-owner@example.net
    idp: okta
    default_role: viewer
    admin_role: tenant_admin
    support_role: support_agent
    sync:
      source: okta
      mode: incremental
      window: ${USER_SYNC_WINDOW}
      batch_size: ${USER_SYNC_BATCH_SIZE}
    admin_routes:
      sso: https://admin.shelflogic.example.org/accounts/linden/sso
      groups: https://admin.shelflogic.example.org/accounts/linden/groups
      audit: https://admin.shelflogic.example.org/accounts/linden/audit
```

## Audit artifacts

Provisioning writes a JSON summary, a normalized group map, and a redacted identity provider response into the configured audit bucket. Artifact names use the tenant slug, UTC date, and operation identifier. The CI fixture validates that the summary includes the operator mailbox, the effective environment variables, the admin route set, and the exact `acctctl provision` flags used for the run.

## Compatibility notes

The current runner supports Okta and Azure AD identity providers. SCIM token rotation is handled separately by `scripts/rotate-scim-token.sh`. The account setup workflow assumes that tenant DNS verification has already completed and that the tenant slug is present in `config/tenants.yml`. Group synchronization is idempotent when the identity provider returns stable group identifiers.
