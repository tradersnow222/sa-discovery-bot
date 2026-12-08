import json
from pathlib import Path

DESIGN = Path(__file__).resolve().parents[1] / "DESIGN.md"


def test_design_notes_have_no_em_dashes():
    assert "\u2014" not in DESIGN.read_text(encoding="utf-8")


def test_design_notes_cover_the_four_topics():
    text = DESIGN.read_text(encoding="utf-8")
    for heading in ("## Why skills write artifacts", "## Why two evidence labels", "## The Field Engineer boundary", "## What is deliberately not built"):
        assert heading in text


def test_design_notes_do_not_overclaim_what_the_schema_checks():
    root = DESIGN.parent
    schema = json.loads((root / "discovery_template" / "account_record.schema.json").read_text(encoding="utf-8"))
    slots = schema["properties"]["stage_payloads"]["properties"]
    assert all(slot == {"type": "object"} for slot in slots.values())
    text = DESIGN.read_text(encoding="utf-8")
    assert "A stage can only add what the schema allows" not in text
    assert "does not check what is inside a payload" in text
