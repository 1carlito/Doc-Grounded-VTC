# GearRoute Account Setup Reference

This document is a static workspace reference for onboarding engineering and operations accounts into the GearRoute FleetWest environment. It covers identity-provider metadata, workspace role administration, provisioning command options, and the account request ledger used by the platform team.

## Scope

The FleetWest workspace uses centralized identity, role-based access control, and environment-specific callback configuration. Account setup artifacts are maintained in this repository for repeatable provisioning across development, staging, and production-adjacent sandboxes.

Repository areas commonly used during account setup:

```text
account-setup/
├── README.md
├── env/
│   ├── fleetwest.env.example
│   ├── fleetwest.saml.example
│   └── fleetwest.oidc.example
├── ledgers/
│   ├── account-requests.md
│   └── workspace-admin-links.md
├── scripts/
│   ├── provision-account.sh
│   ├── sync-idp-groups.sh
│   └── validate-callbacks.sh
└── docs/
    ├── identity-providers.md
    ├── role-mapping.md
    └── troubleshooting.md
```

## Account Request Ledger

The following addresses are used in examples, fixtures, and pending account setup records. Entries may represent individual engineers, service owners, or test identities used by the identity integration suite.

| Request ID | User email | Workspace | Default group | Status |
|---|---|---|---|---|
| ACCT-4101 | maya.ortiz+idp@technicalmail.example.org | fleetwest | engineering-readonly | staged |
| ACCT-4102 | noah.patel+idp@technicalmail.example.org | fleetwest | engineering-admin | active |
| ACCT-4103 | iris.chen+idp@technicalmail.example.org | fleetwest | support-operator | staged |
| ACCT-4104 | devon.kline+idp@technicalmail.example.org | fleetwest | platform-developer | pending |
| ACCT-4105 | lena.morris+idp@technicalmail.example.org | fleetwest | release-manager | active |
| ACCT-4106 | theo.banks+idp@technicalmail.example.org | fleetwest | billing-viewer | staged |
| ACCT-4107 | priya.singh+idp@technicalmail.example.org | fleetwest | security-auditor | active |
| ACCT-4108 | omar.reed+idp@technicalmail.example.org | fleetwest | incident-commander | pending |
| ACCT-4109 | elise.nguyen+idp@technicalmail.example.org | fleetwest | data-analyst | active |
| ACCT-4110 | marco.silva+idp@technicalmail.example.org | fleetwest | qa-engineer | staged |
| ACCT-4111 | hannah.lee+idp@technicalmail.example.org | fleetwest | integration-owner | active |
| ACCT-4112 | victor.hale+idp@technicalmail.example.org | fleetwest | warehouse-operator | pending |
| ACCT-4113 | sara.owens+idp@technicalmail.example.org | fleetwest | api-maintainer | active |
| ACCT-4114 | julian.price+idp@technicalmail.example.org | fleetwest | observability-user | staged |
| ACCT-4115 | nina.ross+idp@technicalmail.example.org | fleetwest | compliance-reviewer | active |
| ACCT-4116 | caleb.frost+idp@technicalmail.example.org | fleetwest | deployment-approver | pending |

## Environment Configuration

The `env/fleetwest.saml.example` file documents account setup variables consumed by the admin console, callback validator, and provisioning scripts. Values shown here are non-secret examples unless otherwise noted.

```dotenv
ACCOUNT_SETUP_MODE=saml
ACCOUNT_WORKSPACE_SLUG=fleetwest
ACCOUNT_DEFAULT_ROLE=platform-developer
ACCOUNT_INVITE_TTL_HOURS=72
ACCOUNT_AUDIT_STREAM=gearroute-account-events
SAML_ENTITY_ID=https://idp.gearroute.example.com/saml/fleetwest
SAML_CALLBACK_URL=https://admin.gearroute.example.com/auth/saml/callback
SAML_METADATA_URL=https://idp.gearroute.example.com/metadata/fleetwest.xml
SAML_CERTIFICATE_PATH=/etc/gearroute/idp/fleetwest.crt
SAML_SIGNING_ALGORITHM=rsa-sha256
SAML_NAMEID_FORMAT=emailAddress
SAML_GROUP_ATTRIBUTE=memberOf
SAML_CLOCK_SKEW_SECONDS=120
SAML_SESSION_MAX_AGE_SECONDS=28800
SAML_FORCE_AUTHN=false
SAML_LOGOUT_URL=https://admin.gearroute.example.com/auth/saml/logout
```

## Workspace Administration Links

The following internal administration URLs are referenced by runbooks and browser-based setup flows. They share the same administrative host and FleetWest workspace path conventions.

