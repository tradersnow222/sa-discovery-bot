# Device policy facts

Last checked: 2026-12-08. Product names and pages are mid-rename, so re-check this link before a customer call.

| Fact | Source |
| --- | --- |
| Device management can enforce an allowed team IDs policy. It stops people from signing in to personal accounts on company devices. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The allowed team IDs setting takes a comma-separated list of team IDs. A user who signs in with any other team ID is logged out and shown an error. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The device management policy overrides the matching user setting on the device. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The extension allowlist uses an allowlist model. Once any entry is added, any extension not listed is blocked. There is no implicit allow-all. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| An entry set to false does not block only that publisher. It blocks every other publisher too, because nothing else is on the list. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| To block named extensions and allow the rest, add a wildcard entry set to true next to the entries to deny. More specific entries override the wildcard. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| Clearing the admin portal field stops pushing a value but does not remove the policy clients already applied. To reset everyone to allow all, push the wildcard entry set to true first, wait for clients to pick it up, then clear the field. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The device management policy overrides both the admin portal value and the user setting. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| The admin portal route for the extension allowlist needs a recent client version. Older clients do not apply it. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
