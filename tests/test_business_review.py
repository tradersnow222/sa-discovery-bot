import json
from pathlib import Path

import pytest

from discovery_template import validate_account_record
from discovery_template.business_review import write_business_review

ROOT = Path(__file__).resolve().parents[1]
READING = {
    "id": "identity-cutover",
    "state": "in-use",
    "note": "The identity provider cutover is in daily use.",
}


def load_sample(name: str) -> dict:
    return json.loads((ROOT / "samples" / name).read_text(encoding="utf-8"))


def with_readings(readings: list[dict]) -> dict:
    record = load_sample("harbor-pine.json")
    record["stage_payloads"]["adoption-monitor"] = {"readings": readings}
    record["stage_payloads"]["poc-scorecard"] = {"summary": "field engineer handoff marker"}
    return record


def test_business_review_reads_adoption_and_leaves_other_stages():
    record = with_readings([READING])
    updated = write_business_review(record, "  The cutover is in daily use.  ")

    assert record["stage"] == "discovery"
    review = updated["stage_payloads"]["business-review"]
    assert updated["stage"] == "business-review"
    assert review == {
        "account_id": "harbor-pine",
        "account_name": "Harbor Pine Supply",
        "summary": "The cutover is in daily use.",
        "readings": [READING],
    }
    assert updated["stage_payloads"]["adoption-monitor"] == {"readings": [READING]}
    assert updated["stage_payloads"]["poc-scorecard"] == {"summary": "field engineer handoff marker"}
    assert updated["stage_payloads"]["rollout-tracker"] == {}
    assert "field engineer handoff marker" not in json.dumps(review)
    validate_account_record(updated)


def test_business_review_refuses_bad_input():
    record = with_readings([READING])
    with pytest.raises(ValueError, match="business review needs adoption readings on the record"):
        write_business_review(load_sample("harbor-pine.json"), "The cutover is in daily use.")
    with pytest.raises(ValueError, match="business review needs a summary"):
        write_business_review(record, "  ")
    assert record["stage"] == "discovery"
    assert record["stage_payloads"]["business-review"] == {}
