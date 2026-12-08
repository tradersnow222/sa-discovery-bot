import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PERSON_KEYS = "solutions_architect|field_engineer|ai_deployment_manager|customer_platform_lead|owner"
PERSON = re.compile(rf"""["']({PERSON_KEYS})["']\s*:\s*["']([^"']*)["']""")
COMPANY = re.compile(r"""["']name["']\s*:\s*["']([^"']*)["']""")
PLACEHOLDER = re.compile(r"^[a-z0-9-]*$")


def scanned_files():
    files = sorted((ROOT / "samples").glob("*.json")) + sorted((ROOT / "evals").glob("*.json"))
    files += sorted((ROOT / "tests").glob("test_*.py"))
    return [f for f in files if f.name not in {"made-up-names.json", Path(__file__).name}]


def unknown_names(registry, files=None):
    found = []
    for path in files if files is not None else scanned_files():
        text = path.read_text(encoding="utf-8")
        people = [value for _, value in PERSON.findall(text)]
        for kind, values in (("people", people), ("companies", COMPANY.findall(text))):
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
