import json
from pathlib import Path

import pytest

from discovery_template import validate_account_record
from discovery_template.kickoff import write_kickoff_brief
from discovery_template.workflow import run_discovery

ROOT = Path(__file__).resolve().parents[1]
MEETING = {
    "ai_deployment_manager": "Willa Brent",
    "customer_platform_lead": "Nim Quorley",
}


def load_sample(name: str) -> dict:
    return json.loads((ROOT / "samples" / name).read_text(encoding="utf-8"))


def test_kickoff_brief_writes_attendees_and_leaves_other_stages():
    notes = json.loads((ROOT / "samples" / "harbor-pine-notes.json").read_text(encoding="utf-8"))
    notes.append(
        {
            "question_id": "scim",
            "statement": "I am guessing SCIM can wait.",
            "source_label": "my read",
        }
    )
    record = run_discovery(load_sample("harbor-pine.json"), notes)
    record["stage_payloads"]["poc-scorecard"] = {"summary": "field engineer handoff marker"}
    updated = write_kickoff_brief(record, MEETING)

    assert record["stage"] == "discovery"
    assert updated["stage"] == "kickoff-brief"
    assert updated["owners"] == record["owners"]
    assert updated["claims"] == record["claims"]
    assert updated["stage_payloads"]["discovery"] == record["stage_payloads"]["discovery"]
    assert updated["stage_payloads"]["poc-scorecard"] == {"summary": "field engineer handoff marker"}
    assert updated["stage_payloads"]["rollout-tracker"] == {}
    assert updated["stage_payloads"]["adoption-monitor"] == {}
    assert updated["stage_payloads"]["business-review"] == {}

    brief = updated["stage_payloads"]["kickoff-brief"]
    assert brief["purpose"] == "Post-sale deployment kickoff."
    assert brief["attendees"] == {
        "solutions_architect": "Quinn Adler",
        "ai_deployment_manager": "Willa Brent",
        "customer_platform_lead": "Nim Quorley",
    }
    assert [claim["source_label"] for claim in brief["sourced_claims"]] == ["discovery-call"] * 3
    assert all(claim["source_url"].startswith("https://") for claim in brief["sourced_claims"])
    assert brief["my_read"] == [
        {
            "id": "claim-scim",
            "statement": "I am guessing SCIM can wait.",
            "source_label": "my read",
        }
    ]
    assert brief["open_gaps"] == record["stage_payloads"]["discovery"]["gaps"]
    assert "field engineer handoff marker" not in json.dumps(brief)
    validate_account_record(updated)


def test_field_engineer_stays_off_the_kickoff():
    record = load_sample("cedar-lane.json")
    record["stage_payloads"]["poc-scorecard"] = {"note": "leave this"}
    updated = write_kickoff_brief(record, MEETING)
    attendees = updated["stage_payloads"]["kickoff-brief"]["attendees"]
    assert attendees["solutions_architect"] == "Blake Merrow"
    assert "Rowan Hale" not in attendees.values()
    assert updated["owners"]["field_engineer"] == "Rowan Hale"
    assert updated["stage_payloads"]["poc-scorecard"] == {"note": "leave this"}
    assert updated["stage_payloads"]["rollout-tracker"] == {}
    assert updated["stage_payloads"]["kickoff-brief"]["sourced_claims"] == []
    assert updated["stage_payloads"]["kickoff-brief"]["open_gaps"] == []


def test_kickoff_requires_both_meeting_roles():
    record = load_sample("harbor-pine.json")
    with pytest.raises(ValueError):
        write_kickoff_brief(record, {"ai_deployment_manager": "Willa Brent"})
    with pytest.raises(ValueError):
        write_kickoff_brief(record, {"ai_deployment_manager": " ", "customer_platform_lead": "Nim Quorley"})
