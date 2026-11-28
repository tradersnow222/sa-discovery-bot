import jsonschema
import pytest

from discovery_template import validate_account_record


def valid_record() -> dict:
    return {
        "identity": {"id": "acct-1", "name": "account-1"},
        "stage": "kickoff-brief",
        "owners": {
            "solutions_architect": "owner-sa",
            "field_engineer": "owner-fe",
        },
        "claims": [
            {
                "id": "claim-1",
                "statement": "stated requirement",
                "source_label": "interview",
            }
        ],
        "stage_payloads": {
            "discovery": {},
            "poc-scorecard": {},
            "kickoff-brief": {},
            "rollout-tracker": {},
            "adoption-monitor": {},
            "business-review": {},
        },
    }


def test_valid_account_record_is_accepted():
    validate_account_record(valid_record())


def test_invalid_account_record_is_rejected():
    missing_source = valid_record()
    del missing_source["claims"][0]["source_label"]
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(missing_source)

    bad_payload = valid_record()
    bad_payload["stage_payloads"]["discovery"] = []
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(bad_payload)
