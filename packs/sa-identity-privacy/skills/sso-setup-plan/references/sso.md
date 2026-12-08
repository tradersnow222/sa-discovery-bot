# SSO facts

Last checked: 2026-12-08. Product names and pages are mid-rename, so re-check these links before a customer call.

| Fact | Source |
| --- | --- |
| SAML 2.0 SSO is available at no extra cost on Teams and Enterprise plans. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| Team-level SSO is set up in Team Settings. Enterprise org admins set up SSO in the Organization's Settings instead. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| The wizard has two parts: the provider connection and domain verification. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| Once domain verification and the provider connection are active, users on that domain must sign in with SSO. There is no separate enforcement toggle. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| New users auto-enroll when they sign in through SSO. User management is handled in the identity provider. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| Each domain is verified separately and configured separately in the identity provider. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| A user who is not assigned to the application in the identity provider cannot sign in. Nested groups often fail, so assign users directly or through a direct member group. Allow a few minutes after saving. | [SSO page](https://cursor.com/docs/account/teams/sso) |
| Set identity controls up in this order: SSO, then SCIM, then device management policies, then roles. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |
| Supported providers include Okta, Azure AD, Google Workspace, and OneLogin. | [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management) |

## Pages disagree

The identity and access management page says you can require SSO for all team members and block password sign-in. The SSO page says there is no separate toggle and that verified domains are required to use SSO. My read: treat the SSO page as the detail and check the live setting in the admin dashboard before you promise a customer a pilot that mixes SSO and non-SSO users on one verified domain.
