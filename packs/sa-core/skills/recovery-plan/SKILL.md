---
name: recovery-plan
description: Writes a 30-day plan when adoption is slipping, starting from an adoption reading and ending with a re-reading. Use when an adoption reading says not-in-use, active users fall, or a sponsor mentions trying another tool. Not for a live outage, use escalation-handling (planned).
metadata:
  maturity: draft
---

# Recovery plan

Turn a slipping signal into a 30-day plan with a named owner. Facts live in `references/recovery.md`.

## Use it when

- An adoption reading says not-in-use for a rollout item.
- Active users fall between two periods.
- The sponsor says another tool is being tried.

## Not for

- A live outage or blocked rollout. Use escalation-handling (planned).
- Planning to grow an account. Use expansion-plan (planned).

## Inputs

- The adoption reading that triggered the plan, with its rollout item id.
- The account record, the sponsor and the pilot group.
- What the customer said, in their words.

## Steps

1. Quote the trigger: the reading, its date and the rollout item id.
2. Name the likely causes as guesses, and ask the sponsor which is right (my read).
3. Name one owner for the plan. One person, one name.
4. Week one: confirm the cause with the people who stopped using it.
5. Weeks two and three: one fix for each confirmed cause, each with an owner and a date.
6. Week four: take a new adoption reading and compare it with the trigger.
7. Write competitive risk as what was said, with who said it. Do not guess (my read).
8. If the new reading is still not-in-use, say so and escalate with escalation-handling (planned).

## Output

A recovery plan that starts with the shared artifact header.

```markdown
# Recovery plan

## Trigger
## Thirty-day plan
## Competitive risk
```

## Evidence

- The trigger quotes a reading and the usage numbers link the analytics page.
- Plan shape and risk judgments say "(my read)".

## Watch for

- A plan with no trigger reading.
- Fixing a cause nobody confirmed.
- Writing competitive risk as fact when it is a worry.

## Next skill

expansion-plan (planned), once the new reading is in-use.
