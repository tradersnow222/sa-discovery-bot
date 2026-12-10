from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "audit-and-telemetry-plan" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "audit-telemetry.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "audit-and-telemetry-plan.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_reference_states_the_content_exclusion_with_a_link():
    text = REFERENCE.read_text(encoding="utf-8")
    row = next(line for line in text.splitlines() if line.startswith("| Prompts, responses and tool arguments"))
    assert "not exported unless the team opts in" in row
    assert "https://cursor.com/docs/enterprise/opentelemetry-export" in row
    assert "Last checked: 2026-12-08" in text


def test_conversation_content_stays_off_in_the_skill_and_the_example():
    for path in (SKILL, EXAMPLE):
        assert "Conversation content stays off." in path.read_text(encoding="utf-8"), path.name


def test_every_reference_link_is_registered():
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_audit_rows_cite_the_first_party_page_and_say_30_days_is_a_query_window():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs" in text
    assert "elastic.co" not in text and "learncursor" not in text and "third-party" not in text.lower()
    assert "That is a query window, not a retention period." in text
    assert "Confirm retention with the vendor (my read)." in text
    skill = SKILL.read_text(encoding="utf-8")
    assert "query window, not retention" in skill and "cannot wait" not in EXAMPLE.read_text(encoding="utf-8")


def test_action_recording_and_privacy_mode_legacy_are_stated_and_cited():
    text = REFERENCE.read_text(encoding="utf-8")
    action = next(l for l in text.splitlines() if l.startswith("| Action Recording"))
    legacy = next(l for l in text.splitlines() if l.startswith("| Teams on Privacy Mode (Legacy)"))
    assert "off by default" in action and "forces it off" in action
    assert "cannot turn on the conversation content opt-in" in legacy
    assert action.endswith("opentelemetry-export) |") and legacy.endswith("opentelemetry-export) |")


def test_next_skill_pointer_names_ai_code_measurement_plainly():
    skill = SKILL.read_text(encoding="utf-8")
    assert "ai-code-measurement (planned)" not in skill and "on main" not in skill
