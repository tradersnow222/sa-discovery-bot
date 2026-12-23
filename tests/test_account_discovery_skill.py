import re
from pathlib import Path

from discovery_template.questions import QUESTIONS, Question
from scripts.check_examples import check_example
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "packs" / "sa-core" / "skills" / "account-discovery"
ROW = re.compile(r"^\| `([^`]+)` \| .* \| \[[^\]]+\]\(([^)]+)\) \|$")


def drift(questions, reference_md):
    rows = {m.group(1): m.group(2) for m in map(ROW.match, Path(reference_md).read_text(encoding="utf-8").splitlines()) if m}
    return [q.id for q in questions if rows.get(q.id) != q.source_url]


BEATS = ["Questions first", "Playback", "Process map", "A success number"]
SCOPING_QUESTIONS = [
    "Who starts it?",
    "What does done look like?",
    "What goes wrong today?",
    "Who says yes?",
    "What number proves it is better?",
]


def section(text, heading, nxt):
    return text.split(heading, 1)[1].split(nxt, 1)[0]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL_DIR / "SKILL.md") == []
    assert check_example(ROOT / "examples" / "harbor-pine" / "account-discovery.md", SKILL_DIR / "SKILL.md") == []


def test_skill_starts_with_the_four_scoping_beats_in_order():
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    steps = section(text, "## Steps", "## Output")
    output = section(text, "## Output", "## Evidence")
    step_at = [steps.find(beat) for beat in BEATS]
    assert all(pos >= 0 for pos in step_at)
    assert step_at == sorted(step_at)
    assert steps.find("A success number") < steps.find("references/questions.md")
    for question in SCOPING_QUESTIONS:
        assert question in steps
    output_at = [output.find(f"## {beat}") for beat in BEATS]
    assert all(pos >= 0 for pos in output_at)
    assert output_at == sorted(output_at)


def test_reference_lists_every_question_with_its_link():
    assert drift(QUESTIONS, SKILL_DIR / "references" / "questions.md") == []


def test_an_undocumented_question_fails():
    scratch = Question(id="scratch", prompt="?", source_label="x", source_url="https://example.com")
    assert drift(QUESTIONS + (scratch,), SKILL_DIR / "references" / "questions.md") == ["scratch"]
