from pathlib import Path

from scripts.check_examples import check_example, output_headings
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "fe-handoff-intake" / "SKILL.md"
EXAMPLE = ROOT / "examples" / "cedar-lane" / "fe-handoff-intake.md"
OWN_FILES = [SKILL, EXAMPLE, ROOT / "docs" / "fe-handoff.md"]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []
    assert output_headings(SKILL)


def test_every_artifact_is_labeled_fe_handoff():
    template = SKILL.read_text(encoding="utf-8").split("## Output", 1)[1].split("```markdown", 1)[1]
    assert template.lstrip().startswith("# FE handoff intake (FE handoff, not SA work)")
    assert EXAMPLE.read_text(encoding="utf-8").startswith("# FE handoff intake (FE handoff, not SA work)")


def test_nothing_here_writes_the_scorecard_payload():
    for path in OWN_FILES:
        text = path.read_text(encoding="utf-8")
        assert '["poc-scorecard"] =' not in text, path
        assert "write_poc" not in text, path
