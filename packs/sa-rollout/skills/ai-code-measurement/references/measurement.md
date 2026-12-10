# Measurement facts

Last checked: 2026-12-10. The product rows come from the vendor's docs. The method rows come from DX, a company that sells engineering measurement, so they are a vendor's view of method and not a product rule. The plan also names a DX framework PDF. I did not read it, so only the blog post is cited.

| Fact | Source |
| --- | --- |
| Usage analytics are available for Team and Enterprise. Team admins see data for everyone. Members see their own data and, for some views such as the Usage Leaderboard, select other users. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| The Usage Leaderboard is viewable by all users in the team. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| Analytics data is collected only from users on client version 1.5 or higher. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| AI Share of Committed Code is the share of changed lines in commits that diff signatures attribute to the Agent or Tab. Detection runs on the user's device and only line counts are stored. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| Automated code formatting can invalidate diff signatures. Local commit and PR attribution settings control trailers and footers only, not Usage Analytics. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| A user counts as active in a period if they use at least one AI feature. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| Dashboard filters take up to 10 users and 90 continuous days. Programmatic access to analytics through the Admin API is Enterprise only. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| The Compare view lets viewers compare usage across teams and individual developers, to find adoption patterns. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| Grok Bot Conversation Insights is available to all Enterprise teams that use Grok Bot, and Disable Conversation Insights must be off in team settings. If the team restricts the analytics dashboard to admins, a person also needs permission to manage analytics to see Conversation Insights. The page does not say this applies to other views. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| The AI Code Tracking API reports per-commit lines by Tab, Composer and non-AI. It is Enterprise only, in Alpha, and response shapes may change. Each commit record carries the author's email. | [AI code tracking API](https://cursor.com/docs/account/teams/ai-code-tracking-api) |
| The API counts only the git repository at the top of the workspace root. Commit hashes are not unique, so an amended commit can appear twice. | [AI code tracking API](https://cursor.com/docs/account/teams/ai-code-tracking-api) |
| AI adoption, token usage and tasks given to agents are diagnostic telemetry. They show how work is done, not whether outcomes improved. | [DX, Core 4 in the age of AI](https://getdx.com/blog/revisiting-the-dx-core-4-in-the-age-of-ai/) |
| Outcomes are speed, effectiveness, quality and business impact. A high adoption number does not prove success on its own. | [DX, Core 4 in the age of AI](https://getdx.com/blog/revisiting-the-dx-core-4-in-the-age-of-ai/) |
| PR throughput is a poor instrument for judging an individual developer, and DX's author says that using it for individuals is the wrong application. It is useful as a system-level signal. | [DX, Core 4 in the age of AI](https://getdx.com/blog/revisiting-the-dx-core-4-in-the-age-of-ai/) |
