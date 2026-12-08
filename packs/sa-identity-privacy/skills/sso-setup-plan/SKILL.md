---
name: sso-setup-plan
description: Plans a customer's SSO setup, covering identity provider choice, a test group, a break-glass admin, and when SSO becomes required. Use when discovery shows SSO is not yet complete. Not for provisioning users and groups, use scim-and-groups-plan, and not for the discovery questions, use account-discovery.
metadata:
  maturity: draft
---

# SSO setup plan

Write a short plan the customer's identity admin can follow. SSO comes first, before SCIM. Product facts live in `references/sso.md`.

## Use it when

- The discovery record shows the `sso` question open.
- The customer asks how to roll SSO out safely.

## Not for

- User and group provisioning. Use scim-and-groups-plan.
- Asking the discovery questions. Use account-discovery.

## Inputs

- The account record after discovery.
- The customer's identity provider and the name of its admin.
- Whether the customer is on a team plan or an enterprise organization.

## Steps

1. Find out whether SSO is set up at the team level or in the organization's settings. The two are configured in different places.
2. Confirm the identity provider supports SAML 2.0.
3. Name two admins who can still sign in if the identity provider is down (my read: the sources do not describe a break-glass account, so this is a precaution).
4. Create a small test group in the identity provider and assign it to the Grok Build application before anything is required. Assign users directly or through a direct member group, because nested groups often fail.
5. Connect the provider, then verify the domain. Once both are active, users on that domain must use SSO. Check the live setting before you promise a mixed pilot on one domain (see "Pages disagree" in the reference).
6. Tell the admin that new users auto-enroll when they sign in through SSO, so the identity provider assignment decides who joins the team.
7. Repeat the domain steps for each extra domain.
8. Only after SSO works, move to SCIM.

## Output

A plan note that starts with the shared artifact header.

```markdown
# SSO setup plan

## Decisions
## Rollout order
## Open items
```

## Evidence

- Product facts link the page in `references/sso.md`.
- Choices about people and timing say "(my read)".

## Watch for

- Starting SCIM before SSO works.
- A user blocked with "not assigned to this application". Check the assignment in the identity provider first.
- The two doc pages that disagree about enforcement.

## Next skill

scim-and-groups-plan (planned), after SSO is verified.
