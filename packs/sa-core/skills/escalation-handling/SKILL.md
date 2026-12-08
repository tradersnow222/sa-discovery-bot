---
name: escalation-handling
description: Handles a customer escalation with one severity, one named owner, an update cadence and three draft messages. Use when a customer's rollout is blocked, a sponsor is asking for a fix, or an issue has gone past a normal support reply. Not for a routine question, use the normal support reply or sa-orient.
metadata:
  maturity: draft
---

# Escalation handling

Run one escalation from first report to close. Facts live in `references/escalation.md` and the message drafts in `references/message-templates.md`.

## Use it when

- A rollout is blocked or a sponsor is asking for a fix.
- An issue has gone past a normal support reply.

## Not for

- A routine question. Use the normal support reply, or sa-orient to find the right skill.
- Planning to win back a slipping account. Use recovery-plan (planned).

## Inputs

- The account record and the person who raised the issue.
- What the customer sees, who is affected, and any workaround.

## Steps

1. Pick a severity from the table in the reference and say why (my read).
2. Name one owner. One person, one name. The owner does not have to join every technical call.
3. Set the update cadence from the severity, and put the next update time on the calendar.
4. Draft the first message from the investigating template. Fill in symptom, scope, workaround and next update time. Keep the draft for review. Do not send it from this skill.
5. Keep exit criteria and the owner up to date until it closes.
6. Send an update at every promised time, even when there is nothing new.
7. Draft the resolved message and record what changed for next time.

## Output

An escalation note that starts with the shared artifact header.

```markdown
# Escalation handling

## Severity and owner
## Messages
## Exit criteria
```

## Evidence

- The pattern comes from one other company's public handbook and is labeled as such.
- Severity choices and dates say "(my read)".

## Watch for

- Two owners, or none.
- Going quiet because there is nothing new.
- A message that leaves out the scope or the next update time.

## Next skill

recovery-plan (planned).
