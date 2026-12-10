from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "escalation-handling" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "escalation.md"
TEMPLATES = SKILL.parent / "references" / "message-templates.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "escalation-handling.md"
FIELDS = ("Symptom:", "Scope:", "Workaround:", "Next update time:")


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_all_three_templates_carry_all_four_fields():
    text = TEMPLATES.read_text(encoding="utf-8")
    sections = text.split("\n## ")[1:]
    assert [s.split("\n", 1)[0] for s in sections] == ["Investigating", "Update", "Resolved"]
    for section in sections:
        for field in FIELDS:
            assert f"- {field}" in section, (section.split("\n", 1)[0], field)


def test_skill_names_one_owner_and_never_sends():
    text = SKILL.read_text(encoding="utf-8")
    assert "Name one owner." in text
    assert "Do not send it from this skill." in text


def test_example_has_one_owner_and_a_next_update_time():
    text = EXAMPLE.read_text(encoding="utf-8")
    assert text.count(" owns the escalation") == 1 and "Nim Quorley owns the escalation (my read)." in text
    assert "next update time:" in text


def test_pointers_name_existing_skills_plainly_and_references_are_registered_and_labeled():
    skill = SKILL.read_text(encoding="utf-8")
    assert "recovery-plan (planned)" not in skill and "objection-handling" not in skill and "on main" not in skill
    reference = REFERENCE.read_text(encoding="utf-8")
    assert "not a rule from the product vendor" in reference
    cited = {u.rstrip(".,;:") for u in URL.findall(reference)}
    assert cited and cited <= register_rows(ROOT).keys()


def test_cadence_matches_the_handbook_and_templates_ask_for_a_time_zone():
    reference = REFERENCE.read_text(encoding="utf-8")
    assert "Medium is weekly to bi-weekly" in reference and "High is multiple times per week" in reference
    assert "(narrowed from the handbook's weekly to bi-weekly, my read)" in reference
    assert "a clock time, time zone and date" in TEMPLATES.read_text(encoding="utf-8")


def test_low_cadence_uses_the_handbook_wording_and_labels_the_check_in_my_read():
    ref = (SKILL.parent / "references" / "escalation.md").read_text(encoding="utf-8")
    row = next(l for l in ref.splitlines() if l.startswith("| Low |"))
    assert "Standard communication" in row
    assert "at the next scheduled check-in, my read" in row
