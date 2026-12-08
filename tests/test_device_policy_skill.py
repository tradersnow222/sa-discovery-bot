from pathlib import Path

from discovery_template.questions import QUESTIONS_BY_ID
from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "device-policy-plan" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "device-policy.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "device-policy-plan.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []
    assert "mdm-allowed-team-ids" in QUESTIONS_BY_ID


def test_reference_states_that_any_allowlist_entry_blocks_everything_not_listed():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "Once any entry is added, any extension not listed is blocked." in text
    assert "no implicit allow-all" in text


def test_reference_gives_the_reset_order_and_the_skill_points_at_it():
    row = next(l for l in REFERENCE.read_text(encoding="utf-8").splitlines() if l.startswith("| Clearing the dashboard field"))
    assert row.index("deploy") < row.index("wait for clients") < row.index("then clear the field")
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "The reference gives the order." in steps
    assert "Do not clear the dashboard field first." not in steps


def test_reference_has_a_date_and_every_link_is_registered():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "Last checked: 2026-12-08" in text
    cited = {u.rstrip(".,;:") for u in URL.findall(text)}
    assert cited and cited <= register_rows(ROOT).keys()


def test_skill_steps_restate_no_product_fact_and_name_the_policies():
    text = SKILL.read_text(encoding="utf-8")
    steps = text.split("## Steps", 1)[1].split("## ", 1)[0]
    assert "AllowedTeamId" in steps and "AllowedExtensions" in steps
    assert "blocks everything" not in steps and "logged out" not in steps
    reference = REFERENCE.read_text(encoding="utf-8")
    assert "`AllowedTeamId`" in reference and "`AllowedExtensions`" in reference
    assert reference.count("overrides") == 2


def test_example_keeps_the_vendor_link_off_customer_facts():
    lines = [l for l in EXAMPLE.read_text(encoding="utf-8").splitlines() if l.startswith("- ")]
    customer = [l for l in lines if "Harbor Pine" in l or "Nim Quorley" in l or "Quinn Adler" in l]
    assert customer and all(l.endswith("(my read)") for l in customer)
    assert "five devices" not in EXAMPLE.read_text(encoding="utf-8")
