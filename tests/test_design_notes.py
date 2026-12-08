from pathlib import Path

DESIGN = Path(__file__).resolve().parents[1] / "DESIGN.md"


def test_design_notes_have_no_em_dashes():
    assert "\u2014" not in DESIGN.read_text(encoding="utf-8")


def test_design_notes_cover_the_four_topics():
    text = DESIGN.read_text(encoding="utf-8")
    for heading in ("## Why skills write artifacts", "## Why two evidence labels", "## The Field Engineer boundary", "## What is deliberately not built"):
        assert heading in text
