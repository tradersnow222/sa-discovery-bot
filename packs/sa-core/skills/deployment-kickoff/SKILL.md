---
name: deployment-kickoff
description: Writes the post-sale deployment kickoff onto the account record from discovery results and the kickoff meeting. Use when discovery is captured and the kickoff meeting is set. Not for discovery itself, use account-discovery, and not for rollout items, use rollout-tracker.
metadata:
  maturity: worked-example
---

# Deployment kickoff

Turn what discovery found into the kickoff brief. The record keeps the solutions architect. The meeting supplies two more people.

## Use it when

- Discovery is captured and the gaps are listed on the record.
- The kickoff meeting has a date and the customer has named its people.

## Not for

- Discovery questions. Use account-discovery.
- The proof of concept scorecard. It is FE handoff, not SA work, and the kickoff does not copy it.

## Inputs

- The account record after discovery.
- From the meeting: `ai_deployment_manager` and `customer_platform_lead`. Both are required.

## Steps

1. Confirm both meeting roles have a real name. The code refuses a blank one.
2. Write the brief:

   ```python
   from discovery_template.kickoff import write_kickoff_brief
   record = write_kickoff_brief(record, {
       "ai_deployment_manager": "Willa Brent",
       "customer_platform_lead": "Nim Quorley",
   })
   ```

3. Check the attendees: the solutions architect from the record, plus the two meeting roles.
4. Read the sourced claims and the "my read" claims. They keep their labels.
5. Read the open gaps aloud at the kickoff. Agree who closes each one.

## Output

The `kickoff-brief` payload on the record, and a short kickoff note that starts with the shared artifact header.

```markdown
# Kickoff note

## Attendees
## What discovery found
## Open gaps
## Next skill
```

## Evidence

- Sourced claims stay sourced with their links. "my read" claims stay "my read".
- Gaps stay open. The kickoff never answers them.

## Watch for

- A blank or placeholder name for either meeting role.
- Someone asking to copy the proof of concept scorecard into the brief. Point them to the FE handoff.

## Next skill

rollout-tracker, to turn the kickoff into owned rollout items.
