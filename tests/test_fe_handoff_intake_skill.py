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


# Covers fenced code in markdown under packs/, docs/ and examples/, plus every .py in
# discovery_template/ and scripts/. The schema JSON is not scanned: it only names the stage.
Q = r"""["']"""
WRITE_PATTERNS = [
    re.compile(r"\[\s*" + Q + r"poc-scorecard" + Q + r"\s*\]\s*=(?!=)"),
    re.compile(r"\[\s*" + Q + r"poc-scorecard" + Q + r"\s*\]\s*\.\s*(update|setdefault)\s*\("),
    re.compile(r"\.\s*(update|setdefault)\s*\(\s*\{?\s*" + Q + r"poc-scorecard" + Q),
    re.compile(Q + r"poc-scorecard" + Q + r"\s*:"),
    re.compile(Q + r"stage" + Q + r"\s*[:=]\s*" + Q + r"poc-scorecard" + Q),
    re.compile(r"write_poc"),
]
FENCE = re.compile(r"```.*?```", re.S)


def code_text(path):
    text = path.read_text(encoding="utf-8")
    return "\n".join(FENCE.findall(text)) if path.suffix == ".md" else text


def scorecard_writes(paths):
    return [str(p) for p in paths if any(pat.search(code_text(p)) for pat in WRITE_PATTERNS)]


def scanned_files():
    docs = [p for d in ("packs", "docs", "examples") for p in (ROOT / d).rglob("*.md")]
    code = list((ROOT / "discovery_template").glob("*.py")) + list((ROOT / "scripts").glob("*.py"))
    return docs + code


def test_nothing_writes_the_scorecard_payload():
    assert scorecard_writes(scanned_files()) == []


GUARD_CASES = {
    "double.py": 'record["stage_payloads"]["poc-scorecard"] = {}\n',
    "single.py": "record['stage_payloads']['poc-scorecard'] = {}\n",
    "update.py": "payloads['poc-scorecard'].update(x)\n",
    "setdefault.py": 'payloads["poc-scorecard"].setdefault("a", 1)\n',
    "method.py": 'payloads.update({"poc-scorecard": {}})\n',
    "key.py": "payloads = {'poc-scorecard': {}}\n",
    "stage.json": '{"stage": "poc-scorecard"}\n',
    "fenced.md": "Text\n```python\nrecord['stage_payloads']['poc-scorecard'] = {}\n```\n",
    "helper.py": "write_poc(record)\n",
}


def test_the_guard_catches_each_pattern(tmp_path):
    for name, body in GUARD_CASES.items():
        path = tmp_path / name
        path.write_text(body, encoding="utf-8")
        assert scorecard_writes([path]) == [str(path)], name


def test_the_guard_leaves_reads_and_prose_alone(tmp_path):
    ok = tmp_path / "ok.md"
    ok.write_text('The poc-scorecard payload is not ours.\n```python\nx = record["stage_payloads"]["poc-scorecard"]\n```\n', encoding="utf-8")
    assert scorecard_writes([ok]) == []


def test_the_handoff_is_its_own_stage_between_discovery_and_kickoff():
    for path in OWN_FILES:
        assert not re.search(r"during\s+discovery", path.read_text(encoding="utf-8"), re.I), path.name
    assert "own stage" in (ROOT / "docs" / "fe-handoff.md").read_text(encoding="utf-8")
