import re
from pathlib import Path

WORKFLOW = Path(__file__).resolve().parent.parent / ".github" / "workflows" / "link-check.yml"


def triggers(text):
    block = re.search(r"^on:\n((?:[ \t]+.*\n|\n)+)", text, re.MULTILINE).group(1)
    return set(re.findall(r"^  (\w+):", block, re.MULTILINE))


def test_link_check_runs_weekly_or_by_hand_and_never_on_prs_or_pushes():
    text = WORKFLOW.read_text(encoding="utf-8")
    assert triggers(text) == {"schedule", "workflow_dispatch"}
    assert re.search(r'cron: "[^"]+ \* \* [0-7]"', text)


def test_link_check_runs_the_online_source_check():
    assert "python3 scripts/check_sources.py --online" in WORKFLOW.read_text(encoding="utf-8")
