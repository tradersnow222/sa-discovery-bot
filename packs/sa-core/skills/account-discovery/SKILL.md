---
name: account-discovery
description: Preps a post-sale discovery call, captures the notes onto the account record with evidence labels, and lists what is still open as gaps. Use when the record stage is discovery. Not for the proof of concept scorecard, use fe-handoff-intake, and not for the kickoff, use deployment-kickoff.
metadata:
  maturity: worked-example
---

# Account discovery

Run the fixed discovery checklist against the account record. The questions and their links live in `references/questions.md`.

## Use it when

- The record stage is `discovery`.
- You have a call coming up, or notes from one to capture.

## Not for

- The proof of concept scorecard. It is FE handoff, not SA work. Use fe-handoff-intake.
- Writing the kickoff. Use deployment-kickoff once discovery is captured.

## Inputs

- The account record, such as `samples/harbor-pine.json`.
- Call notes as a JSON list. Each note has `question_id`, `statement`, and `source_label`.

## Steps

1. Read the questions in `references/questions.md` in order. SSO comes before SCIM, and SCIM before organizations and groups.
2. Before the call, write the pre-call brief. It lists every question with its link.
3. On the call, ask each question. Write down what the customer said, not what you expect.
4. After the call, capture the notes:

   ```bash
   python -m discovery_template samples/harbor-pine.json samples/harbor-pine-notes.json
   ```

5. Read the gaps in `out/<account-id>.json`. Each question with no note is a gap.

## Output

The updated record in `out/`, and a short discovery summary that starts with the shared artifact header.

```markdown
# Discovery summary

## Captured
## Gaps
## Next skill
```

## Evidence

- A note labeled with its source, such as `discovery-call`, is a sourced claim. The record stores the question's guide link with it.
- A note labeled "my read" stays an inference and gets no link.

## Watch for

- Never fill an answer the customer did not give. Leave it as a gap.
- A missing field engineer is not a gap.
- Product details drift. Check the links in `references/questions.md` before the call.

## Next skill

deployment-kickoff, once the call is captured and the gaps are listed.
