import copy

from discovery_template import validate_account_record
from discovery_template.workflow import POC_HANDOFF


def write_kickoff_brief(record: dict, meeting: dict) -> dict:
    record = copy.deepcopy(record)
    validate_account_record(record)
    manager = _required_person(meeting, "ai_deployment_manager")
    lead = _required_person(meeting, "customer_platform_lead")
    claims = record["claims"]
    gaps = record["stage_payloads"]["discovery"].get("gaps", [])
    record["stage"] = "kickoff-brief"
    record["stage_payloads"]["kickoff-brief"] = {
        "account_id": record["identity"]["id"],
        "account_name": record["identity"]["name"],
        "purpose": "Post-sale deployment kickoff.",
        "attendees": {
            "solutions_architect": record["owners"]["solutions_architect"],
            "ai_deployment_manager": manager,
            "customer_platform_lead": lead,
        },
        "sourced_claims": [dict(claim) for claim in claims if claim["source_label"] != "my read"],
        "my_read": [dict(claim) for claim in claims if claim["source_label"] == "my read"],
        "open_gaps": [dict(gap) for gap in gaps],
        "poc_handoff": POC_HANDOFF,
    }
    validate_account_record(record)
    return record


def _required_person(meeting: dict, key: str) -> str:
    value = meeting.get(key, "")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("kickoff needs an AI deployment manager and a customer platform lead")
    return value.strip()
