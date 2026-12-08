---
name: objection-handling
description: Answers a customer's post-sale objection with a sourced response, or labels the answer "my read" when no source exists. Use when a sponsor or admin pushes back after the sale on security, data, cost, safety, network or proof of value. Not for a formal security questionnaire, use security-questionnaire-response.
metadata:
  maturity: draft
---

# Objection handling

Turn one objection into one honest response. Facts live in `references/objections.md`.

## Use it when

- A sponsor, admin or security lead pushes back after the sale.
- The same objection comes up twice in one account.

## Not for

- A formal security questionnaire. Use security-questionnaire-response.
- A live incident. Use escalation-handling (planned).

## Inputs

- The objection in the speaker's own words, and who said it.
- The account record and the discovery gaps.

## Steps

1. Write the objection in the speaker's words, with their name and the date.
2. Say what is behind it in one line, as a guess (my read). Ask them to correct it.
3. Find the matching row in the reference. If one exists, answer from it and link it.
4. If no row exists, answer from a docs page you have read, or say so and label it "(my read)". Never invent a feature or a number.
5. Check the plan tier before promising a control. Several need Enterprise, see the row "Several controls need Enterprise" in [the reference](references/objections.md).
6. Offer the next concrete step with an owner and a date. Hand deep topics to the matching skill.
7. Log the objection. If it repeats, tell the account team (my read).

## Output

An objection log that starts with the shared artifact header.

```markdown
# Objection handling

## Objection log
## Responses
## Follow-ups
```

## Evidence

- A response either links the page it stands on or says "(my read)".
- The method comes from no public source and says so.

## Watch for

- A confident answer with no link.
- Promising a control the customer's plan does not include.
- Arguing with the objection before you know what is behind it.

## Next skill

escalation-handling (planned).
