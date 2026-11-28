# Discovery template

A shared account record for a customer deployment, plus empty stage folders for later work.

Later modules read and write one account record. This repository defines that record and the stage folders. It does not collect answers, score a proof of concept, or track a rollout.

## Run the tests

```bash
python3 -m pip install -e ".[dev]"
python3 -m pytest
```

## Roadmap

1. Shared account record. This is the current phase.
2. Discovery.
3. POC scorecard. Field engineer handoff.
4. Kickoff brief.
5. Rollout tracker.
6. Adoption monitor.
7. Business review.
