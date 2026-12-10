import re
from pathlib import Path

from discovery_template.questions import QUESTIONS_BY_ID
from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-rollout" / "skills" / "ai-code-measurement" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "measurement.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "ai-code-measurement.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_skill_has_the_individual_performance_rule_and_the_example_repeats_it():
    assert "Never use these numbers for individual performance review." in SKILL.read_text(encoding="utf-8")
    assert "Never use these numbers for individual performance review" in EXAMPLE.read_text(encoding="utf-8")


def test_skill_mirrors_the_analytics_and_ai_code_tracking_questions():
    text = SKILL.read_text(encoding="utf-8")
    for qid in ("analytics", "ai-code-tracking"):
        assert qid in QUESTIONS_BY_ID
        assert f"`{qid}`" in text


def test_adoption_comes_before_outcomes_in_the_steps():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert steps.index("Adoption first") < steps.index("Outcomes second") < steps.index("Compare cohorts")


def test_method_rows_are_labeled_as_a_vendor_view_and_pointers_say_planned():
    assert "a company that sells engineering measurement" in REFERENCE.read_text(encoding="utf-8")
    text = SKILL.read_text(encoding="utf-8")
    assert "business-review (planned)" not in text and "pilot-cohort-design (planned)" not in text
    assert "on main" not in text and re.search(r"audit-and-telemetry-plan\.", text)


def test_every_reference_link_is_registered():
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited == {
        "https://cursor.com/docs/account/teams/analytics",
        "https://cursor.com/docs/account/teams/ai-code-tracking-api",
        "https://getdx.com/blog/revisiting-the-dx-core-4-in-the-age-of-ai/",
    }
    assert cited <= register_rows(ROOT).keys()


def test_leaderboard_is_linked_and_attribution_settings_are_not_a_dashboard_check():
    text = SKILL.read_text(encoding="utf-8")
    assert "visible to all users in the team [usage analytics](" in text
    assert "local attribution settings" not in text
    assert "filters up to 10 users" in text
    assert "permission to manage analytics" in REFERENCE.read_text(encoding="utf-8")


def test_manage_analytics_permission_is_narrowed_and_group_advice_is_my_read():
    ref = (SKILL.parent / "references" / "measurement.md").read_text(encoding="utf-8")
    assert "permission to manage analytics to see Conversation Insights" in ref
    assert "to see some views" not in ref
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    line = next(l for l in steps.splitlines() if l.startswith("2. "))
    assert "use groups and not a user list for a large cohort (my read)." in line


def test_reference_uses_the_pages_product_name_and_the_new_check_date():
    ref = (SKILL.parent / "references" / "measurement.md").read_text(encoding="utf-8")
    assert "Grok Bot Conversation Insights is available to all Enterprise teams that use Grok Bot" in ref
    assert "Last checked: 2026-12-10" in ref
