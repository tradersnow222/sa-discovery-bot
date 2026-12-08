# Notes for agents and contributors

This repo is a discovery template I built for post-sale solutions architect work. It is not an official tool. See NOTICE.md.

## Git workflow

- Work on a branch and open a pull request. Never push to main.
- Pull requests are merged by squash only. The repo owner approves each merge.
- Never force-push a shared branch.
- Commit messages and pull request bodies carry no Co-authored-by lines. Remove any that a tool adds.
- Keep each pull request to one change plus its test or check, about 200 changed lines at most.
- Title pull requests with a plain sentence, such as "Write the business review".

## Checks to run before a pull request

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
python -m pytest -q
```

Maintainers also run local checks for copied text and private names. Those checks stay outside the repo.

## Scope

- The solutions architect work here is post-sale.
- The Field Engineer owns the pre-sale proof of concept. Proof of concept material is labeled "FE handoff, not SA work". The solutions architect only receives it.
- Customers, people, and domains in samples and examples are made up.

## House style

- Short, complete sentences.
- No em dashes in docs the repo ships.
- A sourced claim carries a link. Anything inferred is labeled "my read".
- No logos or logo-like marks.
- No test counts or numeric badges in the README.
