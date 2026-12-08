# Rules facts

Last checked: 2026-12-08. The rules page covers two surfaces that behave differently, so confirm which one the customer uses before a call.

| Fact | Source |
| --- | --- |
| There are four kinds: project rules, user rules, team rules and AGENTS.md. Team rules are managed from the dashboard and are available on Team and Enterprise plans. | [rules page](https://cursor.com/docs/context/rules) |
| Project rules live in `.cursor/rules` as `.mdc` files and are version-controlled. A plain `.md` file there is ignored by the rules system in the desktop app. | [rules page](https://cursor.com/docs/context/rules) |
| A rule is applied always, intelligently from its description, to files that match a pattern, or manually when mentioned in chat. | [rules page](https://cursor.com/docs/context/rules) |
| AGENTS.md is a simple alternative to project rules, and nested AGENTS.md files in subdirectories apply to files in that directory, with more specific instructions taking precedence. | [rules page](https://cursor.com/docs/context/rules) |
| Rules do not affect Tab or other AI features. | [rules page](https://cursor.com/docs/context/rules) |
| Rules are suggestions, not guarantees. Combine them with enforcement hooks for requirements that must be followed. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
