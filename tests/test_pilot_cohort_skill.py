import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-rollout" / "skills" / "pilot-cohort-design" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "pilot.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "pilot-cohort-design.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_has_a_stop_condition_and_a_dated_review():
    stop = EXAMPLE.read_text(encoding="utf-8").split("## Stop condition", 1)[1]
    assert re.search(r"\bStop the pilot if\b", stop)
    criteria = EXAMPLE.read_text(encoding="utf-8").split("## Exit criteria", 1)[1].split("\n## ", 1)[0]
    assert re.search(r"The review is on \d{4}-\d{2}-\d{2}", criteria)


def test_skill_writes_criteria_before_the_pilot_starts():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "before anyone starts" in steps
    assert steps.index("exit criteria") < steps.index("stop condition")


def test_pointers_name_existing_skills_plainly_and_every_reference_link_is_registered():
    text = SKILL.read_text(encoding="utf-8")
    assert "enablement-workshop (planned)" not in text and "adoption-monitor (planned)" not in text and "on main" not in text
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()
