---
name: privacy-and-data-review
description: Reviews a customer's three privacy decisions, which are Privacy Mode enforcement, whether to allow cloud agent code storage, and approval of models that keep provider-side data. Use when discovery shows any of those questions open. Not for security questionnaires, use security-questionnaire-response (planned), and not for device policy, use device-policy-plan (planned).
metadata:
  maturity: draft
---

# Privacy and data review

Walk the customer through three decisions and record each one. Product facts live in `references/privacy.md`.

## Use it when

- The `privacy-mode`, `cloud-agent-storage`, or `model-retention` discovery question is open.
- A security team asks where code and prompts go.

## Not for

- Answering a vendor security questionnaire. Use security-questionnaire-response (planned).
- Device management policy. Use device-policy-plan (planned).

## Inputs

- The account record after discovery.
- The customer's code storage policy, in the customer's words.
- The name of the person who can approve a model retention policy.

## Steps

1. Decision `privacy-mode`: is Privacy Mode on for the team, and enforced so members cannot turn it off? Record the answer. It is on by default for enterprise teams.
2. Decision `cloud-agent-storage`: will the customer use cloud agents? They are the one feature that stores code. If policy forbids storing code, record that they stay off.
3. Decision `model-retention`: does the customer approve models that keep data with the provider? Requests to those models fail until an admin approves from the dashboard. The approval covers the whole team.
4. Ask whether anyone uses their own API keys. Zero data retention does not cover those requests.
5. Note data residency only if the customer asks. It is US-only and set up by the account team. It adds a 10% uplift on pricing for eligible models, is not supported with bring-your-own-key, and sign-in routes through the vendor identity provider regardless of region.
6. Write each decision with who decided it and when. One named person approves all three, so no decision floats between people.

## Output

A review note that starts with the shared artifact header.

```markdown
# Privacy and data review

## Decisions
## Who approved what
## Open items
```

## Evidence

- Product facts link the page in `references/privacy.md`.
- The customer's answers are quoted from the call or the document that holds them.
- Your reading of their policy says "(my read)".

## Watch for

- Treating a missing answer as a yes. Leave it open.
- A model that fails for everyone because retention was never approved.
- Personal accounts on company devices. Point to device-policy-plan (planned).

## Next skill

device-policy-plan (planned), or security-questionnaire-response (planned) if a review is waiting.
