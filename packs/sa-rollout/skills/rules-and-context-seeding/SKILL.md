---
name: rules-and-context-seeding
description: Seeds a customer's first team rules and project rules, and sets a light review process for changing them. Use when a pilot group starts, or when agents keep ignoring a team convention. Not for blocking actions, use agent-governance-plan, because rules guide and do not enforce.
metadata:
  maturity: draft
---

# Rules and context seeding

Give agents the team's conventions in the right place, and keep the rules reviewed. Facts live in `references/rules.md`.

## Use it when

- A pilot group is about to start and has no rules yet.
- Agents keep missing a convention the team cares about.

## Not for

- Stopping an action. Rules guide. They do not enforce. Use agent-governance-plan.
- Writing the pilot plan. Use pilot-cohort-design (planned).

## Inputs

- The account record and the pilot repositories.
- The conventions the team says agents get wrong, in their words.
- Who owns each repository's rules.

## Steps

1. Ask which surface the customer uses, the Agents Window or the Terminal UI, because they read different rule files. Then ask the pilot group for the three conventions agents get wrong most often.
2. Choose where each lives: a team rule for company-wide standards, a project rule or AGENTS.md for one repository. The "Enforce this rule" toggle on a team rule means members cannot turn it off, and the model is still not guaranteed to follow it.
3. Keep project rules in the file type the product reads, and check one loads in the customer's surface before you leave.
4. Write each rule short and specific, with one example (my read).
5. Name one owner per repository for changes, and have a second person review a rule change as they would code (my read).
6. Say plainly that rules guide the model and do not enforce. If a convention must never be broken, send it to agent-governance-plan.
7. Review the rules after two weeks and remove any that nobody noticed (my read).

## Output

A seeding note that starts with the shared artifact header.

```markdown
# Rules and context seeding

## Team rules
## Project rules
## Review process
```

## Evidence

- Facts about rule types and files link the pages in `references/rules.md`.
- Choices about wording, owners and review timing say "(my read)".

## Watch for

- A rule file in the wrong format that is silently ignored.
- Treating a rule as a control.
- A long list of vague rules nobody reads.

## Next skill

pilot-cohort-design (planned).
