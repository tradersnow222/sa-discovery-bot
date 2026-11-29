import copy

from discovery_template import validate_account_record
from discovery_template.questions import QUESTIONS, QUESTIONS_BY_ID

POC_HANDOFF = (
    "Proof of concept material is field engineer handoff input. "
    "The post-sale solutions architect does not own that scorecard."
)
MISSING_FIELD_ENGINEER = (
    "No field engineer is on this record. Field engineers own pre-sale work and may already be gone."
)


def write_pre_call_brief(record: dict) -> dict:
    record = copy.deepcopy(record)
    _ensure_checklist(record)
    ask = []
    for question in QUESTIONS:
        item = {
            "id": question.id,
            "prompt": question.prompt,
            "source_label": question.source_label,
            "source_url": question.source_url,
        }
        ask.append(item)
    read = [{"statement": POC_HANDOFF, "source_label": "my read"}]
    if "field_engineer" not in record["owners"]:
        read.append({"statement": MISSING_FIELD_ENGINEER, "source_label": "my read"})
    record["stage_payloads"]["discovery"]["pre_call_brief"] = {
        "account_id": record["identity"]["id"],
        "account_name": record["identity"]["name"],
        "stage": record["stage"],
        "owners": dict(record["owners"]),
        "ask": ask,
        "read": read,
        "poc_handoff": POC_HANDOFF,
    }
    validate_account_record(record)
    return record


def capture_notes(record: dict, notes: list[dict]) -> dict:
    record = copy.deepcopy(record)
    _ensure_checklist(record)
    for note in notes:
        question = QUESTIONS_BY_ID.get(note["question_id"])
        if question is None:
            raise ValueError(f"unknown question: {note['question_id']}")
        claim = {
            "id": note.get("id") or f"claim-{question.id}",
            "statement": note["statement"],
            "source_label": note["source_label"],
        }
        if note["source_label"] != "my read":
            claim["source_url"] = question.source_url
        record["claims"].append(claim)
        item = record["stage_payloads"]["discovery"]["checklist"][question.id]
        item["status"] = "done"
        item["note"] = note["statement"]
    validate_account_record(record)
    return record


def write_gaps(record: dict) -> dict:
    record = copy.deepcopy(record)
    _ensure_checklist(record)
    checklist = record["stage_payloads"]["discovery"]["checklist"]
    record["stage_payloads"]["discovery"]["gaps"] = [
        {"question_id": question.id, "prompt": question.prompt}
        for question in QUESTIONS
        if checklist[question.id]["status"] != "done"
    ]
    validate_account_record(record)
    return record


def run_discovery(record: dict, notes: list[dict]) -> dict:
    record = write_pre_call_brief(record)
    record = capture_notes(record, notes)
    return write_gaps(record)


def _ensure_checklist(record: dict) -> None:
    discovery = record["stage_payloads"]["discovery"]
    checklist = discovery.setdefault("checklist", {})
    for question in QUESTIONS:
        checklist.setdefault(question.id, {"status": "open", "note": ""})
