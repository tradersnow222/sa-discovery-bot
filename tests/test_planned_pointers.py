import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLANNED = re.compile(r"([a-z][a-z0-9]*(?:-[a-z0-9]+)+) \(planned\)")


def scanned_files():
    return [
        *ROOT.glob("packs/**/*.md"),
        *ROOT.glob("modules/*/README.md"),
        *ROOT.glob("examples/**/*.md"),
        *ROOT.glob("docs/**/*.md"),
        ROOT / "README.md",
    ]


def existing_skills():
    return {p.name for p in ROOT.glob("packs/*/skills/*") if p.is_dir()}


def test_no_planned_label_points_at_a_skill_that_exists():
    skills = existing_skills()
    assert skills
    files = scanned_files()
    stale = []
    for path in files:
        for name in PLANNED.findall(path.read_text(encoding="utf-8")):
            if name in skills:
                stale.append(f"{path.relative_to(ROOT)}: {name}")
    assert stale == [], stale


def test_the_scan_reads_docs_and_readme_and_catches_a_stale_label():
    files = {p.relative_to(ROOT).as_posix() for p in scanned_files()}
    assert "README.md" in files
    assert any(f.startswith("docs/") and f.endswith(".md") for f in files)
    skills = existing_skills()
    text = "Use business-review (planned). Later use no-such-skill-yet (planned)."
    found = PLANNED.findall(text)
    assert found == ["business-review", "no-such-skill-yet"]
    assert [n for n in found if n in skills] == ["business-review"]
