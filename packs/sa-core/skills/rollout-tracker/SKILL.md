---
name: rollout-tracker
description: Writes open rollout items onto the account record, each with an owner who attended the kickoff. Use when the kickoff brief is on the record and the team is ready to plan the rollout. Not for tracking usage, use adoption-monitor, and not for the kickoff itself, use deployment-kickoff.
metadata:
  maturity: worked-example
---

# Rollout tracker

Turn the kickoff into a short list of owned rollout items.

## Use it when

- The `kickoff-brief` payload is on the record.
- Open gaps from discovery need someone to close them.

## Not for

- Reading whether people use the product. Use adoption-monitor.
- Proof of concept follow-ups. Those are FE handoff, not SA work.

## Inputs

- The account record after the kickoff.
- A list of items. Each has an `id`, a `title`, and an `owner`.

## Steps

1. List one item per open gap, plus any rollout step agreed at the kickoff.
2. Give each item an owner. The rule in the code: a rollout item owner must be a kickoff attendee. That means `solutions_architect`, `ai_deployment_manager`, or `customer_platform_lead`.
3. Write the items:

   ```python
   from discovery_template.rollout import write_rollout_tracker
   record = write_rollout_tracker(record, [
       {"id": "connect-git-host", "title": "Connect the git host", "owner": "Nim Quorley"},
   ])
   ```

4. Every item starts open. Status changes come later.

## Output

The `rollout-tracker` payload on the record, and a short rollout note that starts with the shared artifact header.

```markdown
# Rollout note

## Items
## Owners not yet named
## Next skill
```

## Evidence

- Each item that closes a discovery gap links the gap's question source.
- Items you added from your own judgment say "(my read)".

## Watch for

- An owner who did not attend the kickoff. The code refuses it. Add them to the kickoff first or pick an attendee.
- Duplicate item ids. The code refuses them.

## Next skill

adoption-monitor, once items are under way.
