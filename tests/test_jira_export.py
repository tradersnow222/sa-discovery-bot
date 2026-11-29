import json
from pathlib import Path

import pytest

from discovery_template.jira_export import export_jira_issues

ROOT = Path(__file__).resolve().parents[1]
ITEM = {
    "id": "identity-cutover",
    "title": "Finish the identity provider cutover",
    "owner": "Quinn Adler",
    "status": "open",
}


def load_sample(name: str) -> dict:
    return json.loads((ROOT / "samples" / name).read_text(encoding="utf-8"))


def test_export_reads_rollout_items_and_leaves_the_record():
    record = load_sample("harbor-pine.json")
    record["stage_payloads"]["rollout-tracker"] = {"items": [dict(ITEM)]}
    before = json.loads(json.dumps(record))
    issues = export_jira_issues(record)
    assert issues == [
        {
            "Summary": "Finish the identity provider cutover",
            "Issue Type": "Task",
            "Description": "Id: identity-cutover. Owner: Quinn Adler. Status: open.",
        }
    ]
    assert record == before


def test_export_refuses_bad_input():
    with pytest.raises(ValueError, match="jira export needs rollout items on the record"):
        export_jira_issues(load_sample("harbor-pine.json"))
    record = load_sample("harbor-pine.json")
    record["stage_payloads"]["rollout-tracker"] = {
        "items": [{"id": "identity-cutover", "owner": "Quinn Adler", "status": "open"}]
    }
    with pytest.raises(ValueError, match="each rollout item needs a title"):
        export_jira_issues(record)
    assert record["stage"] == "discovery"
    assert record["stage_payloads"]["rollout-tracker"]["items"][0]["id"] == "identity-cutover"
