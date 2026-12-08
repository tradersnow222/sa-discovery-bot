---
name: sa-orient
description: Opens or resumes a post-sale account record, names its current stage, and points to the next skill. Use when you start work on an account or come back to one after a break. Not for running a stage itself, use the skill it routes you to.
metadata:
  maturity: draft
---

# SA orient

Start here for any account. This skill reads the record and tells you where you are. It writes nothing.

## Use it when

- You pick up a new post-sale account.
- You return to an account and need to know what is done and what is next.

## Not for

- Doing the stage work. Each stage has its own skill.
- Pre-sale proof of concept work. That belongs to the Field Engineer.

## Inputs

- The account record JSON, for example `samples/harbor-pine.json` or a file in `out/`.

## Steps

1. Open the record. If there is none, copy a sample and set `identity`, `owners.solutions_architect`, and `stage`.
2. Read `stage`. Look it up in the routing table below.
3. List what the record already holds: claims, gaps, and which stage payloads are filled.
4. Name the owners on the record. A missing field engineer is not a gap.
5. Point to the next skill and say why.

| Stage on the record | Next skill | Note |
| --- | --- | --- |
| `discovery` | account-discovery | Prep the call, capture notes, list gaps. |
| `poc-scorecard` | fe-handoff-intake | FE handoff, not SA work. Receive it and move on to kickoff. |
| `kickoff-brief` | deployment-kickoff | Write the kickoff from the record and the meeting. |
| `rollout-tracker` | rollout-tracker | Owners must be kickoff attendees. |
| `adoption-monitor` | adoption-monitor | Readings are in-use or not-in-use only. |
| `business-review` | business-review | Needs adoption readings first. |

## Output

A short orientation note that starts with the shared artifact header.

```markdown
# Orientation

## Where the account is
## What the record holds
## Next skill
```

## Evidence

Follow `packs/_shared/evidence-labels.md`. Facts read from the record cite the record. Anything you infer says "(my read)".

## Watch for

- A stage that does not match the payloads. Trust the payloads and flag the mismatch.
- Open gaps from discovery. Carry them forward. Do not close them here.

## Next skill

The one the routing table names for the current stage.
