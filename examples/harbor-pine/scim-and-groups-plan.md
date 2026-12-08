# SCIM and groups plan

Account: harbor-pine (Harbor Pine Supply)
Skill: scim-and-groups-plan
Stage: discovery
Written: 2026-12-08
Status: draft

## Group mapping

- SSO is verified, so SCIM can start. SCIM needs an active SSO connection [SCIM page](https://cursor.com/docs/account/teams/scim).
- Harbor Pine Supply is one team, so directory groups apply inside that team [SCIM page](https://cursor.com/docs/account/teams/scim).
- Nim Quorley owns the `pilot-engineers` group in the identity provider (my read)
- Existing team members from before SCIM are reviewed by Quinn Adler and removed by hand where needed [SCIM page](https://cursor.com/docs/account/teams/scim).

## Joiner and leaver test

| Test | Steps | Expected | Evidence |
| --- | --- | --- | --- |
| Joiner | Assign a test user to the SCIM application, then sign in once | The user appears on the members dashboard after first sign-in | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| Leaver | Unassign the same test user from the SCIM application and from the SSO application | The user is removed from the team, and the SSO assignment is gone | [SCIM page](https://cursor.com/docs/account/teams/scim) and [SSO page](https://cursor.com/docs/account/teams/sso) |
| Group sync | Add the test user to `pilot-engineers` with push group provisioning on | The group and its member show as read-only in the product | [SCIM page](https://cursor.com/docs/account/teams/scim) |

## Open items

- Decide whether the pilot group needs a role set from the directory, which means mapping it to a team (my read)
- If the pilot group is mapped with a role, admins can no longer change roles on that team in the dashboard [SCIM page](https://cursor.com/docs/account/teams/scim).
