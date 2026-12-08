# Device policy facts

Last checked: 2026-12-08. Product names and pages are mid-rename, so re-check this link before a customer call.

## Allowed team IDs

| Fact | Source |
| --- | --- |
| The allowed team ID policy stops people from signing in to personal accounts on company devices. Device management enforces it on the computer. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The `AllowedTeamId` policy value is a string holding a comma-separated list of team IDs. It matches the `cursorAuth.allowedTeamId` setting. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| A user who signs in with any team ID not on the list is logged out and shown an error. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |

## Extension allowlist

| Fact | Source |
| --- | --- |
| The `extensions.allowed` setting is a JSON object. Keys are publisher names or full extension IDs, and values say whether each is allowed. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| It uses an allowlist model. Once any entry is added, any extension not listed is blocked. There is no implicit allow-all. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| An entry set to false does not block only that publisher. It blocks every other publisher too, because nothing else is on the list. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| To block named extensions and allow the rest, add a `"*": true` entry next to the entries to deny. More specific entries override the wildcard. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| Team admins can set the allowlist in the dashboard's Security and Identity section. Leaving the field empty stops pushing a value. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| Clearing the dashboard field does not remove the policy clients already applied. To reset everyone to allow all, deploy `{"*": true}` first, wait for clients to pick it up, then clear the field. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The dashboard route needs Agents Window version 2.1 or later. Older versions do not apply the restrictions. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The `AllowedExtensions` policy value is a JSON string of allowed publishers and extensions. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |

## Precedence

| Fact | Source |
| --- | --- |
| The `AllowedTeamId` policy overrides the `cursorAuth.allowedTeamId` setting. The `AllowedExtensions` policy overrides both the dashboard value and the user's `extensions.allowed` setting. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
