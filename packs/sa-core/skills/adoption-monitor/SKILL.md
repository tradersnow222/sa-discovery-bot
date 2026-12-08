---
name: adoption-monitor
description: Records whether each rollout item is in use, as in-use or not-in-use readings on the account record. Use when rollout items are on the record and you have checked how each one is going. Not for planning items, use rollout-tracker, and not for the customer review, use business-review (planned).
metadata:
  maturity: worked-example
---

# Adoption monitor

Write one reading per rollout item you actually checked.

## Use it when

- The `rollout-tracker` payload has items.
- You have looked at usage or asked the owner how an item is going.

## Not for

- Adding or changing rollout items. Use rollout-tracker.
- Writing the business review. Use business-review (planned) once readings exist.

## Inputs

- The account record with rollout items.
- A list of readings. Each has the rollout item `id`, a `state`, and a `note`.

## Steps

1. Pick the items you checked. Skip the ones you did not. A missing reading is never filled in for you.
2. Set each state to `in-use` or `not-in-use`. The code refuses any other state, such as "partly".
3. Write a note that says what you saw and where.
4. Write the readings:

   ```python
   from discovery_template.adoption import write_adoption_monitor
   record = write_adoption_monitor(record, [
       {"id": "connect-git-host", "state": "in-use", "note": "Two repos connected."},
   ])
   ```

## Output

The `adoption-monitor` payload on the record, and a short adoption note that starts with the shared artifact header.

```markdown
# Adoption note

## Readings
## Not checked
## Next skill
```

## Evidence

- A note that comes from a dashboard or a report links it.
- A note that comes from your own judgment says "(my read)".

## Watch for

- Reading an item as `in-use` because it was set up. Set up is not use.
- Readings for an id that is not a rollout item. The code refuses them.

## Next skill

business-review (planned), once there are readings to report. If items are slipping, use recovery-plan (planned).
