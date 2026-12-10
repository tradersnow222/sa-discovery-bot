---
name: git-host-and-repo-readiness
description: Gets source control connected and the first repositories chosen before any cloud agent starts. Use when the git-host discovery question is open, or a customer wants to try cloud agents on a repository. Not for network reach to private hosts, use network-readiness.
metadata:
  maturity: draft
---

# Git host and repo readiness

Connect the git host first, then pick repositories. Facts live in `references/git-host.md`.

## Use it when

- The `git-host` discovery question is open.
- The customer wants a cloud agent to work on a repository.

## Not for

- Proxies and firewalls. Use network-readiness.
- Privacy decisions about code storage. Use privacy-and-data-review.

## Inputs

- The account record and the git platform the customer uses.
- The name of the account admin who can connect source control.
- The repositories the customer would like to try first.

## Steps

1. Connect the git host. An account admin does this before anyone starts a cloud agent from a repository.
2. Confirm the customer's platform is on the list in the reference. If it is self-hosted, the network page contradicts itself on on-premises GitHub Enterprise Server, so do not promise reach. Ask the network team whether private connectivity (AWS PrivateLink or Cloudflare Tunnel, Enterprise) is in place (my read).
3. Decide the access scope: only the repositories chosen for the first group, not the whole organization (my read).
4. Pick the first repositories. Prefer active repos with a clear owner and a working test run (my read).
5. Note that cloud agent commits are authored as the agent, so a review rule that checks the author needs to expect the agent's identity (my read).
6. Check whether the repositories carry hooks in `.cursor/hooks.json`, because cloud agents run them.
7. If the team shares plugins from a marketplace imported from GitLab, Bitbucket or Azure DevOps, say they will not be installed in cloud agents, per the Cloud Agents help page.
8. Only then tell the pilot group they can start cloud agents.

## Output

A readiness note that starts with the shared artifact header.

```markdown
# Git host and repo readiness

## Connection
## Repository scope
## First repositories
```

## Evidence

- Platform and setup facts link the pages in `references/git-host.md`.
- Choices about scope and which repositories go first say "(my read)".

## Watch for

- A pilot group starting cloud agents before the host is connected.
- Granting access to every repository for a small trial.
- Review rules that expect a human author on agent commits.

## Next skill

pilot-cohort-design.
