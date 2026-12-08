---
name: network-readiness
description: Checks a customer's network is ready before rollout, covering the host allowlist, TLS inspection exclusions, streaming through proxies, and what cloud agents can reach. Use when a rollout is about to start, or when sign-in or agent streaming stalls behind a proxy or gateway. Not for device policy, use device-policy-plan.
metadata:
  maturity: draft
---

# Network readiness

Find proxy and firewall problems before the first users hit them. Hosts and tests live in `references/network.md`.

## Use it when

- A rollout wave is about to start and the customer has a proxy, gateway or firewall.
- Sign-in works but agents stall, or a page stays on "Loading...".

## Not for

- Device policies. Use device-policy-plan.
- Access to private repos. Use git-host-and-repo-readiness.

## Inputs

- The account record.
- The name of the customer's proxy or gateway and its admin.
- The current host list from the vendor page, copied that day.

## Steps

1. Ask which proxy, gateway or firewall sits between users and the internet. Name its admin.
2. Copy the host list from the vendor page. Do not use an old copy.
3. Ask for the hosts to be allowed on port 443, and excluded from TLS inspection and download scanning.
4. Ask for the same exclusions on roaming and off-network profiles.
5. Run the streaming tests from the vendor page from a machine on the customer network. Record whether output arrives over time or all at once.
6. If streaming is buffered, ask the admin to disable buffering for those hosts. The product falls back to HTTP/1.1 on its own, but slower (my read).
7. Tell the customer what cloud agents cannot reach: anything behind the firewall. Point those teams at the desktop app.

## Output

A readiness note that starts with the shared artifact header.

```markdown
# Network readiness

## Hosts to allow
## TLS inspection exclusions
## Streaming checks
## Cloud agent limits
```

## Evidence

- Host and test facts link the page in `references/network.md`.
- What the admin told you is labeled "(my read)" unless a document backs it.

## Watch for

- Excluding the main hosts but forgetting roaming profiles.
- A gateway that scans downloads and holds streams for minutes.
- Promising cloud agents access to a private network.

## Next skill

rollout-tracker, once it is on main.
