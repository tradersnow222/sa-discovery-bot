import json
from pathlib import Path

from discovery_template import validate_account_record
from discovery_template.workflow import run_discovery

ROOT = Path(__file__).resolve().parents[1]
CASES = (
    "pinetar-gate.json",
    "kilnwick-depot.json",
    "fennel-vault.json",
)


def score_case(case: dict) -> tuple[float, list[str]]:
    updated = run_discovery(case["account"], case["notes"])
    validate_account_record(updated)
    claims = {claim["id"]: claim for claim in updated["claims"]}
    gaps = [item["question_id"] for item in updated["stage_payloads"]["discovery"]["gaps"]]
    expect = case["expect"]
    checks: list[tuple[bool, str]] = []

    def check(ok: bool, detail: str) -> None:
        checks.append((ok, detail))

    expected_ids = set(expect["sourced_claim_ids"]) | set(expect["my_read_claim_ids"])
    check(set(claims) == expected_ids, "claim ids")
    for claim_id in expect["sourced_claim_ids"]:
        claim = claims.get(claim_id, {})
        linked = claim.get("source_label") != "my read" and str(claim.get("source_url", "")).startswith("https://")
        check(linked, f"sourced {claim_id}")
    for claim_id in expect["my_read_claim_ids"]:
        claim = claims.get(claim_id, {})
        inferred = claim.get("source_label") == "my read" and "source_url" not in claim
        check(inferred, f"my read {claim_id}")
    check(gaps == expect["gap_ids"], "gaps")
    check(updated["stage_payloads"]["poc-scorecard"] == {}, "poc scorecard")
    passed = sum(1 for ok, _ in checks if ok)
    misses = [detail for ok, detail in checks if not ok]
    return passed / len(checks), misses


def test_fake_accounts_score_perfect():
    paths = sorted((ROOT / "evals").glob("*.json"))
    assert [path.name for path in paths] == sorted(CASES)
    for name in CASES:
        case = json.loads((ROOT / "evals" / name).read_text(encoding="utf-8"))
        points, misses = score_case(case)
        assert points == 1.0, f"{name} scored {points:.2f}: {misses}"
