import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PERSON_KEYS = "solutions_architect|field_engineer|ai_deployment_manager|customer_platform_lead|owner"
PERSON = re.compile(rf"""["']({PERSON_KEYS})["']\s*:\s*["']([^"']*)["']""")
COMPANY = re.compile(r"""["'](?:account_)?name["']\s*:\s*["']([^"']*)["']""")
HEADER_COMPANY = re.compile(r"^Account: [a-z0-9-]+ \(([^)]+)\)$", re.M)
PLACEHOLDER = re.compile(r"^[a-z0-9-]*$")


def scanned_files():
    files = sorted((ROOT / "samples").glob("*.json")) + sorted((ROOT / "evals").glob("*.json")) + sorted((ROOT / "evals" / "triggers").glob("*.json"))
    files += sorted((ROOT / "tests").glob("test_*.py")) + sorted((ROOT / "examples").glob("**/*.md"))
    files += sorted((ROOT / "packs").glob("**/*.md"))
    return [f for f in files if f.name not in {"made-up-names.json", Path(__file__).name}]


def unknown_names(registry, files=None):
    found = []
    for path in files if files is not None else scanned_files():
        text = path.read_text(encoding="utf-8")
        people = [value for _, value in PERSON.findall(text)]
        companies = COMPANY.findall(text) + HEADER_COMPANY.findall(text)
        for kind, values in (("people", people), ("companies", companies)):
            for value in values:
                value = value.strip()
                if value and not PLACEHOLDER.match(value) and value not in registry[kind]:
                    found.append(f"{path.name}: {value}")
    return found


def test_every_sample_name_is_in_the_made_up_registry():
    registry = json.loads((ROOT / "samples" / "made-up-names.json").read_text(encoding="utf-8"))
    assert unknown_names(registry) == []


def test_registry_flags_a_name_it_does_not_know(tmp_path):
    sample = tmp_path / "sample.json"
    sample.write_text('{"owner": "Ida Vell", "name": "Tern Mill", "field_engineer": "owner-fe"}')
    registry = {"people": [], "companies": ["Tern Mill"]}
    assert unknown_names(registry, [sample]) == ["sample.json: Ida Vell"]


def test_scan_reads_account_name_and_example_headers(tmp_path):
    record = tmp_path / "brief.py"
    record.write_text('{"account_name": "Tern Mill"}')
    example = tmp_path / "note.md"
    example.write_text("# Note\n\nAccount: gull-row (Gull Row Freight)\n")
    registry = {"people": [], "companies": []}
    assert unknown_names(registry, [record, example]) == ["brief.py: Tern Mill", "note.md: Gull Row Freight"]
