from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "CONTRIBUTING.md",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/field-report.md",
]


def test_contribution_files_exist_without_em_dashes():
    for name in FILES:
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "\u2014" not in text, name


def test_pr_template_has_overlap_names_and_trailer_lines():
    checklist = [
        line.lower()
        for line in (ROOT / FILES[1]).read_text(encoding="utf-8").splitlines()
        if line.startswith("- [ ]")
    ]
    for word in ("overlap", "made up", "co-authored-by"):
        assert any(word in line for line in checklist), word


def test_field_report_asks_for_the_case_without_customer_data():
    text = (ROOT / FILES[2]).read_text(encoding="utf-8")
    for heading in ("## Inputs", "## Expected", "## Observed", "## Limits"):
        assert heading in text
    assert "Do not include customer data" in text


def test_field_report_applies_the_field_report_label():
    front = (ROOT / FILES[2]).read_text(encoding="utf-8").split("---", 2)[1]
    assert "labels: field-report" in front.splitlines()
