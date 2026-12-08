---
name: security-questionnaire-response
description: Maps each question in a customer's security questionnaire to a published source, or marks it an open gap, without inventing an answer. Use when a security team sends a questionnaire about the product or asks whether a control exists. Not for deciding the controls, use agent-governance-plan or privacy-and-data-review (planned).
metadata:
  maturity: draft
---

# Security questionnaire response

Give the security team a table where every row points at a source or says "open gap". Method notes live in `references/questionnaires.md`.

## Use it when

- A security team sends a questionnaire, a spreadsheet, or a list of questions.
- A reviewer asks "do you support X" and the answer needs evidence.

## Not for

- Choosing the customer's own controls. Use agent-governance-plan.
- Anything that is the customer's own policy or contract. Those answers belong to them.

## Inputs

- The questionnaire, as the customer sent it.
- The account record and the security contact.
- The sources you may cite: the Trust Center, the Data Processing Agreement, and the product pages in the other skills' references.

## Steps

1. List every question with its number as the customer wrote it.
2. For each one, find a published page, the Trust Center, or the Data Processing Addendum that answers it. Link it.
3. Check the Trust Center (`trust.cursor.com`) and the Data Processing Addendum (`cursor.com/terms/dpa`) before you mark any question an open gap. Certifications, audit reports and subprocessors are listed there.
4. Never fill an answer the sources do not give. If nothing answers it, write "open gap" and name who could close it.
5. Treat a loose phrase such as "zero retention" as an open gap until a source states the exact scope (my read).
6. Never claim a certification or audit the sources do not name. Say "open gap" instead.
7. Mark questions about the customer's own policies as theirs to answer.
8. Send the table to the security contact as a draft. Do not send it to the customer from this skill.

## Output

A response table that starts with the shared artifact header.

```markdown
# Security questionnaire response

## Answered from sources
## Open gaps
## Questions for the customer
```

## Evidence

- Every answered row links its source. An open gap says "open gap (my read)" in the last cell.
- General method comes from a vendor marketing page and is labeled as such.

## Watch for

- A confident answer with no link.
- "Zero retention" without its scope.
- Copying an old answer after the product page changed.

## Next skill

escalation-handling (planned), if a gap blocks the rollout.
