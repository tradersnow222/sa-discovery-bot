# FE handoff

The Field Engineer runs the pre-sale proof of concept. The post-sale solutions architect reads the result as an input during discovery. Discovery stays the first stage on the record, then the FE handoff, then kickoff, matching the schema and the lifecycle diagram. This page says what crosses the line.

## The Field Engineer owns

- The proof of concept plan and the scorecard.
- The success criteria agreed with the customer before the deal.

## What arrives at the handoff

- The scorecard result, as the Field Engineer wrote it.
- The success criteria.
- Open items, each with an owner and a date.

## The solutions architect owns

- Discovery, which comes first.
- Reading the handoff during discovery, using the `fe-handoff-intake` skill.
- Everything after it: kickoff, rollout, adoption, and the business review.

## Rules

- The solutions architect never fills or edits the scorecard. The `poc-scorecard` payload on the record is read only for post-sale work.
- A record with no field engineer is not a gap. The Field Engineer may have moved on.
- Material from the proof of concept is labeled "FE handoff, not SA work".
