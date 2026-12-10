---
name: successor-handoff-pack
description: Packs what another solutions architect needs on day one of an account, with the account state, the people, the open items and where each artifact lives, and gives every open item an owner and a date. Use when the account is moving to a different solutions architect. Not for the Field Engineer's pre-sale handoff, use fe-handoff-intake.
metadata:
  maturity: draft
---

# Successor handoff pack

Give the next solutions architect one pack that lets them start on day one. Facts live in `references/successor.md`.

## Use it when

- The solutions architect on the account is changing, for leave, a new role or a reassignment.
- A second architect is joining and needs the account's current state.

## Not for

- The Field Engineer's pre-sale handoff. Use fe-handoff-intake.
- A live outage. Use escalation-handling.

## Inputs

- The account record, with its stage and the artifacts written so far.
- The people on both sides: sponsor, platform lead, account team.
- Open items from the rollout tracker, escalations and plans, with their owners and dates.

## Steps

1. Write where the account stands in three or four sentences: the stage, what is in use and what is stuck. Quote the latest reading or review, do not rewrite it (my read).
2. List the people: the customer sponsor and platform lead, and the account team on our side. Say who the successor should meet first (my read).
3. List every open item in a table with an owner and a date. An item with no owner or no date goes back to its owner before the pack is handed over (my read).
4. List where each artifact lives, such as the discovery note, kickoff brief, rollout tracker, adoption note and business review.
5. Write the commitments and risks the successor must not miss, in the words that were said, and mark your own reading "(my read)".
6. Name the day one actions for the successor, each with a date.
7. Hand the pack over in a live walk-through, and note the date it was accepted (my read).

## Output

A handoff pack that starts with the shared artifact header.

```markdown
# Successor handoff pack

## Where the account stands
## People
## Open items
| Item | Owner | Date | Label |
| --- | --- | --- | --- |
## Artifacts and where they live
## Commitments and risks
## Day one for the successor
```

## Evidence

- State comes from the record and the artifacts, and is quoted.
- People, priorities and your reading of risk say "(my read)".

## Watch for

- An open item with no owner or no date.
- A pack that lists everything and says what matters first nowhere.
- Carrying the Field Engineer's scorecard. That stays FE handoff, not SA work.

## Next skill

None. The successor opens sa-orient and reads the record from there.
