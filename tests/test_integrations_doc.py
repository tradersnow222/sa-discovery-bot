import re
import subprocess
import sys
from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / "docs" / "integrations.md"


def test_integrations_guide_states_what_has_not_been_tried():
    text = DOC.read_text(encoding="utf-8")
    untried = text.split("## What has not been tried", 1)[1]
    assert "Cursor editor" in untried
    assert "untested" in untried
    assert "\u2014" not in text


def test_guide_uses_the_install_script_and_states_python_versions_honestly():
    text = DOC.read_text(encoding="utf-8")
    assert "cp -R" not in text
    assert "scripts/install_skills.py" in text
    assert (DOC.parents[1] / "scripts" / "install_skills.py").is_file()
    tried, untried = text.split("## What has been tried", 1)[1].split("## What has not been tried", 1)
    assert "Python 3.12" in tried and "3.11" not in tried and "3.13" not in tried
    assert "Python 3.11" in untried


def test_the_documented_install_command_runs_with_the_pack_name_and_target_flag(tmp_path):
    root = DOC.parents[1]
    text = DOC.read_text(encoding="utf-8")
    command = re.search(r"python path/to/sa-discovery-bot/scripts/install_skills.py (\S+)", text)
    assert command and command.group(1) == "sa-core"
    assert "`--target DIR`" in text
    target = tmp_path / "skills"
    result = subprocess.run(
        [sys.executable, str(root / "scripts" / "install_skills.py"), "--target", str(target), command.group(1)],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    assert (target / "sa-orient" / "SKILL.md").is_file()
