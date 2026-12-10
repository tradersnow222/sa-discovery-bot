import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "successor-handoff-pack" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "successor.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "successor-handoff-pack.md"
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def open_item_tables(text):
    """Return the data rows of every table whose header has Item, Owner and Date."""
    lines = text.splitlines()
    tables = []
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells[:3] == ["Item", "Owner", "Date"]:
            rows = []
            for row in lines[i + 2 :]:
                if not row.strip().startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            tables.append(rows)
    return tables


def problems(tables):
    found = []
    for rows in tables:
        for row in rows:
            if len(row) < 3 or not row[1]:
                found.append(f"no owner: {row}")
            elif not DATE.match(row[2]):
                found.append(f"no date: {row}")
    return found


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_every_open_item_in_the_template_and_example_has_an_owner_and_a_date():
    for path in (SKILL, EXAMPLE):
        tables = open_item_tables(path.read_text(encoding="utf-8"))
        assert tables, f"no open items table in {path.name}"
        if path == EXAMPLE:
            assert all(rows for rows in tables), "the example's open items table is empty"
        assert problems(tables) == []


def test_an_open_item_without_an_owner_or_a_date_is_caught():
    header = "| Item | Owner | Date | Label |\n| --- | --- | --- | --- |\n"
    assert problems(open_item_tables(header + "| Ask the sponsor | | 2026-12-15 | (my read) |\n"))
    assert problems(open_item_tables(header + "| Ask the sponsor | Willa Brent | soon | (my read) |\n"))
    assert problems(open_item_tables(header + "| Ask the sponsor | Willa Brent | 2026-12-15 | (my read) |\n")) == []


def test_reference_cites_the_two_handoff_templates_with_a_caveat_and_they_are_registered():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "https://www.avoma.com/blog/sales-customer-success-account-handoff" in text
    assert "https://www.revspire.io/resources/templates/proof-of-concept-template" in text
    assert "not rules" in text
    cited = {u.rstrip(".,;:") for u in URL.findall(text)}
    assert cited <= register_rows(ROOT).keys()


def test_skill_keeps_the_field_engineer_scorecard_out():
    text = SKILL.read_text(encoding="utf-8")
    assert "FE handoff, not SA work" in text
    assert "fe-handoff-intake" in text
