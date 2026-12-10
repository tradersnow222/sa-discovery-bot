import json
from pathlib import Path

import pytest

from discovery_template import validate_account_record
from discovery_template.adoption import write_adoption_monitor
from discovery_template.kickoff import write_kickoff_brief
from discovery_template.rollout import write_rollout_tracker

ROOT = Path(__file__).resolve().parents[1]
MEETING = {
    "ai_deployment_manager": "Willa Brent",
    "customer_platform_lead": "Nim Quorley",
}


def load_sample(name: str) -> dict:
    return json.loads((ROOT / "samples" / name).read_text(encoding="utf-8"))


def rolled_out() -> dict:
    record = write_kickoff_brief(load_sample("harbor-pine.json"), MEETING)
    return write_rollout_tracker(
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


def test_adoption_monitor_writes_readings_and_leaves_other_stages():
    record = rolled_out()
    record["stage_payloads"]["poc-scorecard"] = {"summary": "field engineer handoff marker"}
    updated = write_adoption_monitor(
        record,
        [
            {
                "id": "identity-cutover",
                "state": "in-use",
                "note": "The identity provider cutover is in daily use.",
            },
            {
                "id": "admin-walkthrough",
                "state": "not-in-use",
                "note": "The platform lead has not finished the admin walkthrough.",
            },
        ],
    )

    assert record["stage"] == "rollout-tracker"
    monitor = updated["stage_payloads"]["adoption-monitor"]
    assert updated["stage"] == "adoption-monitor"
    assert monitor["account_id"] == "harbor-pine"
    assert monitor["readings"] == [
        {
            "id": "identity-cutover",
            "state": "in-use",
            "note": "The identity provider cutover is in daily use.",
        },
        {
            "id": "admin-walkthrough",
            "state": "not-in-use",
            "note": "The platform lead has not finished the admin walkthrough.",
        },
    ]
    assert updated["stage_payloads"]["rollout-tracker"] == record["stage_payloads"]["rollout-tracker"]
    assert updated["stage_payloads"]["poc-scorecard"] == {"summary": "field engineer handoff marker"}
    assert updated["stage_payloads"]["business-review"] == {}
    assert "field engineer handoff marker" not in json.dumps(monitor)
    validate_account_record(updated)

    empty = write_adoption_monitor(record, [])
    assert empty["stage_payloads"]["adoption-monitor"]["readings"] == []
    assert empty["stage_payloads"]["rollout-tracker"]["items"] == record["stage_payloads"]["rollout-tracker"]["items"]


def test_adoption_refuses_bad_input():
    record = rolled_out()
    with pytest.raises(ValueError, match="adoption state must be in-use or not-in-use"):
        write_adoption_monitor(
            record,
            [{"id": "identity-cutover", "state": "done", "note": "Do not rewrite this."}],
        )
    with pytest.raises(ValueError, match="adoption state must be in-use or not-in-use"):
        write_adoption_monitor(
            record,
            [{"id": "identity-cutover", "note": "Missing state."}],
        )
    with pytest.raises(ValueError, match="unknown rollout item: not-a-item"):
        write_adoption_monitor(
            record,
            [{"id": "not-a-item", "state": "in-use", "note": "Nope."}],
        )
    with pytest.raises(ValueError, match="adoption needs rollout items on the record"):
        write_adoption_monitor(load_sample("harbor-pine.json"), [])
    assert record["stage"] == "rollout-tracker"
    assert record["stage_payloads"]["adoption-monitor"] == {}
    assert record["stage_payloads"]["rollout-tracker"]["items"][0]["status"] == "open"


def test_adoption_keeps_a_partial_set_of_readings_and_adds_nothing_for_the_rest():
    record = rolled_out()
    updated = write_adoption_monitor(
        record,
        [{"id": "identity-cutover", "state": "in-use", "note": "The cutover is in daily use."}],
    )
    readings = updated["stage_payloads"]["adoption-monitor"]["readings"]
    assert [r["id"] for r in readings] == ["identity-cutover"]
    rollout_ids = {i["id"] for i in record["stage_payloads"]["rollout-tracker"]["items"]}
    assert rollout_ids - {r["id"] for r in readings} == {"admin-walkthrough"}
    assert updated["stage_payloads"]["rollout-tracker"] == record["stage_payloads"]["rollout-tracker"]
    validate_account_record(updated)
