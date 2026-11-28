import json
from pathlib import Path

import jsonschema

_SCHEMA_PATH = Path(__file__).resolve().parents[1] / "schema" / "account_record.schema.json"


def account_record_schema() -> dict:
    return json.loads(_SCHEMA_PATH.read_text(encoding="utf-8"))


def validate_account_record(record: dict) -> None:
    jsonschema.validate(instance=record, schema=account_record_schema())
