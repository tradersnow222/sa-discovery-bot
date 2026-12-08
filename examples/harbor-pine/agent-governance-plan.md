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

- The production database hook sets fail-closed (my read)
- A hook that crashes or times out lets the action through unless it sets `failClosed: true` [hooks](https://cursor.com/docs/hooks).
- Dashboard hooks cannot set fail-closed, so the hook goes in device-managed files, which rank above project hooks [hooks](https://cursor.com/docs/hooks).
- If it had to live in the project, Harbor Pine Supply would also turn on `.cursor` directory protection (my read)

## MCP and models

- The enterprise index lists an MCP allowlist and model access control for the Enterprise plan, so Idris Pell's team checks the dashboard before the rollout promises either [enterprise index](https://cursor.com/docs/enterprise).

## Isolation

- The finance repo work goes through cloud agents in a separate VM (my read)
- Agents run with the user's own access, with no boundary between an agent and the user account [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls).
- Auto-review is the default run mode from version 3.6 [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls).
