# Git host facts

Last checked: 2026-12-08. Product names and pages are mid-rename, so re-check these links before a customer call. One row, on marketplace plugins, is only on the Cloud Agents help page. That link came from a search result, because the docs index does not link it.

| Fact | Source |
| --- | --- |
| Before anyone can start a cloud agent from a repository, an account admin needs to connect source control for the account. | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| The guide lists GitHub (Cloud and Enterprise Server), GitLab (Cloud and Self-Hosted), Bitbucket Cloud, and Azure DevOps. | [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide) |
| Environment setup asks you to connect a GitHub, GitLab, Azure DevOps or Bitbucket account and select one or more repositories. | [cloud agent setup](https://cursor.com/docs/cloud-agent/setup) |
| An environment can hold several repositories, so one agent can work across frontend, backend, infrastructure and shared-library repos in the same run. | [cloud agent setup](https://cursor.com/docs/cloud-agent/setup) |
| On GitHub, cloud agents author and commit as `Cursor Agent <cursoragent@cursor.com>`, not as the person who started the agent. On GitLab they commit as the project access token's bot user. | [cloud agent secrets and network](https://cursor.com/docs/cloud-agent/security-network) |
| Cloud agents run command-based hooks from `.cursor/hooks.json` in the repository. | [cloud agents](https://cursor.com/docs/cloud-agent) |
| The network page contradicts itself on on-premises GitHub Enterprise Server. Its list of what cloud agents can access names GitHub Enterprise Server (self-hosted), and its list of what they cannot access names on-premises GitHub Enterprise Server. | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| Private connectivity for Enterprise teams that need cloud agents to reach private source control systems and package registries lists AWS PrivateLink and Cloudflare Tunnel. VPC peering is not offered. | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| Plugins from team marketplaces imported from GitLab, Bitbucket or Azure DevOps are not installed in cloud agents, and the agent starts without them. Importing the marketplace from a GitHub repository avoids this. | [Cloud Agents help](https://cursor.com/help/ai-features/cloud-agents.md) |
