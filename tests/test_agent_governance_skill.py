import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "agent-governance-plan" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "governance.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "agent-governance-plan.md"
RULE_AS_CONTROL = re.compile(r"\brules?\b[^.\n]{0,40}\b(enforces?|blocks?|prevents?|stops?)\b", re.I)


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_the_skill_never_presents_a_rule_as_a_control():
    skill = SKILL.read_text(encoding="utf-8")
    assert "Rules guide. They do not enforce." in skill
    for path in (SKILL, EXAMPLE):
        text = path.read_text(encoding="utf-8").replace("They do not enforce", "")
        assert RULE_AS_CONTROL.findall(text) == [], path.name


def test_reference_states_that_rules_are_not_guarantees_and_hooks_can_fail_open():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "Rules are suggestions, not guarantees." in text
    assert "unless it sets `failClosed: true`" in text
    assert "Last checked: 2026-12-08" in text


def test_every_reference_link_is_registered():
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_protective_hooks_go_in_managed_files_or_pair_with_directory_protection():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "device-managed files" in steps and "`.cursor` directory protection" in steps
    example = EXAMPLE.read_text(encoding="utf-8")
    assert "device-managed files" in example and "directory protection" in example
    assert "lives in the project files" not in example


def test_auto_review_default_is_cited_and_pointers_say_planned():
    reference = REFERENCE.read_text(encoding="utf-8")
    row = next(line for line in reference.splitlines() if "Auto-review (the default)" in line)
    assert "version 3.6 and above" in row and "https://cursor.com/docs/enterprise/llm-safety-and-controls" in row
    text = SKILL.read_text(encoding="utf-8")
    assert "audit-and-telemetry-plan (planned)" not in text and "on main" not in text
