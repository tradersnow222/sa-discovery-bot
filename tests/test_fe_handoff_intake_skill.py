import re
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


WRITE_PATTERNS = [
    re.compile(r"""\[["']poc-scorecard["']\]\s*="""),
    re.compile(r"""\[["']poc-scorecard["']\]\.(update|setdefault)"""),
    re.compile(r"write_poc"),
]


def scorecard_writes(paths):
    return [str(p) for p in paths if any(pat.search(p.read_text(encoding="utf-8")) for pat in WRITE_PATTERNS)]


def test_nothing_in_packs_writes_the_scorecard_payload():
    files = [p for p in (ROOT / "packs").rglob("*") if p.is_file()] + OWN_FILES
    assert scorecard_writes(files) == []


def test_the_guard_catches_a_write(tmp_path):
    bad = tmp_path / "bad.md"
    bad.write_text('record["stage_payloads"]["poc-scorecard"] = {"score": 3}\n', encoding="utf-8")
    assert scorecard_writes([bad]) == [str(bad)]


def test_no_code_touches_the_scorecard_payload():
    code = list((ROOT / "discovery_template").glob("*.py")) + list((ROOT / "scripts").glob("*.py"))
    assert [p.name for p in code if re.search(r"poc[-_]scorecard", p.read_text(encoding="utf-8"))] == []


def test_the_doc_puts_the_handoff_between_discovery_and_kickoff():
    text = (ROOT / "docs" / "fe-handoff.md").read_text(encoding="utf-8")
    assert "during discovery" not in text
    assert "own stage" in text
