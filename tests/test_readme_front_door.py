import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
ORDER = ["## Quickstart", "## Packs", "## How it works", "## Limits", "## FAQ", "## Contributing", "## License"]
LINKED_BADGE = re.compile(r"\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)")
IMAGE = re.compile(r"!\[[^\]]*\]\([^)]+\)")
NUMBER_WORDS = (
    "zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
    "seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|dozen"
)
COUNT_NOUNS = r"(?:passing\s+|failing\s+)?(?:tests?|skills?|packs?)"
COUNT = re.compile(
    rf"\b(?:\d[\d,]*|(?:{NUMBER_WORDS})(?:[- ](?:{NUMBER_WORDS}))*)\s+(?:loadable\s+)?{COUNT_NOUNS}\b",
    re.I,
)


def headings(text):
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def counts(text):
    return [m.group(0) for m in COUNT.finditer(text)]


def badge_problems(text):
    images = IMAGE.findall(text)
    linked = LINKED_BADGE.findall(text)
    found = []
    if len(images) != len(linked):
        found.append("a badge image has no link")
    if len(linked) != 1:
        found.append(f"expected one badge, found {len(linked)}")
    for alt, image, _link in linked:
        if "License" not in alt:
            found.append(f"not the license badge: {alt}")
        if re.search(r"\d", image.split("/badge/")[-1]):
            found.append(f"numeric badge: {image}")
    return found


IDENTITY = (
    "SA Discovery Bot is an open toolkit that helps solutions architects and "
    "deployment teams scope a customer problem and carry an account from "
    "discovery through rollout."
)
WALKTHROUGH = "## Sample walkthrough"
BEATS = ["### Questions first", "### Playback", "### Process map", "### A success number"]
QUESTIONS = [
    "Who starts it?",
    "What does done look like?",
    "What goes wrong today?",
    "Who says yes?",
    "What number proves it is better?",
]


def test_readme_sections_are_in_the_front_door_order():
    found = [h for h in headings(README.read_text(encoding="utf-8")) if h in ORDER]
    assert found == ORDER


def test_readme_opens_with_a_made_up_discovery_walkthrough():
    text = README.read_text(encoding="utf-8")
    title_at = text.find("# SA Discovery Bot")
    identity_at = text.find(IDENTITY)
    walk_at = text.find(WALKTHROUGH)
    quick_at = text.find("## Quickstart")
    assert 0 <= title_at < identity_at < walk_at < quick_at
    section = text[walk_at:quick_at]
    assert "made-up sample" in section.lower()
    assert "Harbor Pine Supply" in section
    assert "[account-discovery](packs/sa-core/skills/account-discovery/SKILL.md)" in section
    assert (ROOT / "packs" / "sa-core" / "skills" / "account-discovery" / "SKILL.md").is_file()
    beat_at = [section.find(beat) for beat in BEATS]
    assert all(pos >= 0 for pos in beat_at)
    assert beat_at == sorted(beat_at)
    question_at = [section.find(question) for question in QUESTIONS]
    assert all(pos >= 0 for pos in question_at)
    assert question_at == sorted(question_at)


def test_readme_states_no_test_skill_or_pack_count():
    assert counts(README.read_text(encoding="utf-8")) == []


def test_the_count_check_catches_digits_and_spelled_out_counts():
    for text in ("238 tests", "238 passing tests", "Twenty-seven skills", "twenty seven skills", "Three packs", "1,200 tests"):
        assert counts(text), text
    for text in ("a test of the record", "Each skill is a folder", "six stages", "none of the skills is field-tested"):
        assert counts(text) == [], text


def test_readme_has_one_linked_license_badge_with_no_number():
    assert badge_problems(README.read_text(encoding="utf-8")) == []


def test_the_badge_check_catches_a_badge_with_no_link_and_a_numeric_badge():
    ok = "[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)"
    assert badge_problems(ok) == []
    assert "a badge image has no link" in badge_problems("![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)")
    assert any("numeric badge" in p for p in badge_problems("[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![License](https://img.shields.io/badge/tests-238-green.svg)](x)") + badge_problems("[![License](https://img.shields.io/badge/tests-238-green.svg)](x)"))
    assert any("expected one badge" in p for p in badge_problems(ok + " " + ok))


def test_readme_links_usage_notice_and_the_jira_export_line():
    text = README.read_text(encoding="utf-8")
    assert "[USAGE.md](USAGE.md)" in text and (ROOT / "USAGE.md").is_file()
    assert "[NOTICE.md](NOTICE.md)" in text and (ROOT / "NOTICE.md").is_file()
    line = "`discovery_template/jira_export.py` turns rollout items on the record into plain issues. It does not call the network."
    assert line in text
    assert (ROOT / "discovery_template" / "jira_export.py").is_file()
    code = (ROOT / "discovery_template" / "jira_export.py").read_text(encoding="utf-8")
    assert not re.search(r"\b(urllib|requests|http\.client|socket)\b", code)
