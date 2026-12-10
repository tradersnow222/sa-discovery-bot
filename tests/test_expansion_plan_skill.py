from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "expansion-plan" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "expansion.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "expansion-plan.md"
REVIEW = ROOT / "examples" / "harbor-pine" / "business-review.md"


def section(name):
    return EXAMPLE.read_text(encoding="utf-8").split(f"## {name}", 1)[1].split("\n## ", 1)[0]


def steps():
    return SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_builds_on_a_business_review_result_that_exists():
    where = section("Where next")
    assert "business review" in where and "2 against a target of 4" in where
    kpi = next(l for l in REVIEW.read_text(encoding="utf-8").splitlines() if l.startswith("| Repos connected"))
    cells = [c.strip() for c in kpi.strip("|").split("|")]
    assert cells[2] == "4" and cells[3] == "2"
    assert "`connect-git-host`" in kpi


def test_example_has_one_sponsor_who_still_needs_asking_and_one_next_group():
    sponsor = section("Sponsor")
    assert sponsor.count(" sponsors the move") == 1
    assert "has not yet been asked" in sponsor
    assert section("Where next").count("The next group is") == 1


def test_skill_stops_on_a_not_in_use_reading_and_never_quotes_a_price():
    text = steps()
    assert "reads not-in-use, stop and use recovery-plan" in text
    assert "do not quote a price" in text


def test_example_sets_a_dated_gate_for_a_new_reading():
    nxt = section("Next steps")
    assert "new adoption reading" in nxt and "by 2027-01-05" in nxt


def test_no_planned_label_names_expansion_plan_and_references_are_registered():
    for path in (ROOT / "packs").rglob("*.md"):
        assert "expansion-plan (planned)" not in path.read_text(encoding="utf-8"), path
    recovery = (ROOT / "packs" / "sa-core" / "skills" / "recovery-plan" / "SKILL.md").read_text(encoding="utf-8")
    review = (ROOT / "packs" / "sa-core" / "skills" / "business-review" / "SKILL.md").read_text(encoding="utf-8")
    assert "Use expansion-plan." in recovery and "expansion-plan, once" in recovery
    assert "expansion-plan if they are strong" in review
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()
