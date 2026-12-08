# SSO setup plan

Account: harbor-pine (Harbor Pine Supply)
Skill: sso-setup-plan
Stage: discovery
Written: 2026-12-08
Status: draft

## Decisions

- Harbor Pine Supply says its identity provider speaks SAML 2.0 (my read)
- SAML 2.0 is the protocol the product supports [SSO page](https://cursor.com/docs/account/teams/sso).
- Harbor Pine Supply is on a team plan (my read)
- On a team plan, SSO is set up in Team Settings, not in an organization's settings [SSO page](https://cursor.com/docs/account/teams/sso).
- Quinn Adler and Nim Quorley are the two admins who keep a way in if the identity provider is down (my read)

## Rollout order

- Nim Quorley builds a five-person test group and assigns it directly (my read)
- Nested groups often fail, so assign users directly or through a direct member group [SSO page](https://cursor.com/docs/account/teams/sso).
- Connect the provider, then verify the domain. After both are active, everyone on the domain must use SSO [SSO page](https://cursor.com/docs/account/teams/sso).
- New users auto-enroll when they sign in through SSO [SSO page](https://cursor.com/docs/account/teams/sso).
- Nim Quorley checks the assignment list before the domain goes live (my read)
- SCIM starts only after the test group signs in cleanly [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management).

## Open items

- Confirm in the admin dashboard that SSO cannot be limited to a subset of one domain, because the two doc pages disagree (my read)
