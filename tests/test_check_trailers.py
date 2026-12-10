import os
import subprocess

import pytest

from scripts.check_trailers import DEFAULT_BASELINE, main, offending_commits

TRAILER = "Co-authored-by: Someone <someone@example.com>"


def run(repo, *args):
    env = {
        "GIT_AUTHOR_NAME": "T", "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "T", "GIT_COMMITTER_EMAIL": "t@example.com",
        "PATH": os.environ["PATH"], "HOME": str(repo),
    }
    return subprocess.run(["git", *args], cwd=repo, env=env, check=True, capture_output=True, text=True).stdout.strip()


def commit(repo, subject, body=""):
    run(repo, "commit", "--allow-empty", "-q", "-m", subject + (f"\n\n{body}" if body else ""))
    return run(repo, "rev-parse", "--short", "HEAD")


@pytest.fixture
def repo(tmp_path, monkeypatch):
    run(tmp_path, "init", "-q")
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_default_baseline_is_the_agreed_commit():
    assert DEFAULT_BASELINE == "4669957"


def test_lists_only_commits_after_the_baseline_that_carry_the_trailer(repo):
    commit(repo, "old", TRAILER)
    baseline = commit(repo, "baseline", TRAILER)
    clean = commit(repo, "clean")
    bad = commit(repo, "bad one", "Body text.\n\n" + TRAILER.lower())
    assert offending_commits(baseline) == [f"{bad} bad one"]
    assert clean not in " ".join(offending_commits(baseline))


def test_trailer_text_in_the_middle_of_a_line_is_not_a_trailer(repo):
    base = commit(repo, "base")
    commit(repo, "mention", "We never add a Co-authored-by: line.")
    assert offending_commits(base) == []


def test_unknown_baseline_says_to_fetch_full_history(repo):
    commit(repo, "one")
    with pytest.raises(ValueError, match="fetch-depth: 0"):
        offending_commits("deadbeef")


def test_main_exit_codes_and_output(repo, capsys):
    base = commit(repo, "base")
    assert main(["x", "--baseline", base]) == 0
    bad = commit(repo, "bad", TRAILER)
    assert main(["x", "--baseline", base]) == 1
    assert capsys.readouterr().out == f"{bad} bad\n"
    assert main(["x", "--baseline", "deadbeef"]) == 2
    assert main(["x", "--nope", "1"]) == 2


def test_body_file_with_a_trailer_fails(repo, capsys):
    base = commit(repo, "base")
    body = repo / "body.md"
    body.write_text("Summary\n\n" + TRAILER + "\n", encoding="utf-8")
    assert main(["x", "--baseline", base, "--body-file", str(body)]) == 1
    assert "PR body" in capsys.readouterr().out
    body.write_text("Summary\n\nNo trailers here.\n", encoding="utf-8")
    assert main(["x", "--baseline", base, "--body-file", str(body)]) == 0
