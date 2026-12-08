---
name: scim-and-groups-plan
description: Plans SCIM provisioning and directory group mapping, with a joiner and leaver test. Use when SSO is verified and the customer wants automatic user and group management. Not for setting up SSO itself, use sso-setup-plan (planned), and not for spend limits, use spend-and-usage-controls (planned).
metadata:
  maturity: draft
---

# SCIM and groups plan

SCIM depends on SSO. Do not start this until SSO works. Product facts live in `references/scim.md`.

## Use it when

- The `scim` or `org-teams-groups` discovery questions are open and SSO is verified.
- The customer wants people added and removed without hand edits.

## Not for

- SSO setup. Use sso-setup-plan (planned) first.
- Per-group spend limits. Use spend-and-usage-controls (planned).

## Inputs

- The account record after discovery, with SSO verified.
- The identity provider's groups the customer wants to use.
- Whether the customer has one team or several linked teams.

## Steps

1. Confirm SSO is active. SCIM requires an active SSO connection, so stop here if it is not.
2. Decide the scope: one team, or an organization with several linked teams. For several teams, plan to sync directory groups into organization groups and map each to a team.
3. List the groups to sync and who owns each in the identity provider.
4. Plan the cleanup of people who joined before SCIM. They are not removed automatically.
5. Turn on user provisioning and, separately, push group provisioning.
6. Run the joiner and leaver test before the full rollout: assign a test user, confirm access after first sign-in, then unassign the user. A leaver test checks both the SCIM application assignment and the SSO application assignment. SCIM removes the user from the team. Sign-in is blocked by the SSO assignment.
7. Remember that roles are set in the product, not from the directory, unless a group is mapped to a team with a role. Once a group is mapped with a role, sync manages roles on that team and admins can no longer change them in the dashboard.

## Output

A plan note that starts with the shared artifact header.

```markdown
# SCIM and groups plan

## Group mapping
## Joiner and leaver test
## Open items
```

The leaver test is a row in the test table with the columns Test, Steps, Expected, Evidence.

## Evidence

- Product facts link the page in `references/scim.md`.
- Choices about people, owners, and timing say "(my read)".

## Watch for

- Starting before SSO works.
- Groups missing because push group provisioning is off.
- Expecting to edit synced users and groups in the product. They are read-only there.
- A provisioned user who looks missing because they have not signed in yet.

## Next skill

privacy-and-data-review (planned), or device-policy-plan (planned). Both come after identity is in place.
