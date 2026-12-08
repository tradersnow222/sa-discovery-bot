from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_license_is_mit_and_linked_from_readme():
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert license_text.startswith("MIT License")
    assert "Permission is hereby granted, free of charge" in license_text
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "[LICENSE](LICENSE)" in readme


def test_notice_keeps_the_affiliation_sentence():
    notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8")
    assert "Not affiliated with Cursor or SpaceXAI." in notice
