from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def catalog_rows(catalog_md):
    rows = set()
    for line in Path(catalog_md).read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if line.startswith("| ") and len(cells) == 4 and cells[0] not in {"Skill", "---"}:
            rows.add((cells[1], cells[0]))
    return rows


def skill_folders(packs_dir):
    return {(p.parent.parent.parent.name, p.parent.name) for p in Path(packs_dir).glob("*/skills/*/SKILL.md")}


def catalog_drift(root):
    rows, folders = catalog_rows(root / "docs" / "catalog.md"), skill_folders(root / "packs")
    return sorted(f"no row for {p}/{s}" for p, s in folders - rows) + sorted(
        f"no folder for {p}/{s}" for p, s in rows - folders
    )


def test_catalog_matches_skill_folders():
    assert catalog_drift(ROOT) == []


def test_a_skill_folder_without_a_row_fails(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "catalog.md").write_text(
        "| Skill | Pack | Stage | Maturity |\n| --- | --- | --- | --- |\n| gone-skill | p | any | draft |\n",
        encoding="utf-8",
    )
    skill = tmp_path / "packs" / "p" / "skills" / "new-skill" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text("---\nname: new-skill\n---\n", encoding="utf-8")
    assert catalog_drift(tmp_path) == ["no row for p/new-skill", "no folder for p/gone-skill"]
