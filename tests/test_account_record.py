import os
import subprocess
import sys
from pathlib import Path

import jsonschema
import pytest

from discovery_template import validate_account_record
from discovery_template.__main__ import output_path


def valid_record() -> dict:
    return {
        "schema_version": 1,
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


def test_field_engineer_is_optional():
    record = valid_record()
    del record["owners"]["field_engineer"]
    validate_account_record(record)


def test_traversal_id_is_rejected(tmp_path, monkeypatch):
    record = valid_record()
    record["identity"]["id"] = "../../.config/foo"
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(record)
    monkeypatch.chdir(tmp_path)
    with pytest.raises(ValueError):
        output_path("../../.config/foo")


def test_blank_field_engineer_is_rejected():
    record = valid_record()
    record["owners"]["field_engineer"] = ""
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(record)


def test_invalid_account_record_is_rejected():
    missing_source = valid_record()
    del missing_source["claims"][0]["source_label"]
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(missing_source)

    bad_payload = valid_record()
    bad_payload["stage_payloads"]["discovery"] = []
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(bad_payload)

    wrong_version = valid_record()
    wrong_version["schema_version"] = 2
    with pytest.raises(jsonschema.ValidationError):
        validate_account_record(wrong_version)


def test_non_editable_install_loads_schema(tmp_path):
    repo = Path(__file__).resolve().parents[1]
    target = tmp_path / "install"
    subprocess.run(
        [sys.executable, "-m", "pip", "install", "--target", str(target), "--no-deps", str(repo)],
        check=True,
        capture_output=True,
        text=True,
    )
    script = """
import discovery_template
from pathlib import Path
from discovery_template import account_record_schema
assert Path(discovery_template.__file__).resolve().is_relative_to(Path(%r))
schema = account_record_schema()
assert schema["properties"]["schema_version"]["const"] == 1
""" % str(target)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(target)
    subprocess.run(
        [sys.executable, "-c", script],
        check=True,
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
    )
