import pytest

from scripts.install_skills import install, main


def make_source(root):
    for rel, text in {
        "packs/_shared/evidence-labels.md": "# Labels\n",
        "packs/core/skills/alpha/SKILL.md": "alpha\n",
        "packs/core/skills/beta/SKILL.md": "beta\n",
        "packs/extra/skills/gamma/SKILL.md": "gamma\n",
    }.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


def test_fresh_install_copies_the_chosen_pack_and_shared(tmp_path):
    source, target = make_source(tmp_path / "src"), tmp_path / "skills"
    copy, skip, conflict = install(source, target, ["core"])
    assert sorted(p.name for p in target.iterdir()) == ["_shared", "alpha", "beta"]
    assert (target / "alpha" / "SKILL.md").read_text() == "alpha\n"
    assert len(copy) == 3 and skip == [] and conflict == []


def test_identical_rerun_is_a_no_op(tmp_path):
    source, target = make_source(tmp_path / "src"), tmp_path / "skills"
    install(source, target)
    copy, skip, conflict = install(source, target)
    assert copy == [] and len(skip) == 4 and conflict == []


def test_conflict_aborts_with_nothing_written(tmp_path):
    source, target = make_source(tmp_path / "src"), tmp_path / "skills"
    (target / "beta").mkdir(parents=True)
    (target / "beta" / "SKILL.md").write_text("local edit\n", encoding="utf-8")
    code = main(["--source", str(source), "--target", str(target), "core"])
    assert code == 1
    assert sorted(p.name for p in target.iterdir()) == ["beta"]
    assert (target / "beta" / "SKILL.md").read_text() == "local edit\n"


def test_missing_packs_folder_exits_with_a_message(tmp_path):
    with pytest.raises(SystemExit) as exit_info:
        main(["--source", str(tmp_path), "--target", str(tmp_path / "skills")])
    assert exit_info.value.code == f"no packs folder at {tmp_path / 'packs'}"
    assert not (tmp_path / "skills").exists()
