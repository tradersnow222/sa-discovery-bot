from pathlib import Path

from scripts.check_examples import check_all

ROOT = Path(__file__).resolve().parents[1]
SKILL = """---
name: sample-brief
---

## Output

```markdown
## Summary
## Open items
```

## Next skill

None.
"""


def make_repo(tmp_path, example):
    skill = tmp_path / "packs" / "pack" / "skills" / "sample-brief" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text(SKILL, encoding="utf-8")
    path = tmp_path / "examples" / "harbor-pine" / "sample-brief.md"
    path.parent.mkdir(parents=True)
    path.write_text(example, encoding="utf-8")
    return tmp_path


GOOD = """# Sample brief

## Summary

- SSO is live [guide](https://example.com/sso).
- SCIM can wait a month (my read)

## Open items

- Pick the pilot repos (my read)
"""


def test_good_example_passes(tmp_path):
    assert check_all(make_repo(tmp_path, GOOD)) == []


def test_unlabeled_claim_fails(tmp_path):
    bad = GOOD.replace("- SCIM can wait a month (my read)", "- SCIM can wait a month")
    problems = check_all(make_repo(tmp_path, bad))
    assert len(problems) == 1 and "line 6: claim has no link" in problems[0]


def test_wrong_headings_fail(tmp_path):
    problems = check_all(make_repo(tmp_path, GOOD.replace("## Open items", "## Next steps")))
    assert len(problems) == 1 and "do not match" in problems[0]


def test_example_without_a_skill_fails(tmp_path):
    root = make_repo(tmp_path, GOOD)
    (root / "examples" / "harbor-pine" / "stray.md").write_text(GOOD, encoding="utf-8")
    assert any("no skill named 'stray'" in p for p in check_all(root))


def test_repo_examples_pass():
    assert check_all(ROOT) == []


TABLE = GOOD.replace("## Open items", "| KPI | Evidence |\n| --- | --- |\n| Repos connected | [log](https://example.com/log) |\n| Weekly users | estimate |\n\n## Open items")


def test_table_row_without_label_fails(tmp_path):
    problems = check_all(make_repo(tmp_path, TABLE))
    assert len(problems) == 1 and "line 11: table row has no link" in problems[0]


def test_labeled_table_rows_pass(tmp_path):
    assert check_all(make_repo(tmp_path, TABLE.replace("| estimate |", "| estimate (my read) |"))) == []
