---
name: expansion-plan
description: Writes a short plan for where an account goes next, with one named sponsor and the evidence that supports it, starting from a business review result. Use when a business review shows a result that is in use and the customer could take it to another team. Not for slipping adoption, use recovery-plan.
metadata:
  maturity: draft
---

# Expansion plan

Turn a good result into one next step with a sponsor and evidence. Facts live in `references/expansion.md`.

## Use it when

- A business review reports a result that is in use.
- The customer asks, or the sponsor hints, that another team could use the same setup.

## Not for

- Adoption that is slipping or a rival tool gaining ground. Use recovery-plan.
- Quoting price or closing a deal. The account team owns that.

## Inputs

- The business review, with the KPI and result you are building on.
- The adoption reading for the rollout item behind that result.
- The account record, the sponsor and what the customer said about the next group.

## Steps

1. Quote the result: the KPI, its baseline, target and result, and the review date.
2. Check the rollout item behind it reads in-use. If it reads not-in-use, stop and use recovery-plan.
3. Pick one next place to go: one team, one set of repos or one platform group. Not several at once (my read).
4. Name one sponsor on the customer side who can say yes. Say whether they have agreed or still need to be asked.
5. List the evidence for the move: the result you quoted, how the next group's usage will be separated, and what worked in the first group that another team can repeat.
6. Set the gate: a date for a new adoption reading and what in-use means for the new group (my read).
7. Hand the commercial side to the account team. Bring them the evidence and do not quote a price (my read).

## Output

An expansion plan that starts with the shared artifact header.

```markdown
# Expansion plan

## Where next
## Sponsor
## Evidence
## Next steps
```

## Evidence

- The result quotes the business review, and product facts link the vendor's pages.
- Choosing the next group and the gate say "(my read)".

## Watch for

- Expanding on a result that has no baseline or is not in use.
- A sponsor who has not been asked.
- Proposing several next groups. Pick one.

## Next skill

adoption-monitor, to take the first reading for the new group.
