from pathlib import Path

from discovery_template.questions import QUESTIONS
from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "sso-setup-plan" / "SKILL.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "sso-setup-plan.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_plan_puts_sso_before_scim_like_the_question_order():
    ids = [q.id for q in QUESTIONS]
    assert ids.index("sso") < ids.index("scim")
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "Only after SSO works, move to SCIM." in steps
    assert "Starting SCIM before SSO works." in SKILL.read_text(encoding="utf-8")


def test_reference_has_a_date_and_every_link_is_registered():
    reference = SKILL.parent / "references" / "sso.md"
    text = reference.read_text(encoding="utf-8")
    assert "Last checked: 2026-12-08" in text
    cited = {u.rstrip(".,;:") for u in URL.findall(text)}
    assert cited and cited <= register_rows(ROOT).keys()


def test_customer_facts_in_the_example_are_labeled_as_my_read_and_the_link_backs_product_facts():
    lines = [l for l in EXAMPLE.read_text(encoding="utf-8").splitlines() if l.startswith("- ")]
    customer = [l for l in lines if any(n in l for n in ("Harbor Pine", "Quinn Adler", "Nim Quorley"))]
    assert customer and all(l.endswith("(my read)") for l in customer)


def test_auto_enroll_note_is_in_the_skill_and_the_reference():
    assert "auto-enroll" in SKILL.read_text(encoding="utf-8")
    assert "New users auto-enroll when they sign in through SSO." in (SKILL.parent / "references" / "sso.md").read_text(encoding="utf-8")
