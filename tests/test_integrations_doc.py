from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / "docs" / "integrations.md"


def test_integrations_guide_states_what_has_not_been_tried():
    text = DOC.read_text(encoding="utf-8")
    untried = text.split("## What has not been tried", 1)[1]
    assert "Cursor editor" in untried
    assert "untested" in untried
    assert "\u2014" not in text
