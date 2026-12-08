# Contributing

Thanks for helping. This is a discovery template I built for post-sale solutions architect work. It is not an official tool.

## Before you start

- Read AGENTS.md for the git workflow and house style.
- Open an issue first for anything larger than a small fix.
- Keep the post-sale scope. The Field Engineer owns the pre-sale proof of concept. The solutions architect only receives it as FE handoff.

## Making a change

1. Branch from main. Never push to main.
2. Make one change plus its test or check. Aim for about 200 changed lines or fewer.
3. Run the tests with `python -m pytest -q`.
4. Open a pull request and fill in the template.
5. The repo owner merges by squash after review.

## Content rules

- Every customer, person, and domain is made up. Never paste real customer data.
- A sourced claim carries a link. Anything inferred is labeled "my read".
- Write your own words. Do not paste text from other skill libraries.
- No logos or logo-like marks.
- No Co-authored-by lines in commits or pull request bodies.

## Reporting a wrong answer

If a skill or stage gave the wrong answer, open a field report with the issue template. Describe the inputs, what you expected, and what you saw. Leave out customer data.
