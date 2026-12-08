---
name: audit-and-telemetry-plan
description: Plans how a customer reviews admin changes and streams usage data to their own tools, and what those logs do and do not hold. Use when a security or platform team asks for an audit trail, SIEM feeds, or observability for agent usage. Not for per-person performance metrics, and not for the privacy mode decision, use privacy-and-data-review (planned).
metadata:
  maturity: draft
---

# Audit and telemetry plan

Decide what the customer watches, where it lands, and what stays out. Facts live in `references/audit-telemetry.md`.

## Use it when

- The security team wants an audit trail of admin changes.
- The platform team wants usage metrics in their own observability stack.

## Not for

- Measuring how well individuals work. Use ai-code-measurement (planned).
- Privacy mode. Use privacy-and-data-review (planned).

## Inputs

- The account record and the security contact.
- The customer's plan. Both audit logs and export need the Enterprise plan.
- The destination they use, such as a collector or a SIEM.

## Steps

1. Confirm the plan first. If it is not Enterprise, stop and say so.
2. Audit logs: name who reviews them, how often, and which events matter most. Changes to privacy mode, team rules, hooks and MCP configuration are the ones auditors ask about (my read).
3. Say how events reach the customer: the dashboard with CSV export, the Admin API in windows of up to 30 days per query, or streaming to their SIEM or storage. The 30 days is a query window, not retention. Confirm retention with the vendor (my read).
4. Telemetry: confirm the destination takes OTLP over HTTP with protobuf on a public HTTPS address, and give the network team the current source IP list from the vendor page.
5. Conversation content stays off. Prompts and responses are exported only after the team opts in and the destination turns it on. Teams on Privacy Mode (Legacy) cannot turn it on at all. Ask the security lead in writing before anyone enables it.
6. Action Recording is off by default. Say so, and ask before turning it on. Privacy Mode (Legacy) forces it off.
7. Warn that new metric and log families turn on automatically unless the setting is turned off.

## Output

A plan note that starts with the shared artifact header.

```markdown
# Audit and telemetry plan

## Audit log review
## Streaming destination
## Conversation content
```

## Evidence

- Log facts link the first-party pages in `references/audit-telemetry.md`.
- Customer preferences are labeled "(my read)" unless a document backs them.

## Watch for

- Assuming audit logs show what the agent did. They show who changed settings.
- Turning on conversation content to "see what is happening".
- A destination behind a firewall, since the vendor connects from the internet.

## Next skill

security-questionnaire-response (planned).
