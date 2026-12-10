import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "field-feedback" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "feedback.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "field-feedback.md"


def section(name):
    return EXAMPLE.read_text(encoding="utf-8").split(f"## {name}", 1)[1].split("\n## ", 1)[0]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_has_numbered_reproduction_steps_and_what_was_seen():
    repro = section("Reproduction")
    steps = re.findall(r"^- Step (\d+):", repro, re.M)
    assert steps == ["1", "2", "3"]
    assert "Plan and surface" in repro and "Seen every time" in repro


def test_example_has_one_plain_customer_impact_line():
    impact = [l for l in section("Customer impact").splitlines() if l.startswith("- ")]
    assert len(impact) == 1
    assert len(impact[0].split()) <= 40


def test_example_names_the_gravel_road_and_the_paved_road():
    text = section("Gravel road and paved road")
    assert "Gravel road:" in text and "Paved road:" in text


def test_example_is_a_draft_that_is_never_sent():
    text = EXAMPLE.read_text(encoding="utf-8")
    assert "Status: draft" in text
    assert "Draft only. It is not sent to anyone" in text
    skill = SKILL.read_text(encoding="utf-8")
    assert "Do not send it from this skill." in skill


def test_reference_carries_the_three_sources_and_they_are_registered():
    text = REFERENCE.read_text(encoding="utf-8")
    for url in (
        "https://builtin.com/job/solutions-architect/9925518",
        "https://openai.com/index/forward-deployed-engineering-means/",
        "https://www.youtube.com/watch?v=Zyw-YA0k3xo",
    ):
        assert url in text
    assert "gravel road" in text and "paved road" in text
    assert "not rules from the product vendor" in text
    cited = {u.rstrip(".,;:") for u in URL.findall(text)}
    assert cited <= register_rows(ROOT).keys()


def test_skill_refuses_to_merge_several_problems_into_one_note():
    assert "Write one note for each." in SKILL.read_text(encoding="utf-8")


def skill_section(name):
    return SKILL.read_text(encoding="utf-8").split(f"## {name}", 1)[1].split("\n## ", 1)[0]


def test_step_two_marks_unconfirmed_reproduction_details_my_read():
    line = next(l for l in skill_section("Steps").splitlines() if l.startswith("2. "))
    assert "Mark anything you could not confirm (my read)." in line


def test_watch_for_says_the_impact_line_does_not_blame_anyone():
    watch = skill_section("Watch for")
    line = next(l for l in watch.splitlines() if "customer impact line" in l)
    assert "blames a person" in line
