import json
import re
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


WORD = re.compile(r"[a-z0-9']+")
NAME = re.compile(r"(?<=[a-z,] )([A-Z][a-z]+(?: [A-Z][a-z]+)+)")
ROLES_AND_TERMS = {"Field Engineer", "Privacy Mode"}
FILLER = {"use", "run", "apply", "the", "a", "an", "this", "my", "skill", "please"}


def request_problems(case):
    words = WORD.findall(case.get("request", "").lower())
    skill_words = set(str(case.get("expected_skill", "")).split("-"))
    found = []
    if len(words) < 5:
        found.append(f"{case.get('id')}: request is under 5 words")
    if words and set(words) <= skill_words | FILLER:
        found.append(f"{case.get('id')}: request only repeats the skill name")
    return found


def trigger_problems(cases, skills):
    problems = []
    ids = [c.get("id") for c in cases]
    if len(ids) != len(set(ids)):
        problems.append("duplicate case ids")
    for case in cases:
        if not case.get("request", "").strip():
            problems.append(f"{case.get('id')}: empty request")
        problems += request_problems(case)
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


def test_a_request_under_five_words_or_only_the_skill_name_is_caught():
    short = {"id": "a", "request": "Plan the rollout please", "expected_skill": "rollout-tracker"}
    echo = {"id": "b", "request": "Use the rollout tracker skill, rollout-tracker.", "expected_skill": "rollout-tracker"}
    fine = {"id": "c", "request": "Plan the rollout for the pilot group this week", "expected_skill": "rollout-tracker"}
    assert request_problems(short) == ["a: request is under 5 words"]
    assert request_problems(echo) == ["b: request only repeats the skill name"]
    assert request_problems(fine) == []


def test_every_name_in_a_request_is_in_the_made_up_registry():
    registry = json.loads((ROOT / "samples" / "made-up-names.json").read_text(encoding="utf-8"))
    known = set(registry["people"]) | set(registry["companies"]) | ROLES_AND_TERMS
    unknown = [
        f"{c['id']}: {name}"
        for c in load_cases()
        for name in NAME.findall(c["request"])
        if name not in known
    ]
    assert unknown == []
