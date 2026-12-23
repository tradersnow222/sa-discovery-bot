# SA Discovery Bot

SA Discovery Bot is an open toolkit that helps solutions architects and deployment teams scope a customer problem and carry an account from discovery through rollout.

## Sample walkthrough

This is a made-up sample. Harbor Pine Supply is an invented company. Willa Brent, Nim Quorley, and Idris Pell are invented people. The answers below are sample dialogue from that made-up account.

The walkthrough shows how a customer problem is scoped before anything is built. The same four beats start [account-discovery](packs/sa-core/skills/account-discovery/SKILL.md).

### Questions first

Ask before proposing a tool or a build.

- Who starts it?
- What does done look like?
- What goes wrong today?
- Who says yes?
- What number proves it is better?

Made-up answers: Willa Brent starts the weekly order review. Done means the review pack is on the table when the meeting starts. Today the pack is often late, because Nim Quorley rebuilds it by hand. Idris Pell says yes to a change. The number that would prove it is better is the hours spent building the pack.

### Playback

Restate the customer problem in one sentence and confirm it before any solution.

Made-up playback: "Harbor Pine Supply rebuilds the weekly order review pack by hand, so the pack is often late when Willa Brent starts the meeting."

Willa Brent confirms that sentence. No tool and no build is named.

### Process map

A short map of how the work happens today, and where it breaks.

```
Nim Quorley pulls the order exports
  -> Nim Quorley rebuilds the pack by hand
  -> the pack is often late (this is the break)
  -> Willa Brent starts the weekly review
```

### A success number

One measurable outcome that would prove the work is better.

Made-up success number: Nim Quorley spends 1 hour or less building the weekly review pack, down from 4 hours today.

**Executive summary.** SA Discovery Bot is an open toolkit for solutions architects and deployment teams: the people who take a customer from the signed deal through rollout, adoption and the business review. It gives them a ready-made set of skills, one per stage, for discovery prep, kickoff, rollout notes, adoption checks and executive business reviews. A small Python package writes each stage onto a single account record that is checked against a schema. It is for solutions architects and the teams that support them, and anyone can run it on the made-up sample accounts in `samples/` without an agent.

It is an independent project. See [NOTICE.md](NOTICE.md).

The sample accounts are made-up companies with made-up people. They live in `samples/`.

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

The written account record lands in out/harbor-pine.json. To walk one account through every stage, see [USAGE.md](USAGE.md).

## Packs

| Pack | What it covers |
| --- | --- |
| [sa-core](packs/sa-core/skills) | The stage spine: discovery, kickoff, rollout, adoption and the business review, plus escalation, recovery, expansion, field feedback and the successor handoff. |
| [sa-identity-privacy](packs/sa-identity-privacy/skills) | Identity, privacy, network, devices, audit and security questionnaires. |
| [sa-rollout](packs/sa-rollout/skills) | Rollout depth: pilot cohorts, enablement, git host readiness, rules, spend controls and measuring AI coding use. |
| [shared notes](packs/_shared) | The artifact header, evidence labels, made-up names and deployment scope that the skills point to. |

The [skill catalog](docs/catalog.md) lists every skill with its pack, stage and maturity. Each folder under `modules/` has a README that links its skill, or says the skill is planned.

## How it works

Each skill is a folder with a `SKILL.md`. It says when to use it, what it is not for, the inputs, the steps, and an output template. Product facts live in a `references/` file with a link and a last-checked date. A worked example under `examples/` shows a finished artifact for a made-up account.

In the example artifacts under `examples/`, every bullet and table row is labeled. A sourced claim links its source. An inference says "(my read)".

The Python code in `discovery_template/` writes the stages onto the account record: discovery, kickoff brief, rollout tracker, adoption monitor and business review. The record is checked against a schema. Later skills write markdown artifacts and do not add record stages.

`discovery_template/jira_export.py` turns rollout items on the record into plain issues. It does not call the network.

The Python code never invents a customer answer, never treats a missing field engineer as a gap, and never fills the proof of concept scorecard. That scorecard is field engineer handoff input, not work owned by solutions architects and deployment teams.

## Limits

- The skills are drafts or worked examples. None is field-tested.
- The account record has six stages. Skills outside them write markdown artifacts.
- Loading the skills as project skills in an editor has not been tried. See [docs/integrations.md](docs/integrations.md).
- The proof of concept scorecard stays field engineer handoff input and is not part of this build.

## FAQ

**Where do I start on an account?** Open [sa-orient](packs/sa-core/skills/sa-orient/SKILL.md). It reads the record, names the stage and points to the next skill.

**Do I need an agent?** No. Open a skill's `SKILL.md`, follow its steps and fill in its output template.

**Are the customers real?** No. Every customer and person in samples and examples is made up.

**Who owns the proof of concept?** The field engineer. The solutions architect only receives it, labeled "FE handoff, not SA work".

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow and content rules.

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

MIT. See [LICENSE](LICENSE).
