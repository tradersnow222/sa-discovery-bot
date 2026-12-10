import re
from pathlib import Path

from discovery_template import adoption
from scripts.check_examples import check_example
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "adoption-monitor" / "SKILL.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(ROOT / "examples" / "harbor-pine" / "adoption-monitor.md", SKILL) == []


def test_allowed_states_match_the_code():
    lines = SKILL.read_text(encoding="utf-8").splitlines()
    state_line = next(line for line in lines if line.startswith("2. Set each state"))
    named = set(re.findall(r"`([a-z-]+)`", state_line))
    assert named == adoption._STATES


def test_missing_reading_is_never_filled_in_and_next_skills_exist():
    text = SKILL.read_text(encoding="utf-8")
    assert "A missing reading is never filled in for you." in text
    assert "business-review (planned)" not in text and "recovery-plan (planned)" not in text
    next_skill = text.split("## Next skill", 2)[-1]
    assert "business-review" in next_skill
    assert (ROOT / "packs" / "sa-core" / "skills" / "business-review").is_dir()
