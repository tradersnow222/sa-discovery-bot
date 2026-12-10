from pathlib import Path

import pytest

from scripts.check_markdown import check, main

ROOT = Path(__file__).resolve().parent.parent


def write(root, name, text="clean\n"):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_shipped_repo_is_clean():
    assert check(ROOT) == []


def test_em_dash_in_any_markdown_file_fails(tmp_path):
    write(tmp_path, "docs/deep/note.md", "one \u2014 two\n")
    assert check(tmp_path) == ["docs/deep/note.md:1: em dash"]


@pytest.mark.parametrize("name", ["cursor-logo.png", "Cursor.svg", "spacexai_logo.webp", "assets/xai-spacex-brand.jpg", "logo-cursor.gif"])
def test_logo_named_image_files_fail(tmp_path, name):
    path = tmp_path / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"x")
    assert check(tmp_path) == [f"{name}: image named like a Cursor or SpaceXAI logo"]


def test_other_images_and_cursor_named_non_images_pass(tmp_path):
    (tmp_path / "lifecycle.svg").write_bytes(b"x")
    (tmp_path / "cursor-notes.txt").write_bytes(b"x")
    write(tmp_path, "cursor-rules.md")
    assert check(tmp_path) == []


def test_markdown_image_link_named_like_a_logo_fails(tmp_path):
    write(tmp_path, "README.md", "![x](https://example.com/img/cursor-logo.png?raw=1)\n")
    assert check(tmp_path) == ["README.md:1: image link named like a Cursor or SpaceXAI logo"]


@pytest.mark.parametrize("line", ["This is the official guide.", "An Official template.", "Built by Cursor.", "built by SpaceXAI"])
def test_official_and_by_cursor_wording_fails(tmp_path, line):
    write(tmp_path, "docs/page.md", line + "\n")
    assert len(check(tmp_path)) == 1


@pytest.mark.parametrize("line", ["It is not an official tool.", "This is not official.", "An unofficial note.", "Not affiliated with Cursor or SpaceXAI."])
def test_negated_wording_and_the_notice_sentence_pass(tmp_path, line):
    write(tmp_path, "docs/page.md", line + "\n")
    assert check(tmp_path) == []


def test_skipped_folders_are_not_scanned(tmp_path):
    write(tmp_path, ".git/x.md", "\u2014\n")
    write(tmp_path, "build/x.md", "official\n")
    assert check(tmp_path) == []


def test_main_prints_problems_and_exits_one(tmp_path, capsys):
    write(tmp_path, "a.md", "\u2014\n")
    assert main(["check_markdown.py", str(tmp_path)]) == 1
    assert capsys.readouterr().out == "a.md:1: em dash\n"
    assert main(["check_markdown.py", str(ROOT)]) == 0
