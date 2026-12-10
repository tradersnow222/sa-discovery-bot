import re
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-rollout" / "skills" / "enablement-workshop" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "workshop.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "enablement-workshop.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_example_agenda_has_a_real_repo_step_and_no_demo_only_session():
    agenda = EXAMPLE.read_text(encoding="utf-8").split("## Agenda", 1)[1].split("## ", 1)[0]
    items = [line for line in agenda.splitlines() if line.startswith("- ")]
    assert any("real repo" in item for item in items)
    assert not any(re.search(r"\bdemo\b", item, re.I) and "real repo" not in item for item in items)


def test_skill_refuses_a_demo_only_session_and_has_a_train_the_trainer_step():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "Do not run a session that is only a demo." in steps
    assert "Train-the-trainer variant" in steps


def test_pointers_name_existing_skills_plainly_and_every_reference_link_is_registered():
    text = SKILL.read_text(encoding="utf-8")
    assert "network-readiness (planned)" not in text and "pilot-cohort-design (planned)" not in text and "on main" not in text
    assert "git-host-and-repo-readiness (planned)" not in text
    assert "Use network-readiness or git-host-and-repo-readiness." in text
    assert (ROOT / "packs" / "sa-rollout" / "skills" / "git-host-and-repo-readiness").is_dir()
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_example_does_not_cite_the_job_posting_for_a_method_claim():
    line = next(l for l in EXAMPLE.read_text(encoding="utf-8").splitlines() if l.startswith("- Champions are prepared"))
    assert line.rstrip().endswith("(my read).")
    assert "greenhouse" not in line
