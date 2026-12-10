import json
import re
import subprocess
import sys
from pathlib import Path

from discovery_template import validate_account_record

ROOT = Path(__file__).resolve().parents[1]
USAGE = ROOT / "USAGE.md"
SETUP = re.compile(r"^(python3? -m venv|\.\s|\S*pip\b)")


def bash_blocks(text):
    return re.findall(r"^```bash\n(.*?)^```$", text, re.S | re.M)


def runnable_blocks(text):
    blocks = []
    for block in bash_blocks(text):
        lines = [l for l in block.splitlines() if l.strip() and not SETUP.match(l.strip())]
        if lines:
            blocks.append("\n".join(lines) + "\n")
    return blocks


def test_usage_exists_and_is_plain():
    text = USAGE.read_text(encoding="utf-8")
    assert "\u2014" not in text
    assert "sa-orient" in text
    assert "harbor-pine" in text


def test_usage_commands_run_and_reach_the_business_review():
    blocks = runnable_blocks(USAGE.read_text(encoding="utf-8"))
    assert blocks
    for block in blocks:
        subprocess.run(["bash", "-e", "-c", block], cwd=ROOT, check=True, executable="/bin/bash", env={"PATH": f"{Path(sys.executable).parent}:/usr/bin:/bin"})
    written = json.loads((ROOT / "out" / "harbor-pine.json").read_text(encoding="utf-8"))
    validate_account_record(written)
    assert written["stage"] == "business-review"
    assert written["stage_payloads"]["poc-scorecard"] == {}


def test_usage_links_point_at_files_that_exist():
    text = USAGE.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#]+)\)", text):
        if not target.startswith("http"):
            assert (ROOT / target).exists(), target
