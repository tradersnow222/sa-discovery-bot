from pathlib import Path

from scripts.check_skills import SECTIONS, check_all, check_skill

ROOT = Path(__file__).resolve().parents[1]


def write_skill(root, folder, name=None, sections=SECTIONS, extra_lines=0):
    skill_md = root / "pack" / "skills" / folder / "SKILL.md"
    skill_md.parent.mkdir(parents=True)
    head = [
        "---",
        f"name: {name or folder}",
        "description: Writes a sample brief. Use when testing. Not for real accounts, use sa-orient.",
        "metadata:",
        "  maturity: draft",
        "---",
        "",
    ]
    body = [line for s in sections for line in (f"## {s}", "", "Text.", "")]
    skill_md.write_text("\n".join(head + body + ["filler"] * extra_lines) + "\n", encoding="utf-8")
    return skill_md


def test_good_skill_passes(tmp_path):
    assert check_skill(write_skill(tmp_path, "sample-brief")) == []


def test_wrong_folder_name_fails(tmp_path):
    problems = check_skill(write_skill(tmp_path, "sample-brief", name="other-brief"))
    assert any("does not match folder" in p for p in problems)


def test_missing_section_fails(tmp_path):
    problems = check_skill(write_skill(tmp_path, "sample-brief", sections=SECTIONS[:-1]))
    assert problems == ["missing section '## Next skill'"]


def test_long_body_fails(tmp_path):
    problems = check_skill(write_skill(tmp_path, "sample-brief", extra_lines=600))
    assert any("limit is under 500" in p for p in problems)


def test_nested_references_fail(tmp_path):
    skill_md = write_skill(tmp_path, "sample-brief")
    (skill_md.parent / "references" / "deeper").mkdir(parents=True)
    assert check_skill(skill_md) == ["references/ must be one level deep"]


def test_repo_skills_pass():
    assert check_all(ROOT / "packs") == []
