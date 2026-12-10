import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES_DIR = ROOT / "evals" / "triggers"


def skill_names(root=ROOT):
    return {p.name for p in Path(root).glob("packs/*/skills/*") if p.is_dir()}


def load_cases(directory=FIXTURES_DIR):
    cases = []
    for path in sorted(Path(directory).glob("*.json")):
        cases += json.loads(path.read_text(encoding="utf-8"))["cases"]
    return cases


def trigger_problems(cases, skills):
    problems = []
    ids = [c.get("id") for c in cases]
    if len(ids) != len(set(ids)):
        problems.append("duplicate case ids")
    for case in cases:
        if not case.get("request", "").strip():
            problems.append(f"{case.get('id')}: empty request")
        if case.get("expected_skill") not in skills:
            problems.append(f"{case.get('id')}: unknown skill {case.get('expected_skill')}")
    covered = {c.get("expected_skill") for c in cases}
    problems += [f"no positive case for {name}" for name in sorted(skills - covered)]
    return problems


def test_every_skill_has_a_positive_case_and_every_expected_name_exists():
    assert skill_names()
    assert trigger_problems(load_cases(), skill_names()) == []


def test_removing_a_skills_cases_makes_the_check_fail():
    skills = skill_names()
    for name in sorted(skills):
        remaining = [c for c in load_cases() if c["expected_skill"] != name]
        assert f"no positive case for {name}" in trigger_problems(remaining, skills), name


def test_a_case_naming_a_skill_that_does_not_exist_is_caught():
    cases = load_cases() + [{"id": "ghost", "request": "Anything", "expected_skill": "no-such-skill"}]
    assert "ghost: unknown skill no-such-skill" in trigger_problems(cases, skill_names())
