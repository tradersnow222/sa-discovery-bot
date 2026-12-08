import re
from pathlib import Path

from discovery_template.questions import QUESTIONS_BY_ID
from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "privacy-and-data-review" / "SKILL.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "privacy-and-data-review.md"
DECISION_IDS = ["privacy-mode", "cloud-agent-storage", "model-retention"]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_three_decision_points_mirror_the_question_ids_in_order():
    assert all(i in QUESTIONS_BY_ID for i in DECISION_IDS)
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    positions = [steps.index(f"Decision `{i}`") for i in DECISION_IDS]
    assert positions == sorted(positions)
    assert steps.count("Decision `") == 3


def test_example_records_each_decision_id():
    text = EXAMPLE.read_text(encoding="utf-8")
    assert all(f"`{i}`" in text for i in DECISION_IDS)


def test_reference_has_a_date_and_every_link_is_registered():
    text = (SKILL.parent / "references" / "privacy.md").read_text(encoding="utf-8")
    assert "Last checked: 2026-12-08" in text
    cited = {u.rstrip(".,;:") for u in URL.findall(text)}
    assert cited and cited <= register_rows(ROOT).keys()


def test_residency_facts_are_in_the_reference_and_the_skill():
    reference = (SKILL.parent / "references" / "privacy.md").read_text(encoding="utf-8")
    assert "10% uplift on model pricing for eligible models" in reference
    assert "not supported for bring-your-own-key" in reference
    assert "10% uplift" in SKILL.read_text(encoding="utf-8")


def test_example_has_one_approver_and_a_date_on_every_decision():
    section = EXAMPLE.read_text(encoding="utf-8").split("## Who approved what", 1)[1].split("## ", 1)[0]
    lines = [line for line in section.splitlines() if line.startswith("- ")]
    assert len(lines) == 3
    assert all(re.search(r"\d{4}-\d{2}-\d{2}", line) and "Idris Pell" in line for line in lines)
