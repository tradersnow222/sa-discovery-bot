# Discovery template verification map

Read this index, then use the checklist recipe. One checklist at a time. There is no server to share.

## Baseline preconditions

- Repository root is the working directory.
- `PYTHONPATH=.` can import `discovery_template`.
- Doctor prints `discovery_template/__init__.py` inside this repo.
- Samples under `samples/` and `evals/` are the only accounts. They are made up.

## Driving conventions

- Start from the baseline. Do not reuse a previous `out/harbor-pine.json`.
- Treat every pytest node id as literal.
- Capture stdout, stderr, and the exit code.
- Do not delete the transcript during cleanup.

## Proof and skip reporting

- A pass is exit code 0 on each checklist command.
- A failure is a non-zero exit. Report the node id and the assertion.
- Do not mark a skipped command as verified by a different test.

## Features

- [Checklist](checklist.md) covers schema validation, the three fake accounts, the quickstart sample, stage refusals, and the identity id path check.
