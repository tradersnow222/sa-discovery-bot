from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "security-questionnaire-response" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "questionnaires.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "security-questionnaire-response.md"


def rows_under(heading):
    text = EXAMPLE.read_text(encoding="utf-8").split(f"## {heading}", 1)[1].split("\n## ", 1)[0]
    return [line for line in text.splitlines() if line.startswith("| Q") and not line.startswith("| Question")]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_has_an_open_gap_row_and_every_answered_row_has_a_link():
    assert any(row.endswith("open gap (my read) |") for row in rows_under("Open gaps"))
    answered = rows_under("Answered from sources")
    assert answered and all("](https://" in row.split("|")[-2] for row in answered)


def test_skill_refuses_to_fill_an_answer_the_sources_do_not_give():
    text = SKILL.read_text(encoding="utf-8")
    assert "Never fill an answer the sources do not give." in text
    assert "open gap" in text


def test_every_reference_link_is_registered():
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_pointers_to_unbuilt_skills_say_planned():
    text = SKILL.read_text(encoding="utf-8")
    assert "escalation-handling (planned)" not in text and "agent-governance-plan (planned)" not in text
    assert "on main" not in text


def test_q3_wording_and_trust_and_dpa_checks():
    example = EXAMPLE.read_text(encoding="utf-8")
    assert "Grok Build stores code only for Cloud Agents, which are optional. A few models retain data with the provider, see Q6." in example
    skill = SKILL.read_text(encoding="utf-8")
    assert "before you mark any question an open gap" in skill
    registered = register_rows(ROOT).keys()
    assert "https://trust.cursor.com" in registered and "https://cursor.com/terms/dpa" in registered
    assert "vendor marketing page" in REFERENCE.read_text(encoding="utf-8")


def test_trust_center_row_spells_out_the_aws_review_name():
    ref = (SKILL.parent / "references" / "questionnaires.md").read_text(encoding="utf-8")
    assert "AWS Foundational Technical Review" in ref
    assert "FTR" not in ref
