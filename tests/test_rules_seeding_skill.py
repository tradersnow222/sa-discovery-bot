import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-rollout" / "skills" / "rules-and-context-seeding" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "rules.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "rules-and-context-seeding.md"
RULE_AS_CONTROL = re.compile(r"\brules?\b[^.\n]{0,40}\b(enforces?|blocks?|prevents?)\b", re.I)


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_skill_states_that_rules_guide_and_do_not_enforce():
    text = SKILL.read_text(encoding="utf-8")
    assert "Rules guide. They do not enforce." in text
    assert "rules guide the model and do not enforce" in text.lower()
    cleaned = text.replace("do not enforce", "")
    assert RULE_AS_CONTROL.findall(cleaned) == []


def test_reference_names_the_rule_file_type_and_the_not_a_guarantee_fact():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "`.mdc`" in text and "ignored" in text
    assert "Rules are suggestions, not guarantees." in text
    assert "Last checked: 2026-12-08" in text


def test_pointers_name_existing_skills_plainly_and_every_reference_link_is_registered():
    assert "pilot-cohort-design (planned)" not in SKILL.read_text(encoding="utf-8")
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_reference_has_the_enforce_toggle_and_the_surface_row():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "cannot be disabled in Customize" in text
    assert "AI guidance should not be your only security control" in text
    assert "Agents Window a plain `.md` file in `.cursor/rules` is ignored" in text
    assert "The Terminal UI reads `*.md` files" in text
    assert "desktop app" not in text


def test_skill_asks_the_surface_and_example_names_it():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "Ask which surface the customer uses" in steps
    assert "Enforce this rule" in steps
    assert "Agents Window" in EXAMPLE.read_text(encoding="utf-8")


def test_example_cites_the_llm_safety_page_for_not_guaranteed_to_comply():
    from pathlib import Path as _P
    example = _P(__file__).resolve().parents[1] / "examples" / "harbor-pine" / "rules-and-context-seeding.md"
    line = next(l for l in example.read_text(encoding="utf-8").splitlines() if "not guaranteed to comply" in l)
    assert line.index("not guaranteed to comply") < line.index("llm-safety-and-controls")
    assert line.rstrip().endswith("(https://cursor.com/docs/enterprise/llm-safety-and-controls).")
