from pathlib import Path

from discovery_template import rollout
from scripts.check_examples import check_example
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "rollout-tracker" / "SKILL.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(ROOT / "examples" / "harbor-pine" / "rollout-tracker.md", SKILL) == []


def test_owner_rule_matches_the_code():
    code = (ROOT / "discovery_template" / "rollout.py").read_text(encoding="utf-8")
    rule = "rollout item owner must be a kickoff attendee"
    assert rule in code
    text = SKILL.read_text(encoding="utf-8")
    assert rule in text.lower()
    for attendee in rollout._ATTENDEES:
        assert f"`{attendee}`" in text
