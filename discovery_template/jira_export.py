import copy

from discovery_template import validate_account_record


def export_jira_issues(record: dict) -> list[dict]:
    record = copy.deepcopy(record)
    validate_account_record(record)
    items = record["stage_payloads"]["rollout-tracker"].get("items", [])
    if not isinstance(items, list) or not items:
        raise ValueError("jira export needs rollout items on the record")
    return [_issue(item) for item in items]


def _issue(item: dict) -> dict:
    if not isinstance(item, dict):
        raise ValueError("each rollout item needs a title")
    title = item.get("title", "")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("each rollout item needs a title")
    return {
        "Summary": title.strip(),
        "Issue Type": "Task",
        "Description": (
            f"Id: {item.get('id', '')}. "
            f"Owner: {item.get('owner', '')}. "
            f"Status: {item.get('status', '')}."
        ),
    }
