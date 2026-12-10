from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "recovery-plan" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "recovery.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "recovery-plan.md"


def section(name):
    return EXAMPLE.read_text(encoding="utf-8").split(f"## {name}", 1)[1].split("\n## ", 1)[0]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_trigger_is_an_adoption_monitor_reading():
    trigger = section("Trigger")
    assert "adoption monitor reading" in trigger and "not-in-use" in trigger


def test_plan_has_four_dated_weeks_and_one_owner():
    plan = section("Thirty-day plan")
    for week in ("Week one", "Weeks two and three", "Week four"):
        assert week in plan
    assert plan.count(" owns the plan") == 1
    assert plan.count("by 20") >= 3


def test_skill_ends_with_a_re_reading_and_refuses_guessed_risk():
    text = SKILL.read_text(encoding="utf-8")
    assert "take a new adoption reading" in text
    assert "Do not guess" in text


def test_expansion_plan_pointer_is_plain_and_references_are_registered():
    skill = SKILL.read_text(encoding="utf-8")
    assert "expansion-plan (planned)" not in skill and "Use expansion-plan." in skill
    assert "escalation-handling (planned)" not in skill
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_step_two_asks_the_sponsor_and_step_eight_escalates():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    two = next(l for l in steps.splitlines() if l.startswith("2. "))
    eight = next(l for l in steps.splitlines() if l.startswith("8. "))
    assert "ask the sponsor which is right" in two
    assert "still not-in-use" in eight and "escalate with escalation-handling" in eight


def test_process_choices_are_not_backed_by_a_vendor_link():
    line = next(l for l in EXAMPLE.read_text(encoding="utf-8").splitlines() if l.startswith("- Active users are checked"))
    assert line.rstrip().endswith("(my read).")
    assert "https://" not in line
    row = next(l for l in REFERENCE.read_text(encoding="utf-8").splitlines() if l.startswith("| Dashboard filters"))
    assert "both fit (my read)." in row


def test_reference_was_rechecked_on_2026_12_10():
    assert "Last checked: 2026-12-10" in REFERENCE.read_text(encoding="utf-8")
