---
name: fe-handoff-intake
description: Receives the Field Engineer's pre-sale handoff, which covers scorecard results, success criteria, and open items with owners and dates, and records what the solutions architect takes on. Use when discovery is captured and the account moves from pre-sale to post-sale. Not for filling or re-scoring the proof of concept, which the Field Engineer owns, and not for discovery, use account-discovery.
metadata:
  maturity: worked-example
---

# FE handoff intake

The Field Engineer owns the pre-sale proof of concept. This skill receives what they hand over. It never fills the scorecard.

## Use it when

- The deal is signed and the Field Engineer is handing the account over.
- The record stage is `poc-scorecard` and you need to move on.

## Not for

- Running, filling, or re-scoring the proof of concept. That is FE handoff, not SA work.
- Discovery questions. Use account-discovery.

## Inputs

- What the Field Engineer sends: the scorecard result, the success criteria, and open items.
- The account record. Its `poc-scorecard` payload is read only.

## Steps

1. Ask the Field Engineer for the scorecard result and the success criteria in their own words.
2. List each open item with an owner and a date. An item with no owner goes back to the Field Engineer before you accept it.
3. Mark which success criteria the post-sale rollout must keep proving.
4. Write the intake note. Label it FE handoff, not SA work.
5. If no field engineer is on the record, note that. It is not a gap. See `docs/fe-handoff.md`.

## Output

An intake note that starts with the shared artifact header.

```markdown
# FE handoff intake (FE handoff, not SA work)

## Received from the Field Engineer
## Open items with owners and dates
## What the SA carries forward
```

## Evidence

- What the Field Engineer said is quoted and attributed to them.
- Your own reading of risk says "(my read)".

## Watch for

- Being asked to fix up the scorecard. Decline and send it back to the Field Engineer.
- Open items with no date. Ask for one before kickoff.

## Next skill

deployment-kickoff. Discovery comes before this stage and kickoff comes after it.
