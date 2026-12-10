import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
ORDER = ["## Quickstart", "## Packs", "## How it works", "## Limits", "## FAQ", "## Contributing", "## License"]
BADGE = re.compile(r"\[!\[[^\]]*\]\(([^)]+)\)\]")


def headings(text):
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def test_readme_sections_are_in_the_front_door_order():
    found = [h for h in headings(README.read_text(encoding="utf-8")) if h in ORDER]
    assert found == ORDER


def test_readme_has_no_test_count():
    text = README.read_text(encoding="utf-8")
    assert not re.search(r"\d+ tests", text)


def test_readme_has_only_the_license_badge_and_no_numeric_badge():
    badges = BADGE.findall(README.read_text(encoding="utf-8"))
    assert len(badges) == 1
    assert "License" in badges[0]
    label = badges[0].split("/badge/")[1]
    assert not re.search(r"\d", label), label


def test_readme_does_not_state_a_skill_count():
    text = README.read_text(encoding="utf-8")
    assert not re.search(r"\b\d+\s+(loadable\s+)?skills\b", text)
