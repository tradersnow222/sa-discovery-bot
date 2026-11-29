import json
from importlib.resources import files

import jsonschema


def account_record_schema() -> dict:
    text = files("discovery_template").joinpath("account_record.schema.json").read_text(encoding="utf-8")
    return json.loads(text)


def validate_account_record(record: dict) -> None:
    jsonschema.validate(instance=record, schema=account_record_schema())