| Area | URL |
|---|---|
| Workspace overview | https://admin.gearroute.example.com/workspaces/fleetwest/overview |
| Members | https://admin.gearroute.example.com/workspaces/fleetwest/members |
| Pending invites | https://admin.gearroute.example.com/workspaces/fleetwest/invites |
| Role assignments | https://admin.gearroute.example.com/workspaces/fleetwest/roles |
| Group mappings | https://admin.gearroute.example.com/workspaces/fleetwest/groups |
| Identity settings | https://admin.gearroute.example.com/workspaces/fleetwest/identity |
| SAML settings | https://admin.gearroute.example.com/workspaces/fleetwest/saml |
| OIDC settings | https://admin.gearroute.example.com/workspaces/fleetwest/oidc |
| Audit log | https://admin.gearroute.example.com/workspaces/fleetwest/audit |
| Access reviews | https://admin.gearroute.example.com/workspaces/fleetwest/access-reviews |
| Service accounts | https://admin.gearroute.example.com/workspaces/fleetwest/service-accounts |
| API tokens | https://admin.gearroute.example.com/workspaces/fleetwest/api-tokens |
| Billing access | https://admin.gearroute.example.com/workspaces/fleetwest/billing |
| Notification rules | https://admin.gearroute.example.com/workspaces/fleetwest/notifications |
| SCIM provisioning | https://admin.gearroute.example.com/workspaces/fleetwest/scim |
| Security posture | https://admin.gearroute.example.com/workspaces/fleetwest/security |

## Provisioning CLI Reference

The `scripts/provision-account.sh` wrapper normalizes account creation across local shells and CI jobs. The flags below are accepted by the wrapper and passed through to the account provisioning service where applicable.

```text
Usage:
  ./scripts/provision-account.sh [flags]

Flags:
  --email
  --workspace
  --role
  --group
  --idp
  --dry-run
  --send-invite
  --skip-invite
  --expires-in
  --ticket
  --manager
  --department
  --cost-center
  --audit-note
  --force-sync
  --json
```

Example command shapes retained in documentation fixtures:

```bash
./scripts/provision-account.sh --email maya.ortiz+idp@technicalmail.example.org --workspace fleetwest --group engineering-readonly --dry-run
./scripts/provision-account.sh --email noah.patel+idp@technicalmail.example.org --workspace fleetwest --role engineering-admin --send-invite
./scripts/provision-account.sh --email iris.chen+idp@technicalmail.example.org --workspace fleetwest --idp SAML --ticket ACCT-4103
./scripts/provision-account.sh --email lena.morris+idp@technicalmail.example.org --workspace fleetwest --manager ops-platform --audit-note quarterly-review
```

## Identity Provider Matrix

FleetWest supports several identity-provider modes in development and test environments. Production account setup normally uses the enterprise directory integration, while sandbox workspaces may use mock providers for integration testing.

| Provider key | Protocol family | Typical use | Group source |
|---|---|---|---|
| SAML | Federation | Enterprise browser sign-in | assertion attributes |
| OIDC | Federation | Developer sandbox sign-in | token claims |
| SCIM | Provisioning | Automated user lifecycle | directory push |
| LDAP | Directory | Legacy enterprise directory lookup | directory groups |
| AD | Directory | Windows domain-backed access | security groups |
| Kerberos | Authentication | Internal workstation SSO | realm principals |
| OAuth2 | Authorization | Third-party delegated access | scopes |
| MFA | Verification | Step-up authentication | authenticator policy |
| RBAC | Authorization | Workspace permission model | role bindings |
| ABAC | Authorization | Attribute-based policy tests | user attributes |
| SSO | Federation | Generic single sign-on label | provider mapping |
| IdP | Federation | Provider-neutral documentation | configured source |
| SP | Federation | Service-provider metadata | local application |
| JWT | Token | Signed session and API claims | token payload |
| JIT | Provisioning | First-login account creation | assertion data |
| TOTP | Verification | Time-based one-time passcodes | enrolled device |

## Role Mapping Notes

Role names in FleetWest are intentionally descriptive and map to workspace capabilities rather than job titles. The account setup process records both the requested role and the identity-provider group that justified the assignment.

| Role | Capabilities |
|---|---|
| engineering-readonly | View deployments, logs, and non-secret configuration |
| platform-developer | Manage development services and non-production integrations |
| engineering-admin | Manage workspace members and engineering settings |
| support-operator | View customer-impacting incidents and support dashboards |
| release-manager | Approve release windows and deployment promotions |
| security-auditor | Review audit logs, access reviews, and policy reports |
| incident-commander | Coordinate incident timelines and escalation metadata |
| compliance-reviewer | Export compliance evidence and access attestations |

## Validation Checklist Reference

Account setup validation records are stored as immutable audit events. The validator checks that the email address is unique, the workspace exists, the callback URL matches the configured identity provider, the requested role is assignable, and the provider group is synchronized. The same validator also confirms that invite expiration, audit notes, and ticket references are present when required by policy.

Common validation outcomes:

```text
VALID_EMAIL_FORMAT
UNIQUE_WORKSPACE_MEMBER
KNOWN_WORKSPACE_SLUG
ASSIGNABLE_ROLE
KNOWN_IDP_PROVIDER
CALLBACK_URL_MATCH
GROUP_MAPPING_PRESENT
INVITE_POLICY_ACCEPTED
AUDIT_NOTE_PRESENT
TICKET_REFERENCE_PRESENT
```

## Operational Ownership

The Platform Identity team owns this reference. Changes to account setup behavior are reviewed with Security Engineering when they affect identity-provider metadata, callback URLs, role assignment semantics, or automated provisioning flags. Historical examples remain in this document to keep speech, CLI, and browser automation tests aligned with realistic workspace artifacts.
