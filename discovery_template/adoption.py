import copy

from discovery_template import validate_account_record

_STATES = {"in-use", "not-in-use"}


def write_adoption_monitor(record: dict, readings: list[dict]) -> dict:
    record = copy.deepcopy(record)
    validate_account_record(record)
    known = _rollout_ids(record)
    tracked = []
    seen: set[str] = set()
    for reading in readings:
        item_id = _text(reading, "id")
        note = _text(reading, "note")
        if item_id not in known:
            raise ValueError(f"unknown rollout item: {item_id}")
        if item_id in seen:
            raise ValueError(f"duplicate adoption reading: {item_id}")
        state = reading.get("state")
        if state not in _STATES:
            raise ValueError("adoption state must be in-use or not-in-use")
        seen.add(item_id)
        tracked.append({"id": item_id, "state": state, "note": note})
    record["stage"] = "adoption-monitor"
    record["stage_payloads"]["adoption-monitor"] = {
        "account_id": record["identity"]["id"],
        "account_name": record["identity"]["name"],
        "readings": tracked,
    }
    validate_account_record(record)
    return record


def _rollout_ids(record: dict) -> set[str]:
    items = record["stage_payloads"]["rollout-tracker"].get("items", [])
    if not items:
        raise ValueError("adoption needs rollout items on the record")
    return {item["id"] for item in items}


def _text(reading: dict, key: str) -> str:
    value = reading.get(key, "")
    if not isinstance(value, str) or not value.strip():
        raise ValueError("each adoption reading needs an id and a note")
    return value.strip()
