# Checklist

The checklist proves the account record, the three made-up eval accounts, the harbor-pine quickstart, the stage refusals, and the block on an identity id that would write outside `out/`.

## Sub-features

- `schema` accepts a valid account record and rejects an invalid one.
- `fake-accounts` scores Pinetar Gate, Kilnwick Depot, and Fennel Vault at 1.0.
- `quickstart` runs the README sample command and reads `out/harbor-pine.json`.
- `refusals` rejects bad kickoff, rollout, adoption, business review, and Jira export input.
- `path-id` rejects an identity id that leaves `out/`.

## How to get to it (user POV)

- Validate an account record before a stage writes it.
- Score the three eval accounts.
- Run the quickstart on the harbor-pine sample.
- Pass a bad meeting, rollout item, adoption reading, business review, or Jira export and expect an error.
- Pass an identity id that points outside `out/` and expect a refusal.

## Driving it with pytest

Preconditions:

- Doctor has passed for this repo.
- No other checklist is writing `out/harbor-pine.json`.

- **Schema.** Run `python3 -m pytest -q tests/test_account_record.py::test_valid_account_record_is_accepted tests/test_account_record.py::test_invalid_account_record_is_rejected`. Exit code 0.
- **Fake accounts.** Run `python3 -m pytest -q tests/test_fake_accounts.py::test_fake_accounts_score_perfect`. Exit code 0. The test fails unless each account scores 1.0.
- **Quickstart.** Run `python3 -m pytest -q tests/test_discovery.py::test_quickstart_sample_flow`. Exit code 0. The command writes `out/harbor-pine.json` and the test reads it back.
- **Refusals.** Run `python3 -m pytest -q tests/test_kickoff.py::test_kickoff_requires_both_meeting_roles tests/test_rollout.py::test_rollout_requires_attendees_and_real_items tests/test_adoption.py::test_adoption_refuses_bad_input tests/test_business_review.py::test_business_review_refuses_bad_input tests/test_jira_export.py::test_export_refuses_bad_input`. Exit code 0. Each stage raises on bad input and leaves the record unchanged.
- **Path id.** Run `python3 -m pytest -q tests/test_account_record.py::test_traversal_id_is_rejected`. Exit code 0. The schema rejects the id, and `output_path` raises `ValueError`.

## Gotchas

- A schema pass alone does not prove `output_path`. Item 5 checks both.
- The quickstart test also reads the README. An em dash in the README fails that item.
- `out/harbor-pine.json` is scratch output. Delete it in cleanup. Keep the transcript.
- The proof of concept scorecard is not a checklist item. A missing scorecard is not a failure.
