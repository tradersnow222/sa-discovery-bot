import re
from pathlib import Path

from scripts.check_examples import CLAIM_END, check_example
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "business-review" / "SKILL.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "business-review.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_has_three_to_five_kpis_each_with_evidence():
    kpis = EXAMPLE.read_text(encoding="utf-8").split("## KPIs", 1)[1].split("## ", 1)[0]
    rows = [line for line in kpis.splitlines() if line.startswith("| ") and not line.startswith(("| KPI", "| ---"))]
    assert 3 <= len(rows) <= 5
    for row in rows:
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        assert len(cells) == 5 and all(cells)
        assert CLAIM_END.search(cells[4]), row


def test_skill_refuses_without_readings_like_the_code():
    code = (ROOT / "discovery_template" / "business_review.py").read_text(encoding="utf-8")
    assert "business review needs adoption readings on the record" in code
    assert re.search(r"With none, stop\. The code refuses", SKILL.read_text(encoding="utf-8"))


def test_next_skill_names_recovery_plan_and_expansion_plan_as_skills_on_main():
    next_skill = SKILL.read_text(encoding="utf-8").split("## Next skill", 1)[1]
    assert "recovery-plan" in next_skill and "expansion-plan (planned)" not in next_skill and "expansion-plan if" in next_skill
    assert "come later" not in next_skill
    assert (ROOT / "packs" / "sa-core" / "skills" / "recovery-plan").is_dir()
    assert (ROOT / "packs" / "sa-core" / "skills" / "expansion-plan").is_dir()


def test_step_two_is_my_read_with_no_link():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    line = next(l for l in steps.splitlines() if l.startswith("2. "))
    assert line.rstrip().endswith("(my read).")
    assert "http" not in line and "](" not in line
