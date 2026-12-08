from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "scim-and-groups-plan" / "SKILL.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "scim-and-groups-plan.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_skill_depends_on_sso():
    text = SKILL.read_text(encoding="utf-8")
    steps = text.split("## Steps", 1)[1].split("## ", 1)[0]
    assert steps.lstrip().startswith("1. Confirm SSO is active.")
    assert "SCIM requires an active SSO connection" in steps
    assert "sso-setup-plan" in text.split("## Not for", 1)[1].split("## ", 1)[0]


def test_example_has_a_leaver_test_row():
    table = EXAMPLE.read_text(encoding="utf-8").split("## Joiner and leaver test", 1)[1].split("## ", 1)[0]
    assert any(line.startswith("| Leaver |") for line in table.splitlines())


def test_reference_has_a_date_and_every_link_is_registered():
    text = (SKILL.parent / "references" / "scim.md").read_text(encoding="utf-8")
    assert "Last checked: 2026-12-08" in text
    cited = {u.rstrip(".,;:") for u in URL.findall(text)}
    assert cited and cited <= register_rows(ROOT).keys()


def test_leaver_test_checks_both_assignments_and_says_removed():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "both the SCIM application assignment and the SSO application assignment" in steps
    table = EXAMPLE.read_text(encoding="utf-8").split("## Joiner and leaver test", 1)[1].split("## ", 1)[0]
    leaver = next(line for line in table.splitlines() if line.startswith("| Leaver |"))
    assert "removed from the team" in leaver and "cannot sign in" not in leaver


def test_role_lock_note_is_in_the_skill_the_reference_and_the_example():
    for path in (SKILL, SKILL.parent / "references" / "scim.md", EXAMPLE):
        assert "can no longer change" in path.read_text(encoding="utf-8"), path.name
