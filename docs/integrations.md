# Integrations

How to use the skills from this repo in your own project. The skills are plain markdown, so there is nothing to build.

## Copy skills into a project

Each skill is a folder with a `SKILL.md`. Copy the folders you want into your project's skills folder, plus the shared notes they point to.

```bash
mkdir -p .cursor/skills
cp -R path/to/sa-discovery-bot/packs/sa-core/skills/* .cursor/skills/
cp -R path/to/sa-discovery-bot/packs/_shared .cursor/skills/_shared
```

Keep the folder names. A skill's `name` must match its folder.

## Use a skill by hand

You do not need an agent. Open a skill's `SKILL.md`, follow its steps, and fill in its Output template. The worked examples under `examples/` show a finished artifact for a made-up account.

## The Python stages

The account record and its stage writers live in `discovery_template/`. Install them with `pip install -e ".[dev]"` from the repo root. The quickstart in the README walks one made-up account through discovery.

## What has been tried

- Reading and following the skills by hand.
- Running the Python stages and their tests on Python 3.11 or newer.

## What has not been tried

- Loading the skills as project skills in the Cursor editor. The folder layout follows the public [Agent Skills specification](https://agentskills.io/specification), but nobody has checked how the editor picks them up.
- Any other agent host, such as Claude Code or Codex. Treat them as untested.
- Installing into a folder other than `.cursor/skills`.
