# Git host and repo readiness

Account: harbor-pine (Harbor Pine Supply)
Skill: git-host-and-repo-readiness
Stage: rollout-tracker
Written: 2026-12-08
Status: draft

## Connection

- Harbor Pine Supply uses GitHub Cloud (my read).
- Quinn Adler, as account admin, connects source control before anyone starts a cloud agent from a repository [admin setup guide](https://cursor.com/docs/enterprise/admin-setup-guide).

## Repository scope

- Only the two pilot repositories are connected for the first group (my read).
- Setup selects one or more repositories, so the scope stays small [cloud agent setup](https://cursor.com/docs/cloud-agent/setup).

## First repositories

- The warehouse scheduling repo and the order intake repo go first, because each has an owner and a working test run (my read).
- Cloud agent commits are authored as the agent, so Harbor Pine Supply's review rule matches that author identity [cloud agent secrets and network](https://cursor.com/docs/cloud-agent/security-network).
