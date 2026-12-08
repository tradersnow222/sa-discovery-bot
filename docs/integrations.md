# Integrations

How to use the skills from this repo in your own project. The skills are plain markdown, so there is nothing to build.

## Copy skills into a project

Each skill is a folder with a `SKILL.md`. The install script copies the folders you pick, plus the shared notes they point to, into your project's skills folder. Run it from your project, with the folder of this repo in the path.

```bash
python path/to/sa-discovery-bot/scripts/install_skills.py sa-core
```

Pack names are the folders under `packs/`. With no pack name it installs every pack. The default target is `.cursor/skills`, and `--target DIR` picks another. A folder that already matches is skipped. If any folder differs, nothing is written and the script lists the conflicts.

Keep the folder names. A skill's `name` must match its folder.

## Use a skill by hand

You do not need an agent. Open a skill's `SKILL.md`, follow its steps, and fill in its Output template. The worked examples under `examples/` show a finished artifact for a made-up account.

## The Python stages

The account record and its stage writers live in `discovery_template/`. Install them with `pip install -e ".[dev]"` from the repo root. The quickstart in the README walks one made-up account through discovery.

## What has been tried

- Reading and following the skills by hand.
- Running the Python stages and their tests on Python 3.12, which is what CI uses, and on 3.13 by hand.

## What has not been tried

- Loading the skills as project skills in the Cursor editor. The folder layout follows the public [Agent Skills specification](https://agentskills.io/specification), but nobody has checked how the editor picks them up.
- Any other agent host, such as Claude Code or Codex. Treat them as untested.
- Python 3.11. The project declares 3.11 as its minimum, but no run has used it.
- Installing into a folder other than `.cursor/skills`, with `--target`.
