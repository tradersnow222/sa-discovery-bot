from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "objection-handling" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "objections.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "objection-handling.md"


def rows(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return [l for l in lines if l.startswith("| ") and not l.startswith(("| Objection", "| ---"))]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_every_response_row_has_a_link_or_my_read():
    for path in (REFERENCE, EXAMPLE):
        found = rows(path)
        assert found
        for row in found:
            last = row.strip().strip("|").split("|")[-1].strip()
            assert "](https://" in last or last == "(my read)", row


def test_skill_refuses_to_invent_and_checks_the_plan_tier():
    text = SKILL.read_text(encoding="utf-8")
    assert "Never invent a feature or a number." in text
    assert "Check the plan tier" in text


def test_pointers_name_skills_plainly_and_every_reference_link_is_registered():
    text = SKILL.read_text(encoding="utf-8")
    assert "escalation-handling (planned)" not in text and "security-questionnaire-response (planned)" not in text
    assert "on main" not in text
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_storage_and_transit_are_answered_separately_and_the_step_links_a_row():
    reference = REFERENCE.read_text(encoding="utf-8")
    assert "Ask first whether they mean storage or transit." in reference
    assert "Storage:" in reference and "Transit:" in reference
    assert "zero data retention or Privacy Mode" in reference
    assert "Auto-review (the default)" in reference and "best-effort, not a security boundary" in reference
    assert "recommends disabling SSL inspection" in reference and "HTTP/1.1 fallback" in reference
    assert "storage or transit" in EXAMPLE.read_text(encoding="utf-8")
    skill = SKILL.read_text(encoding="utf-8")
    assert (SKILL.parent / "references" / "objections.md").is_file() and "(references/objections.md)" in skill
    assert "Several controls need Enterprise." in reference
