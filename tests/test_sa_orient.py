import json
from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-core" / "skills" / "sa-orient" / "SKILL.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "sa-orient.md"


def test_sa_orient_passes_the_format_and_example_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_routing_table_covers_every_stage_in_the_schema():
    schema = json.loads((ROOT / "discovery_template" / "account_record.schema.json").read_text(encoding="utf-8"))
    rows = [line for line in SKILL.read_text(encoding="utf-8").splitlines() if line.startswith("| `")]
    routed = {line.split("`")[1] for line in rows}
    assert routed == set(schema["properties"]["stage"]["enum"])
