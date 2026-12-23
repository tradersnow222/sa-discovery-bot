import json
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

from discovery_template import validate_account_record
from discovery_template.questions import QUESTIONS, SCOPING_BEATS
from discovery_template.workflow import capture_notes, run_discovery, write_pre_call_brief

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_IDS = {
    "trust-center",
    "sso",
    "scim",
    "org-teams-groups",
    "git-host",
    "mdm-allowed-team-ids",
    "usage-alerts",
    "privacy-mode",
    "cloud-agent-storage",
    "model-retention",
    "analytics",
    "ai-code-tracking",
}


def load_sample(name: str) -> dict:
    return json.loads((ROOT / "samples" / name).read_text(encoding="utf-8"))


def test_question_bank_covers_sourced_topics():
    ids = {question.id for question in QUESTIONS}
    assert REQUIRED_IDS <= ids
    for question in QUESTIONS:
        assert question.source_url.startswith("https://")
        assert question.source_label != "my read"
        assert "Cursor" not in question.prompt
        assert "SpaceXAI" not in question.prompt
        assert "Cursor SA" not in question.prompt


def test_samples_are_valid_with_and_without_field_engineer():
    harbor = load_sample("harbor-pine.json")
    cedar = load_sample("cedar-lane.json")
    assert "field_engineer" not in harbor["owners"]
    assert cedar["owners"]["field_engineer"]
    validate_account_record(harbor)
    validate_account_record(cedar)


def test_discovery_flow_links_sources_and_leaves_poc_untouched():
    original = load_sample("harbor-pine.json")
    notes = json.loads((ROOT / "samples" / "harbor-pine-notes.json").read_text(encoding="utf-8"))
    updated = run_discovery(original, notes)
    discovery = updated["stage_payloads"]["discovery"]
    assert updated["stage_payloads"]["poc-scorecard"] == {}
    assert {item["question_id"] for item in discovery["gaps"]} == (REQUIRED_IDS - {
        "trust-center",
        "sso",
        "privacy-mode",
    }) | {beat.id for beat in SCOPING_BEATS}
    assert list(discovery["scoping"]) == [beat.id for beat in SCOPING_BEATS]
    assert all(item["status"] == "open" and item["note"] == "" for item in discovery["scoping"].values())
    assert all(claim["source_url"].startswith("https://") for claim in updated["claims"])
    assert all(item["source_label"] == "my read" and "source_url" not in item for item in discovery["pre_call_brief"]["read"])
    gap_ids = {item["question_id"] for item in discovery["gaps"]}
    assert "field-engineer" not in gap_ids


def test_my_read_note_is_not_given_a_guide_link():
    record = write_pre_call_brief(load_sample("harbor-pine.json"))
    updated = capture_notes(
        record,
        [
            {
                "question_id": "scim",
                "statement": "I am guessing they will skip SCIM.",
                "source_label": "my read",
            }
        ],
    )
    claim = updated["claims"][-1]
    assert claim["source_label"] == "my read"
    assert "source_url" not in claim


def test_a_scoping_note_is_captured_and_unanswered_beats_stay_gaps():
    notes = [
        {
            "question_id": "playback",
            "statement": "The weekly review pack is often late.",
            "source_label": "discovery-call",
        }
    ]
    updated = run_discovery(load_sample("harbor-pine.json"), notes)
    scoping = updated["stage_payloads"]["discovery"]["scoping"]
    gap_ids = {item["question_id"] for item in updated["stage_payloads"]["discovery"]["gaps"]}
    assert scoping["playback"] == {"status": "done", "note": "The weekly review pack is often late."}
    assert "playback" not in gap_ids
    for beat_id in ("questions-first", "process-map", "success-number"):
        assert scoping[beat_id] == {"status": "open", "note": ""}
        assert beat_id in gap_ids
    playback = next(claim for claim in updated["claims"] if claim["id"] == "claim-playback")
    assert playback["statement"] == "The weekly review pack is often late."
    assert "source_url" not in playback


def test_unknown_question_is_rejected():
    record = load_sample("harbor-pine.json")
    with pytest.raises(ValueError):
        capture_notes(record, [{"question_id": "not-a-question", "statement": "nope", "source_label": "discovery-call"}])


def _bash_blocks(text: str) -> list[str]:
    blocks = []
    collecting = False
    kind = ""
    buf: list[str] = []
    for line in text.splitlines():
        if line.startswith("```"):
            if not collecting:
                collecting = True
                kind = line[3:].strip()
                buf = []
            else:
                if kind == "bash":
                    blocks.append("\n".join(buf))
                collecting = False
        elif collecting:
            buf.append(line)
    return blocks


def _is_setup_line(line: str) -> bool:
    text = line.strip()
    if text.startswith("python3 -m venv") or text.startswith("python -m venv"):
        return True
    if "activate" in text and text.startswith("."):
        return True
    if text.startswith("pip ") or " -m pip " in f" {text}":
        return True
    return False


def _command(line: str) -> list[str]:
    parts = shlex.split(line)
    if parts and parts[0] in {"python", "python3"}:
        parts[0] = sys.executable
    return parts


def test_quickstart_sample_flow():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Cursor" not in readme
    assert "SpaceXAI" not in readme
    assert "—" not in readme
    commands = [
        _command(line)
        for block in _bash_blocks(readme)
        for line in block.splitlines()
        if line.strip() and not _is_setup_line(line)
    ]
    assert commands
    assert all(command[0] == sys.executable for command in commands)
    for command in commands:
        subprocess.run(command, cwd=ROOT, check=True)
    written = json.loads((ROOT / "out" / "harbor-pine.json").read_text(encoding="utf-8"))
    validate_account_record(written)
    assert written["stage_payloads"]["poc-scorecard"] == {}
    discovery = written["stage_payloads"]["discovery"]
    assert discovery["gaps"]
    assert list(discovery["scoping"]) == [beat.id for beat in SCOPING_BEATS]
    gap_ids = {item["question_id"] for item in discovery["gaps"]}
    for beat in SCOPING_BEATS:
        assert discovery["scoping"][beat.id] == {"status": "open", "note": ""}
        assert beat.id in gap_ids
    assert "field_engineer" not in written["owners"]
