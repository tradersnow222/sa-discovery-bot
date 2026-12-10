import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

from discovery_template import validate_account_record

ROOT = Path(__file__).resolve().parents[1]
USAGE = ROOT / "USAGE.md"
PIP_LINE = 'pip install -e ".[dev]"'


def bash_blocks(text):
    return re.findall(r"^```bash\n(.*?)^```$", text, re.S | re.M)


def install_block(text):
    block = next(b for b in bash_blocks(text) if "pip install" in b)
    return [l for l in block.splitlines() if l.strip()]


def stage_blocks(text):
    return [b for b in bash_blocks(text) if "pip install" not in b]


def run(script, cwd, env):
    subprocess.run(["bash", "-e", "-c", script], cwd=cwd, check=True, executable="/bin/bash", env=env)


def base_env(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir(exist_ok=True)
    for name in ("python", "python3"):
        wrapper = bin_dir / name
        if not wrapper.exists():
            # A wrapper, not a symlink, so a virtual environment's packages stay visible.
            wrapper.write_text(f'#!/bin/sh\nexec "{sys.executable}" "$@"\n', encoding="utf-8")
            wrapper.chmod(0o755)
    return {"PATH": f"{bin_dir}:/usr/bin:/bin", "HOME": str(tmp_path)}


def test_usage_exists_and_is_plain():
    text = USAGE.read_text(encoding="utf-8")
    assert "\u2014" not in text
    assert "sa-orient" in text
    assert "harbor-pine" in text


def test_usage_install_block_runs_with_an_offline_equivalent_for_pip(tmp_path):
    lines = install_block(USAGE.read_text(encoding="utf-8"))
    assert [l for l in lines if "pip" in l] == [PIP_LINE]
    env = base_env(tmp_path)
    site = tmp_path / "site"
    no_isolation = ["--no-build-isolation"] if importlib.util.find_spec("setuptools") else []
    for line in lines:
        if line == PIP_LINE:
            # Same install CI already does for the package: a no-deps install into a target folder.
            # Dependencies come from the interpreter running the tests, so the install itself needs no
            # new downloads when setuptools is present.
            cmd = [sys.executable, "-m", "pip", "install", "--quiet", "--no-deps", "--target", str(site), *no_isolation, str(ROOT)]
            subprocess.run(cmd, cwd=tmp_path, check=True, env={**env, "PIP_DISABLE_PIP_VERSION_CHECK": "1"})
        else:
            run(line, tmp_path, env)
    assert (tmp_path / ".venv" / "bin" / "activate").is_file()
    assert (site / "discovery_template" / "account_record.schema.json").is_file()


def test_usage_stage_commands_run_in_their_own_folder_and_reach_the_business_review(tmp_path):
    env = {**base_env(tmp_path), "PYTHONPATH": str(ROOT)}
    (tmp_path / "samples").symlink_to(ROOT / "samples", target_is_directory=True)
    blocks = stage_blocks(USAGE.read_text(encoding="utf-8"))
    assert blocks
    for block in blocks:
        run(block, tmp_path, env)
    written_path = tmp_path / "out" / "harbor-pine.json"
    assert written_path.is_file()
    assert written_path != ROOT / "out" / "harbor-pine.json"
    written = json.loads(written_path.read_text(encoding="utf-8"))
    validate_account_record(written)
    assert written["stage"] == "business-review"
    assert written["stage_payloads"]["poc-scorecard"] == {}


def test_usage_links_point_at_files_that_exist():
    text = USAGE.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)#]+)\)", text):
        if not target.startswith("http"):
            assert (ROOT / target).exists(), target
