---
name: agent-governance-plan
description: Plans which agent controls a customer needs and which tool provides each, separating rules that guide from hooks and approvals that enforce. Use when a security team asks how to stop agents doing something, or before enabling auto-run or cloud agents. Not for privacy decisions, use privacy-and-data-review (planned), and not for writing the customer's rules, use rules-and-context-seeding (planned).
metadata:
  maturity: draft
---

# Agent governance plan

Turn each thing the customer wants to prevent into the control that can do it. Facts live in `references/governance.md`.

## Use it when

- A security team asks how to stop agents from running a command, reading a file, or reaching a site.
- The customer is about to turn on auto-run, cloud agents, or MCP servers.

## Not for

- Privacy and retention. Use privacy-and-data-review (planned).
- Drafting the first team rules. Use rules-and-context-seeding (planned).

## Inputs

- The account record and the security contact.
- A list of what the customer wants to prevent, in their words.
- Which surface the customer uses, the desktop app or the terminal UI.

## Steps

1. For each item, ask whether a mistake would be a nuisance or an incident.
2. Nuisance: a rule can guide the model. Write it as guidance. Rules guide. They do not enforce.
3. Incident: choose an enforcing control, such as a hook, an approval step, or isolation in a cloud agent. A rule alone is never the answer.
4. For every protective hook, set fail-closed so a crash or timeout blocks the action. Dashboard-distributed hooks cannot set it, so put protective hooks in device-managed files. If they must live in the project, pair them with `.cursor` directory protection, because an agent could otherwise edit the hook file (my read).
5. Treat the command allowlist as a convenience, not a boundary. Auto-review is the default run mode from version 3.6, so confirm which mode the customer's users actually pick.
6. For MCP servers and models, the enterprise index lists an allowlist for each on the Enterprise plan. Confirm the plan and the dashboard setting before promising either (my read).
7. State the limit: an agent runs with the user's own access, so isolation needs a cloud agent, a separate VM, or file permissions.

## Output

A plan note that starts with the shared artifact header.

```markdown
# Agent governance plan

## Controls by risk
## Hooks and fail-closed
## MCP and models
## Isolation
```

## Evidence

- Control facts link the pages in `references/governance.md`.
- Anything about the customer's own risks is labeled "(my read)" unless a document backs it.

## Watch for

- Calling a rule a control.
- A protective hook that fails open.
- Promising an MCP or model allowlist before checking the dashboard.

## Next skill

audit-and-telemetry-plan (planned).
