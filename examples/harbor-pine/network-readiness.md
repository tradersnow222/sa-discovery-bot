# Network readiness

Account: harbor-pine (Harbor Pine Supply)
Skill: network-readiness
Stage: rollout-tracker
Written: 2026-12-08
Status: draft

## Hosts to allow

- Ask Nim Quorley to allow the vendor hosts on port 443, using the list copied from the page today [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- Harbor Pine Supply's proxy is made up, and its admin is Nim Quorley (my read)

## TLS inspection exclusions

- The same hosts are excluded from TLS inspection, or streaming responses stall [network configuration](https://cursor.com/docs/enterprise/network-configuration).
- The roaming profile for the sales team gets the same exclusions (my read)

## Streaming checks

- The streaming curl tests run from a machine on the office network, and the result is pasted here. Output arriving all at once means the proxy is buffering [network configuration](https://cursor.com/docs/enterprise/network-configuration).

## Cloud agent limits

- Harbor Pine Supply's warehouse systems sit behind its firewall (my read).
- Cloud agents cannot reach resources behind a corporate firewall, so the warehouse team uses the Agents Window on machines inside the network [network configuration](https://cursor.com/docs/enterprise/network-configuration).
