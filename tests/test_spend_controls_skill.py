from pathlib import Path

from discovery_template.questions import QUESTIONS_BY_ID
from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-rollout" / "skills" / "spend-and-usage-controls" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "spend.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "spend-and-usage-controls.md"
TIERS = ("Teams", "Enterprise")


def control_rows():
    lines = REFERENCE.read_text(encoding="utf-8").splitlines()
    return [l for l in lines if l.startswith("| ") and not l.startswith(("| Control", "| ---"))]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []
    assert "usage-alerts" in QUESTIONS_BY_ID


def test_every_control_names_its_plan_tier_and_links_its_page():
    rows = control_rows()
    assert len(rows) >= 6
    for row in rows:
        cells = [c.strip() for c in row.strip("|").split("|")]
        assert any(t in cells[1] for t in TIERS), cells[0]
        assert cells[-1].startswith("[") and "](https://" in cells[-1], cells[0]


def test_pointers_name_existing_skills_plainly_and_every_reference_link_is_registered():
    assert "ai-code-measurement (planned)" not in SKILL.read_text(encoding="utf-8")
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited == {
        "https://grok.com/help/account-and-billing/spend-limits",
        "https://grok.com/help/account-and-billing/spend-alerts",
        "https://cursor.com/docs/enterprise/pooled-usage",
        "https://cursor.com/docs/account/enterprise/billing-groups",
    }
    assert cited <= register_rows(ROOT).keys()


def test_alert_tiers_enforcement_and_pooled_totals_are_recorded():
    reference = REFERENCE.read_text(encoding="utf-8")
    assert "Legacy Teams plans" in reference and "Teams admins on The X Subscription" in reference
    assert "Enforcement is not instant" in reference and "not a hard cap" in reference
    assert "apply to total usage, not just on-demand" in reference
    skill = SKILL.read_text(encoding="utf-8")
    assert "not a hard cap" in skill and "apply to total usage" in skill
    assert "search result" not in reference


def test_legacy_teams_limit_line_is_quoted_and_dynamic_limits_are_marked_inferred():
    quote = "all members consuming on-demand usage lose access to AI features"
    assert quote in REFERENCE.read_text(encoding="utf-8")
    assert quote in SKILL.read_text(encoding="utf-8")
    assert quote in EXAMPLE.read_text(encoding="utf-8")
    ref = REFERENCE.read_text(encoding="utf-8")
    row = next(l for l in ref.splitlines() if l.startswith("| Dynamic Spend Limits"))
    assert "inferred (my read)" in row and "names no plan" in row
    assert "Last checked: 2026-12-10" in ref
