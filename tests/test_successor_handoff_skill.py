import datetime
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


def real_date(text):
    if not DATE.match(text):
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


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
            elif not real_date(row[2]):
                found.append(f"bad date: {row}")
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


def test_an_open_item_without_an_owner_is_caught_as_a_missing_owner():
    header = "| Item | Owner | Date | Label |\n| --- | --- | --- | --- |\n"
    found = problems(open_item_tables(header + "| Ask the sponsor | | 2026-12-15 | (my read) |\n"))
    assert len(found) == 1 and found[0].startswith("no owner:")


def test_an_open_item_with_a_bad_date_is_caught_as_a_bad_date():
    header = "| Item | Owner | Date | Label |\n| --- | --- | --- | --- |\n"
    for bad in ("soon", "2027-13-45", "2026-02-30", "26-12-15"):
        found = problems(open_item_tables(header + f"| Ask the sponsor | Willa Brent | {bad} | (my read) |\n"))
        assert len(found) == 1 and found[0].startswith("bad date:"), bad
    assert problems(open_item_tables(header + "| Ask the sponsor | Willa Brent | 2026-12-15 | (my read) |\n")) == []


def test_real_date_accepts_real_dates_and_rejects_impossible_ones():
    assert real_date("2026-12-15") and real_date("2028-02-29")
    assert not real_date("2027-13-45") and not real_date("2027-02-29")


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


def steps():
    return SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]


def test_step_three_sends_an_incomplete_open_item_back_and_is_my_read():
    line = next(l for l in steps().splitlines() if l.startswith("3. "))
    assert "An item with no owner or no date goes back to its owner before the pack is handed over" in line
    assert line.rstrip().endswith("(my read).")


def test_step_seven_hands_over_in_a_live_walk_through_and_notes_the_date_my_read():
    line = next(l for l in steps().splitlines() if l.startswith("7. "))
    assert "live walk-through" in line and "date it was accepted" in line
    assert line.rstrip().endswith("(my read).")
