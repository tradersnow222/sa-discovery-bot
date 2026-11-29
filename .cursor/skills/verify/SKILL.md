---
name: verify
description: "Drive the discovery template from the repository root and prove the account record, the three fake accounts, the quickstart sample, stage refusals, and the identity id path check. Use when a change touches those paths."
---

# Verify the discovery template

The surface is a Python library and one short command, `python3 -m discovery_template`. There is no server, no port, and no login. Two runs do not share a process. They can both write `out/harbor-pine.json`, so run one checklist at a time.

The covered code is the account record schema, the fake-account score, the quickstart sample, the refusal paths in kickoff, rollout, adoption, business review, and Jira export, and `output_path` in `discovery_template/__main__.py`. The proof of concept scorecard is field engineer handoff input and is out of this check.

## Launch

From the repository root, with the repo on `PYTHONPATH` (pytest already sets this; a plain Python check needs it too):

```bash
PYTHONPATH=. python3 -c "import discovery_template; print('ready')"
```

Ready means stdout is `ready` and the exit code is 0. There is no migration and no extra seed. The samples already in the repo are the data. There is nothing to keep running. Teardown is in Cleanup.

## Doctor

Run this before the checklist, and again after any failed check:

```bash
PYTHONPATH=. python3 -c "import discovery_template, jsonschema, pytest; print(discovery_template.__file__)"
```

Worth driving when the exit code is 0 and the printed path is `discovery_template/__init__.py` inside this repo. If it is not, stop. Do not start a second drive.

## Drive

The harness is pytest. The feature recipe is `features/checklist.md`. Run this once from the repository root:

```bash
python3 -m pytest -q tests/test_account_record.py::test_valid_account_record_is_accepted tests/test_account_record.py::test_invalid_account_record_is_rejected
python3 -m pytest -q tests/test_fake_accounts.py::test_fake_accounts_score_perfect
python3 -m pytest -q tests/test_discovery.py::test_quickstart_sample_flow
python3 -m pytest -q tests/test_kickoff.py::test_kickoff_requires_both_meeting_roles tests/test_rollout.py::test_rollout_requires_attendees_and_real_items tests/test_adoption.py::test_adoption_refuses_bad_input tests/test_business_review.py::test_business_review_refuses_bad_input tests/test_jira_export.py::test_export_refuses_bad_input
python3 -m pytest -q tests/test_account_record.py::test_traversal_id_is_rejected
```

Those five commands are the checklist, in order:

1. The account-record schema validates.
2. All three fake accounts in `evals/` score 1.0.
3. The README quickstart sample runs.
4. Kickoff, rollout, adoption monitor, business review, and Jira export each refuse bad input.
5. `identity.id` path traversal is blocked.

Stop on the first non-zero exit. A pass is five exit codes of 0.

## Evidence

Save the checklist stdout and stderr, and each exit code. The proof is that transcript, not a reread of the source. The quickstart command writes `out/harbor-pine.json`. That file is a side effect. The test reads it back. Do not mock the stages. Do not call a private setter. There is no network call in this checklist. Cleanup must not delete the transcript.

## Cleanup

No process is left running. After a quickstart drive, delete only the sample output this run wrote:

```bash
rm -f out/harbor-pine.json
```

Do not delete the checklist transcript.

## Helpers

None. The commands above are the whole harness.

## Coverage record

Last confirmed against `6920379ab013deb5b9a28fd934d7ca4601ccf696`. That tree is the covered code. This skill does not change those functions. Move the confirmed commit forward only after you rerun this checklist and it still describes the code.

| Check | Code | Result |
| --- | --- | --- |
| Schema validates | `discovery_template/__init__.py` `validate_account_record` | pass |
| Fake accounts score 1.0 | `tests/test_fake_accounts.py` `score_case` | pass |
| Quickstart sample runs | `tests/test_discovery.py` `test_quickstart_sample_flow` | pass |
| Stages refuse bad input | `discovery_template/kickoff.py`, `rollout.py`, `adoption.py`, `business_review.py`, `jira_export.py` | pass |
| Path traversal blocked | `discovery_template/__main__.py` `output_path` | pass |

Scratch break, then reverted. The guard `if not out.is_relative_to(out_dir)` was removed from `output_path`. Checklist item 5 failed because `output_path("../../.config/foo")` no longer raised `ValueError`. The guard was restored. The break is not in this commit. Failure excerpt:

```
E       Failed: DID NOT RAISE ValueError

tests/test_account_record.py:56: Failed
1 failed in 0.06s
```

After a later change to the files in this table, the record is stale until the checklist is run again.

When the covered code changes, use maintain-verification-skill to bring this skill back in line.
