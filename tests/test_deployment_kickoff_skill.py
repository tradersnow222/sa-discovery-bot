import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "deployment-kickoff" / "SKILL.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(ROOT / "examples" / "harbor-pine" / "deployment-kickoff.md", SKILL) == []


def test_skill_names_the_meeting_roles_the_code_requires():
    code = (ROOT / "discovery_template" / "kickoff.py").read_text(encoding="utf-8")
    required = re.findall(r'_required_person\(meeting, "([a-z_]+)"\)', code)
    assert required == ["ai_deployment_manager", "customer_platform_lead"]
    inputs = SKILL.read_text(encoding="utf-8").split("## Inputs", 1)[1].split("## ", 1)[0]
    for role in required:
        assert f"`{role}`" in inputs
