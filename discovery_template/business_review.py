import copy

from discovery_template import validate_account_record


def write_business_review(record: dict, summary: str) -> dict:
    record = copy.deepcopy(record)
    validate_account_record(record)
    readings = record["stage_payloads"]["adoption-monitor"].get("readings", [])
    if not isinstance(readings, list) or not readings:
        raise ValueError("business review needs adoption readings on the record")
    if not isinstance(summary, str) or not summary.strip():
        raise ValueError("business review needs a summary")
    record["stage"] = "business-review"
    record["stage_payloads"]["business-review"] = {
        "account_id": record["identity"]["id"],
        "account_name": record["identity"]["name"],
        "summary": summary.strip(),
        "readings": [dict(reading) for reading in readings],
    }
    validate_account_record(record)
    return record
