---
name: field-feedback
description: Drafts feedback for product that is specific enough to act on, with reproduction steps, one plain customer impact line and the workaround that could become the product's paved road. Use when a customer hits a gap or a bug and you have a workaround or can describe one. Not for a live outage, use escalation-handling.
metadata:
  maturity: draft
---

# Field feedback

Turn one customer problem into a note product can act on. Facts live in `references/feedback.md`.

## Use it when

- A customer hit a gap, a bug or a confusing page and you can show it again.
- You built a workaround, or can describe one, and other customers may need it too.

## Not for

- A live outage or a blocked rollout. Use escalation-handling.
- Answering a customer's pushback. Use objection-handling.

## Inputs

- What the customer tried and what they saw.
- The product surface, version and plan tier, if known.
- Any workaround and who is using it.

## Steps

1. Say what happened in one sentence: what was expected and what happened instead.
2. Write the reproduction. Give the surface, version and plan, then numbered steps, what you saw and how often. Mark anything you could not confirm (my read).
3. Write one plain customer impact line: who is affected and what it costs them, in the customer's words where you can.
4. Describe the gravel road: the workaround, who runs it and what it costs to keep.
5. Describe the paved road: what the product would do so the workaround is not needed, and which other accounts would gain (my read).
6. Keep it a draft. Do not send it from this skill. The account team decides where it goes.

## Output

A feedback note that starts with the shared artifact header.

```markdown
# Field feedback

## What happened
## Reproduction
## Customer impact
## Gravel road and paved road
```

## Evidence

- Product behavior links the vendor's page. What you saw yourself is stated as what you saw.
- Which other accounts would gain, and the shape of the paved road, say "(my read)".

## Watch for

- Feedback with no steps. Product cannot act on "it is confusing".
- Several problems in one note. Write one note for each.
- A customer impact line that blames a person or guesses at their feelings.
- Sending the draft yourself.

## Next skill

None. Hand the draft to the account team, then go back to the skill you were running.
