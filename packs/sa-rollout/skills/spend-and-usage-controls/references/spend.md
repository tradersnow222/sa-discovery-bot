# Spend and usage facts

Last checked: 2026-12-08. Plan names are mid-rename between legacy plans and The X Subscription, so confirm which one the customer is on before a call. The billing groups link came from a search result because the docs index does not link it, and the spend limits link came from the same search.

| Control | Plan tier | What it does | Source |
| --- | --- | --- | --- |
| Team spend limit | Teams: one limit for the whole team, fixed or per seat. Enterprise: team-level plus member-level limits | Caps paid additional usage. When a user reaches it, their additional usage stops until the limit rises or the period resets. | [spend limits help](https://grok.com/help/account-and-billing/spend-limits) |
| Member and group overrides | Enterprise | A member limit comes from the Members tab and a group limit from the Groups tab. A user with several limits gets the highest. Changing the team limit does not change an existing override. | [spend limits help](https://grok.com/help/account-and-billing/spend-limits) |
| Only Admins Can Edit Usage Settings | Legacy Teams and Enterprise | When off, any member can change the team-level limit. When on, only admins can. Member and group overrides are always admin-only. | [spend limits help](https://grok.com/help/account-and-billing/spend-limits) |
| Dynamic Spend Limits | Enterprise (the pooled usage page names it). The help page shows the toggle in the Spending tab without naming a plan | Raises or lowers the team limit in proportion to seat count. | [spend limits help](https://grok.com/help/account-and-billing/spend-limits) and [pooled usage](https://cursor.com/docs/enterprise/pooled-usage) |
| Spend alerts | Pooled usage page, Enterprise | Notifies when team or member spend reaches a threshold. It does not block usage. | [pooled usage](https://cursor.com/docs/enterprise/pooled-usage) |
| Pooled usage | Enterprise | One shared pool with a committed amount, tracked across the contract term. Only admins can change its settings. | [pooled usage](https://cursor.com/docs/enterprise/pooled-usage) |
| Billing groups | Enterprise | Attributes each member's usage to one group at the time it happens, for reporting and chargebacks. SCIM can sync a group. Deleting a group moves its history to Unassigned. | [billing groups](https://cursor.com/docs/account/enterprise/billing-groups) |
