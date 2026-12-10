---
name: pilot-cohort-design
description: Designs a small pilot group for a rollout, covering who is in, what counts as success, and what would stop it. Use when a customer agrees to try the product with a first group before a wider rollout. Not for the training session itself, use enablement-workshop (planned).
metadata:
  maturity: draft
---

# Pilot cohort design

Write down who is in, how they will know it worked, and what would stop it, before the pilot starts. Notes live in `references/pilot.md`.

## Use it when

- A customer agrees to try the product with a first group.
- A wide rollout is being discussed and no pilot exists yet.

## Not for

- Running the training session. Use enablement-workshop (planned).
- Measuring adoption after launch. Use adoption-monitor (planned).

## Inputs

- The account record, with kickoff done.
- The first repositories, from git-host-and-repo-readiness (planned).
- The sponsor and the people who volunteered.

## Steps

1. Pick the group. Take volunteers who work in the first repositories, and add one skeptic who will say plainly what does not work (my read).
2. Name the pilot lead on the customer side. One person, one name.
3. Pick the work. People use the product on their own real repositories, not on a demo (my read).
4. Write the exit criteria before anyone starts: the adoption signals that mean go wider, each with a number and a date, agreed with the sponsor.
5. Write the stop condition: what would end the pilot early, and who decides.
6. Describe what a failed pilot looks like, so a bad result is not argued about later.
7. Set a review date. At the review, record go, fix, or stop.

## Output

A pilot design note that starts with the shared artifact header.

```markdown
# Pilot cohort design

## Cohort
## Exit criteria
## Stop condition
```

## Evidence

- The one sourced fact links the page in `references/pilot.md`.
- Group size, thresholds and dates are choices and say "(my read)".

## Watch for

- A pilot with no stop condition.
- Exit criteria written after the results are in.
- Only enthusiasts in the group.

## Next skill

enablement-workshop (planned), then adoption-monitor (planned).
