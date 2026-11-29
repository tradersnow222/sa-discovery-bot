import copy

from discovery_template import validate_account_record

_ATTENDEES = (
    "solutions_architect",
    "ai_deployment_manager",
    "customer_platform_lead",
)


def write_rollout_tracker(record: dict, items: list[dict]) -> dict:
    record = copy.deepcopy(record)
    validate_account_record(record)
    allowed = _kickoff_attendees(record)
    tracked = []
    seen: set[str] = set()
    for item in items:
        item_id = _text(item, "id")
        title = _text(item, "title")
        owner = _text(item, "owner")
        if item_id in seen:
            raise ValueError(f"duplicate rollout item: {item_id}")
        if owner not in allowed:
            raise ValueError("rollout item owner must be a kickoff attendee")
        if "status" in item and item["status"] != "open":
            raise ValueError("new rollout items start open; status updates come later")
        seen.add(item_id)
        tracked.append({"id": item_id, "title": title, "owner": owner, "status": "open"})
    record["stage"] = "rollout-tracker"
    record["stage_payloads"]["rollout-tracker"] = {
        "account_id": record["identity"]["id"],
        "account_name": record["identity"]["name"],
        "items": tracked,
    }
    validate_account_record(record)
    return record


def _kickoff_attendees(record: dict) -> set[str]:
    attendees = record["stage_payloads"]["kickoff-brief"].get("attendees", {})
    if not isinstance(attendees, dict):
        raise ValueError("rollout needs the kickoff attendees on the record")
    names = set()
    for key in _ATTENDEES:
        value = attendees.get(key, "")
        if isinstance(value, str) and value.strip():
            names.add(value.strip())
    if not names:
        raise ValueError("rollout needs the kickoff attendees on the record")
    return names


def _text(item: dict, key: str) -> str:
    value = item.get(key, "")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("each rollout item needs an id, a title, and an owner")
    return value.strip()
