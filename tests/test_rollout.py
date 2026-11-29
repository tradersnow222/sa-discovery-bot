import json
from pathlib import Path

import pytest

from discovery_template import validate_account_record
from discovery_template.kickoff import write_kickoff_brief
from discovery_template.rollout import write_rollout_tracker

ROOT = Path(__file__).resolve().parents[1]
MEETING = {
    "ai_deployment_manager": "Willa Brent",
    "customer_platform_lead": "Nim Quorley",
}


def load_sample(name: str) -> dict:
    return json.loads((ROOT / "samples" / name).read_text(encoding="utf-8"))


def test_rollout_tracker_writes_open_items_and_leaves_other_stages():
    record = write_kickoff_brief(load_sample("harbor-pine.json"), MEETING)
    record["stage_payloads"]["poc-scorecard"] = {"summary": "field engineer handoff marker"}
    updated = write_rollout_tracker(
        record,
        [
            {
                "id": "identity-cutover",
                "title": "Finish the identity provider cutover",
                "owner": "Quinn Adler",
            },
            {
                "id": "admin-walkthrough",
                "title": "Walk the platform lead through admin setup",
                "owner": "Willa Brent",
            },
        ],
    )

    assert record["stage"] == "kickoff-brief"
    tracker = updated["stage_payloads"]["rollout-tracker"]
    assert updated["stage"] == "rollout-tracker"
    assert tracker["account_id"] == "harbor-pine"
    assert tracker["items"] == [
        {
            "id": "identity-cutover",
            "title": "Finish the identity provider cutover",
            "owner": "Quinn Adler",
            "status": "open",
        },
        {
            "id": "admin-walkthrough",
            "title": "Walk the platform lead through admin setup",
            "owner": "Willa Brent",
            "status": "open",
        },
    ]
    assert updated["stage_payloads"]["kickoff-brief"] == record["stage_payloads"]["kickoff-brief"]
    assert updated["stage_payloads"]["poc-scorecard"] == {"summary": "field engineer handoff marker"}
    assert updated["stage_payloads"]["adoption-monitor"] == {}
    assert updated["stage_payloads"]["business-review"] == {}
    assert updated["owners"] == record["owners"]
    assert updated["claims"] == record["claims"]
    assert "field engineer handoff marker" not in json.dumps(tracker)
    validate_account_record(updated)


def test_rollout_owner_must_be_a_kickoff_attendee():
    record = write_kickoff_brief(load_sample("cedar-lane.json"), MEETING)
    with pytest.raises(ValueError):
        write_rollout_tracker(
            record,
            [{"id": "side-task", "title": "Ask the field engineer", "owner": "Rowan Hale"}],
        )
    assert record["stage"] == "kickoff-brief"
    assert record["stage_payloads"]["rollout-tracker"] == {}
    assert record["owners"]["field_engineer"] == "Rowan Hale"


def test_rollout_requires_attendees_and_real_items():
    with pytest.raises(ValueError):
        write_rollout_tracker(load_sample("harbor-pine.json"), [])
    record = write_kickoff_brief(load_sample("harbor-pine.json"), MEETING)
    with pytest.raises(ValueError):
        write_rollout_tracker(record, [{"id": " ", "title": "Missing id", "owner": "Nim Quorley"}])
    with pytest.raises(ValueError):
        write_rollout_tracker(
            record,
            [
                {"id": "same", "title": "First", "owner": "Nim Quorley"},
                {"id": "same", "title": "Second", "owner": "Quinn Adler"},
            ],
        )
    with pytest.raises(ValueError, match="new rollout items start open; status updates come later"):
        write_rollout_tracker(
            record,
            [
                {
                    "id": "identity-cutover",
                    "title": "Finish the identity provider cutover",
                    "owner": "Quinn Adler",
                    "status": "done",
                }
            ],
        )
