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


def test_folder_without_skill_md_is_reported(tmp_path):
    (tmp_path / "pack" / "skills" / "empty-skill").mkdir(parents=True)
    assert check_all(tmp_path) == [f"{tmp_path / 'pack' / 'skills' / 'empty-skill'}: missing SKILL.md"]


def test_frontmatter_messages_are_exact(tmp_path):
    skill_md = write_skill(tmp_path, "sample-brief")
    text = skill_md.read_text(encoding="utf-8")
    skill_md.write_text(
        text.replace("name: sample-brief", "name: Sample_Brief")
        .replace("Use when testing.", "For testing.")
        .replace("maturity: draft", "maturity: beta")
        .replace("Text.", "Text \u2014 more."),
        encoding="utf-8",
    )
    assert check_skill(skill_md) == [
        "name must be lowercase words joined by hyphens",
        "name 'Sample_Brief' does not match folder 'sample-brief'",
        "description does not say 'Use when'",
        "metadata.maturity must be draft, worked-example, or field-tested",
        "contains an em dash",
    ]


def test_missing_frontmatter_and_long_description_messages(tmp_path):
    skill_md = write_skill(tmp_path, "sample-brief")
    text = skill_md.read_text(encoding="utf-8")
    skill_md.write_text(text.replace("Use when testing.", "Use when " + "x" * 1024), encoding="utf-8")
    assert check_skill(skill_md) == ["description is over 1024 characters"]
    skill_md.write_text("no frontmatter\n", encoding="utf-8")
    assert check_skill(skill_md) == ["missing frontmatter"]
