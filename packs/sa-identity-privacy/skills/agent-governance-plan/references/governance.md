# Agent governance facts

Last checked: 2026-12-08. The hooks page covers two surfaces that behave differently, so re-check which one the customer uses before a call.

## Rules guide, controls enforce

| Fact | Source |
| --- | --- |
| Security controls are deterministic. They include terminal command restrictions, enforcement hooks, approval workflows and sandboxing. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
| Rules and commands steer the model. They improve quality but do not guarantee that harmful actions are prevented. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
| Rules are suggestions, not guarantees. Combine them with enforcement hooks for requirements that must be followed. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
| MCP servers add context. Unlike hooks, they do not enforce policy. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |

## Hooks

| Fact | Source |
| --- | --- |
| Hooks are scripts that can observe, block or modify the agent loop. | [hooks](https://cursor.com/docs/hooks) |
| A hook that crashes or times out lets the action through unless it sets `failClosed: true`. | [hooks](https://cursor.com/docs/hooks) |
| `failClosed: true` is the setting the page recommends for security-critical hooks. | [hooks](https://cursor.com/docs/hooks) |
| Exit code 2 from a command hook blocks the action. | [hooks](https://cursor.com/docs/hooks) |
| On Enterprise plans, team hooks are distributed from the dashboard and enterprise-managed hooks can be set system-wide through device management. Dashboard hooks do not take per-hook options such as `failClosed`. | [hooks](https://cursor.com/docs/hooks) |
| The two surfaces differ. In the desktop app a malformed response blocks a permission hook. In the terminal UI it allows the action unless the hook sets `failClosed`. | [hooks](https://cursor.com/docs/hooks) |

## Other controls

| Fact | Source |
| --- | --- |
| Terminal commands need approval by default. The command allowlist is best-effort, not a security boundary. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
| Enterprise teams can restrict which websites agents may open in the browser tool, and can protect the project settings folder, from the dashboard. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
| Agents run on the local machine with the user's own access. There is no boundary between an agent and the user account. For stronger isolation, use cloud agents in a separate VM, file permissions, or a dedicated machine. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |

## Not found

The fetched pages did not describe an MCP server allowlist or a model allowlist. Check the dashboard with the customer before promising either (my read).
