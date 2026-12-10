import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLANNED = re.compile(r"([a-z][a-z0-9]*(?:-[a-z0-9]+)+) \(planned\)")


def existing_skills():
    return {p.name for p in ROOT.glob("packs/*/skills/*") if p.is_dir()}


def test_no_planned_label_points_at_a_skill_that_exists():
    skills = existing_skills()
    assert skills
    files = [*ROOT.glob("packs/**/*.md"), *ROOT.glob("modules/*/README.md"), *ROOT.glob("examples/**/*.md")]
    stale = []
    for path in files:
        for name in PLANNED.findall(path.read_text(encoding="utf-8")):
            if name in skills:
                stale.append(f"{path.relative_to(ROOT)}: {name}")
    assert stale == [], stale
