# Discovery template

Fork this repository and run it on your own machine to prep discovery, capture notes into the account record, and hand off to later stages. It needs Python 3.11 or newer, plus the dependencies in pyproject.toml.

The sample accounts are made-up companies with made-up people. They live in samples/.

## Skills

The stage steps are loadable skills. The [skill catalog](docs/catalog.md) lists each skill with its pack, stage and maturity. Each folder under `modules/` has a README that links its skill, or says the skill is planned.

## Quickstart

Python 3.11 or newer, from the repository root.

### Environment variables

| Variable | When |
| --- | --- |
| none | No environment variables are needed for the sample walk. |

### Set your team

Edit samples/harbor-pine.json, or a copy of it, before the walk.

- identity.id
- identity.name
- owners.solutions_architect
- owners.field_engineer, omit this field when no field engineer remains
- stage

### One account, using the harbor-pine sample

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
python -m discovery_template samples/harbor-pine.json samples/harbor-pine-notes.json
```

The written account record lands in out/harbor-pine.json.

## How discovery works

The flow asks a fixed checklist, in this order: trust center review, SSO, then SCIM, then organizations, teams, and groups, git host connection, MDM with AllowedTeamIDs, usage alerts, Privacy Mode, cloud agent code storage, model data-retention approvals, and measurement through the analytics dashboard and the AI code tracking API. Each sourced question keeps its guide link.

Notes you pass in set the claim source label, which is where the words came from. When the note is not labeled "my read", the claim also stores the question's guide link. Lines the flow adds itself, including the field engineer handoff rule, use the label "my read" and do not carry a guide link.

It never invents a customer answer, never treats a missing field engineer as a gap, and never fills the proof of concept scorecard. That scorecard is field engineer handoff input, not work owned by the post-sale solutions architect. After notes are captured, every checklist item still open is written onto the record as a gap.

## Kickoff brief

The kickoff brief reads the account record and writes the post-sale deployment kickoff onto it. The solutions architect comes from the record. The AI deployment manager and the customer platform lead come from the meeting. Sourced claims stay sourced. Claims labeled "my read" stay labeled "my read". Open discovery gaps are listed and left open. The proof of concept scorecard is not copied and is not owned here.

## Rollout tracker

The rollout tracker reads the account record and writes rollout items onto it. Each item has an id, a title, and an owner. The owner must be a kickoff attendee: the solutions architect, the AI deployment manager, or the customer platform lead. Items start open. The proof of concept scorecard is left alone. The adoption monitor is not started.

## Adoption monitor

The adoption monitor reads rollout items on the account record and writes the readings you pass in. Each reading needs the rollout item id, a state of in-use or not-in-use, and a note. Any other state is refused. A missing reading is not filled in. Rollout items are left as they are. The proof of concept scorecard is left alone. The business review is not started.

## Business review

The business review reads adoption readings already on the account record and writes them with the summary you pass in. It refuses to run when there are no adoption readings. Other stages are left as they are.

## Jira export

The Jira export reads rollout items already on the account record and returns plain issues. Each issue has a summary, an issue type, and a description. It does not call the network, and it does not change the record. It refuses to run when there are no rollout items.

Later, and not in this version:

- The proof of concept scorecard. It stays field engineer handoff input and is not part of this build.

## License

MIT. See [LICENSE](LICENSE).
