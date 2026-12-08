# Agent governance plan

Account: harbor-pine (Harbor Pine Supply)
Skill: agent-governance-plan
Stage: kickoff-brief
Written: 2026-12-08
Status: draft

## Controls by risk

- Writing to the production database is an incident. A hook blocks it, and a rule only explains why [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls).
- Naming style in the warehouse code is a nuisance, so a rule guides it, with no control behind it [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls).
- Harbor Pine Supply's security lead, Idris Pell, ranked these two risks (my read)

## Hooks and fail-closed

- The production database hook sets fail-closed, so a crash or timeout blocks the action instead of allowing it [hooks](https://cursor.com/docs/hooks).
- The hook lives in the project files, because dashboard hooks cannot set fail-closed [hooks](https://cursor.com/docs/hooks).

## MCP and models

- The sources do not show an MCP or model allowlist, so Harbor Pine Supply is told to expect none until the dashboard is checked (my read)

## Isolation

- Agents run with the user's own access, so the finance repo work goes through cloud agents in a separate VM [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls).
