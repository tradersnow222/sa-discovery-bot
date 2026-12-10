# Discovery questions

Last checked: 2026-12-08. Mirrors `discovery_template/questions.py`. A test fails if the two drift.

| Id | Question | Source |
| --- | --- | --- |
| `trust-center` | Has the team reviewed the trust center for audits, certifications, policies, and subprocessors? | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `sso` | Is SSO complete with a SAML 2.0 provider? Do this before SCIM. | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `scim` | Will you enable SCIM for automated provisioning? This is optional, and it comes after SSO. | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `org-teams-groups` | Do you need organizations, teams, and groups beyond a single team? This is optional, and it comes after SCIM. | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `git-host` | Is the git host connected before anyone starts a cloud agent from a repository? | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `mdm-allowed-team-ids` | Are company devices managed with MDM, including AllowedTeamIDs, so personal accounts cannot be used there? | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `usage-alerts` | Are usage alerts set from the admin dashboard? | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| `privacy-mode` | Is Privacy Mode still on for the enterprise team, and enforced so members cannot turn it off? It is on by default for enterprise teams. | [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance) |
| `cloud-agent-storage` | If cloud agents will be used, has the team accepted that they are the feature that stores code? If policy forbids code storage, leave them off. They are optional. | [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance) |
| `model-retention` | Have admins approved any models that keep provider-side data retention? Those requests fail until that approval. | [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance) |
| `analytics` | How will the team measure usage with the analytics dashboard? | [enterprise overview](https://cursor.com/docs/enterprise) |
| `ai-code-tracking` | Will the team use the AI code tracking API for per-commit measurement? | [ai code tracking api](https://cursor.com/docs/account/teams/ai-code-tracking-api) |
