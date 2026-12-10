# Network facts

Last checked: 2026-12-08. The page says documentation is moving to a new host, so re-check this link before a customer call. The host list changes often, so copy it from the page, not from here.

All traffic is HTTPS on port 443 [network configuration](https://cursor.com/docs/enterprise/network-configuration).

## Hosts (excerpt)

This table is an excerpt, not the full list. The full allowlist, with every host and what it is used for, is on the [network configuration page](https://cursor.com/docs/enterprise/network-configuration).

| Host pattern | Used for | Source |
| --- | --- | --- |
| `*.cursor.sh` | API, agent, Tab, and codebase search requests | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| `cursor.com`, `*.cursor.com` | Dashboard links, cloud agents, code review, downloads | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| `*.cursorapi.com`, `*.cursor-cdn.com` | App updates and the extension marketplace | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| `*.cursorvm.com`, `*.*.cursorvm.com` | Hosted computers. Both patterns, because the hostnames are nested | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| The customer's identity provider | Single sign-on | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |

## TLS inspection

- Exclude the hosts above from TLS inspection, or streaming responses stall [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- Apply the exclusions to roaming and off-network proxy profiles too [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- A gateway that scans downloads can hold a streaming response until the connection closes, which can take over ten minutes. The web app then stays on "Loading..." while the desktop app works [network configuration](https://cursor.com/docs/enterprise/network-configuration).

## Streaming

- The product uses HTTP/2 bidirectional streaming by default and falls back to HTTP/1.1 server-sent events when that fails. Zscaler is the proxy named as most affected [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- The page gives curl tests for HTTP/1.1 streaming and HTTP/2 bidirectional streaming. Output should arrive over time. If it arrives all at once, the proxy is buffering [network configuration](https://cursor.com/docs/enterprise/network-configuration).

## Cloud agents

- Cloud agents run on the vendor's infrastructure, not the customer's network. They reach public repos, GitHub Enterprise Cloud, self-hosted GitHub Enterprise Server, GitLab, Bitbucket Cloud and public package registries [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- They cannot reach resources behind the corporate firewall or private registries with no internet access. Use the Agents Window on machines inside the network for those [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- The page contradicts itself on on-premises GitHub Enterprise Server. Its list of what cloud agents can access names GitHub Enterprise Server (self-hosted), and its list of what they cannot access names on-premises GitHub Enterprise Server. Do not promise either until the customer's setup is tested [network configuration](https://cursor.com/docs/enterprise/network-configuration).
