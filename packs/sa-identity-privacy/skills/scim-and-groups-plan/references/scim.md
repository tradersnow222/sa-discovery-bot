# SCIM facts

Last checked: 2026-12-08. Product names and pages are mid-rename, so re-check this link before a customer call.

| Fact | Source |
| --- | --- |
| SCIM 2.0 manages team members and directory groups through the identity provider. It is available on Enterprise plans with SSO enabled. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| SCIM needs an active SSO connection. Without one, SCIM management does not appear. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| A user is added when assigned to the SCIM application in the identity provider and removed when unassigned. Changes sync in real time, with a brief delay for large bulk changes. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| Group sync is set up separately from user sync. If groups do not appear, check that push group provisioning is on. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| Synced users and groups are read-only in the product. Change them in the identity provider. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| Users who were on the team before SCIM are not removed automatically. Remove them from the members dashboard, or sync them once and deprovision from the identity provider. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| A provisioned user does not show on the members dashboard until they sign in for the first time. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| Within one team, directory groups control spend limits and policy. For several linked teams, sync a directory group into an organization group and map it to a team. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| Roles are set in the product, not from the identity provider. To set roles from the directory, map an organization group to a team with a role. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| When a group is connected to a team with a role, sync manages roles on that team and admins can no longer change them in the dashboard. Roles stay editable only when no role was selected. | [SCIM page](https://cursor.com/docs/account/teams/scim) |
| A user who is not assigned to the application in the identity provider cannot sign in with SSO, so a leaver needs both assignments removed. | [SSO page](https://cursor.com/docs/account/teams/sso) |
