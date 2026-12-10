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


# Covers fenced code (backticks or tildes), indented code and inline code in markdown
# under packs/, docs/ and examples/, plus every .py in discovery_template/ and scripts/.
# The schema JSON is not scanned: it only names the stage.
Q = r"""["']"""
KEY = Q + r"poc-scorecard" + Q
NAME = r"[A-Za-z_]\w*"
DIRECT_WRITE_PATTERNS = [
    re.compile(r"\[\s*" + KEY + r"\s*\]\s*\+?=(?!=)"),
    re.compile(r"\[\s*" + KEY + r"\s*\]\s*\.\s*(update|setdefault)\s*\("),
    re.compile(r"\.\s*(update|setdefault)\s*\(\s*\{?\s*" + KEY),
    re.compile(r"\.\s*__setitem__\s*\(\s*" + KEY),
    re.compile(KEY + r"\s*:"),
    re.compile(Q + r"stage" + Q + r"\s*[:=]\s*" + KEY),
    re.compile(r"write_poc"),
]
# A variable that is given the key, e.g. KEY = "poc-scorecard".
KEY_VARIABLE = re.compile(r"\b(" + NAME + r")\s*(?::[^=\n]+)?=\s*" + KEY)


def variable_write_patterns(name):
    n = r"\b" + re.escape(name) + r"\b"
    return [
        re.compile(r"\[\s*" + n + r"\s*\]\s*\+?=(?!=)"),
        re.compile(r"\[\s*" + n + r"\s*\]\s*\.\s*(update|setdefault)\s*\("),
        re.compile(r"\.\s*__setitem__\s*\(\s*" + n),
        re.compile(r"\.\s*(update|setdefault)\s*\(\s*\{?\s*" + n + r"\s*:"),
    ]


FENCE = re.compile(r"(?ms)^[ \t]*(`{3,}|~{3,})[^\n]*\n.*?^[ \t]*\1[ \t]*$")
INLINE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
INDENTED = re.compile(r"(?m)^(?: {4}|\t)[^\n]*$")


def code_text(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix != ".md":
        return text
    parts = [m.group(0) for m in FENCE.finditer(text)]
    outside = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    parts += INDENTED.findall(outside)
    parts += [m.group(2) for m in INLINE.finditer(outside)]
    return "\n".join(parts)


def writes_scorecard(text):
    if any(pat.search(text) for pat in DIRECT_WRITE_PATTERNS):
        return True
    for name in KEY_VARIABLE.findall(text):
        if any(pat.search(text) for pat in variable_write_patterns(name)):
            return True
    return False


def scorecard_writes(paths):
    return [str(p) for p in paths if writes_scorecard(code_text(p))]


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


NEW_GUARD_CASES = {
    "inline.md": 'Set it with `record["stage_payloads"]["poc-scorecard"] = {}` here.\n',
    "indented.md": 'Text\n\n    record["stage_payloads"]["poc-scorecard"] = {}\n\nMore.\n',
    "tilde.md": "Text\n~~~python\nrecord['stage_payloads']['poc-scorecard'] = {}\n~~~\n",
    "setitem.py": 'payloads.__setitem__("poc-scorecard", {})\n',
    "variable.py": 'key = "poc-scorecard"\npayloads[key] = {}\n',
    "variable_setitem.py": "KEY: str = 'poc-scorecard'\npayloads.__setitem__(KEY, {})\n",
    "plus_assign.py": 'payloads["poc-scorecard"] += extra\n',
    "variable_plus_assign.py": 'key = "poc-scorecard"\npayloads[key] += extra\n',
}


def test_the_guard_catches_the_new_cases(tmp_path):
    for name, body in NEW_GUARD_CASES.items():
        path = tmp_path / name
        path.write_text(body, encoding="utf-8")
        assert scorecard_writes([path]) == [str(path)], name


def test_the_guard_leaves_prose_and_reads_with_a_key_variable_alone(tmp_path):
    ok = tmp_path / "ok.md"
    ok.write_text(
        'Plain poc-scorecard text and `record["stage_payloads"]["poc-scorecard"]`.\n'
        '~~~python\nkey = "poc-scorecard"\nx = payloads[key]\n~~~\n',
        encoding="utf-8",
    )
    assert scorecard_writes([ok]) == []
