# FE handoff

The Field Engineer runs the pre-sale proof of concept. The post-sale solutions architect receives the result. The FE handoff is its own stage on the record, after discovery and before kickoff, matching the schema and the lifecycle diagram. This page says what crosses the line.

## The Field Engineer owns

- The proof of concept plan and the scorecard.
- The success criteria agreed with the customer before the deal.

## What arrives at the handoff

- The scorecard result, as the Field Engineer wrote it.
- The success criteria.
- Open items, each with an owner and a date.

## The solutions architect owns

- Discovery, before the handoff.
- Receiving the handoff at its own stage, using the `fe-handoff-intake` skill.
- Everything after it: kickoff, rollout, adoption, and the business review.

## Rules

- The solutions architect never fills or edits the scorecard. No code in `discovery_template/` or `scripts/` writes the `poc-scorecard` payload, and a test checks that.
- A record with no field engineer is not a gap. The Field Engineer may have moved on.
- Material from the proof of concept is labeled "FE handoff, not SA work".
