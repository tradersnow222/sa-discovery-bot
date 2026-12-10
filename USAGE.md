# Usage

A short walk through one made-up account, Harbor Pine Supply. It installs the repo, opens the account with `sa-orient`, and moves through the stages. It needs Python 3.11 or newer.

## Install

From the repository root:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e ".[dev]"
```

To copy the skills into another project, see [docs/integrations.md](docs/integrations.md).

## Open the account with sa-orient

Open [sa-orient](packs/sa-core/skills/sa-orient/SKILL.md) and follow it on `samples/harbor-pine.json`. It reads the `stage` on the record and names the next skill. It writes nothing. The [orientation example](examples/harbor-pine/sa-orient.md) shows the note it produces.

## Move through the stages

Each stage has a skill with its steps and an output template, and a Python writer that puts the stage on the record. Run these from the repository root.

### Discovery

```bash
python -m discovery_template samples/harbor-pine.json samples/harbor-pine-notes.json
```

The record lands in `out/harbor-pine.json`. See [account-discovery](packs/sa-core/skills/account-discovery/SKILL.md).

### Kickoff, rollout, adoption and business review

```bash
python - <<'PY'
import json
from pathlib import Path

from discovery_template.adoption import write_adoption_monitor
from discovery_template.business_review import write_business_review
from discovery_template.kickoff import write_kickoff_brief
from discovery_template.rollout import write_rollout_tracker

path = Path("out/harbor-pine.json")
record = json.loads(path.read_text(encoding="utf-8"))
record = write_kickoff_brief(record, {
    "ai_deployment_manager": "Willa Brent",
    "customer_platform_lead": "Nim Quorley",
})
record = write_rollout_tracker(record, [
    {"id": "connect-git-host", "title": "Connect the git host", "owner": "Nim Quorley"},
])
record = write_adoption_monitor(record, [
    {"id": "connect-git-host", "state": "in-use", "note": "Two repos connected."},
])
record = write_business_review(record, "Git host is live.")
path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(record["stage"])
PY
```

The record ends at stage `business-review`. The skills for these stages are [deployment-kickoff](packs/sa-core/skills/deployment-kickoff/SKILL.md), [rollout-tracker](packs/sa-core/skills/rollout-tracker/SKILL.md), [adoption-monitor](packs/sa-core/skills/adoption-monitor/SKILL.md) and [business-review](packs/sa-core/skills/business-review/SKILL.md).

## After the business review

The other skills cover rollout depth, identity and privacy, recovery, expansion, field feedback and the successor handoff. The [skill catalog](docs/catalog.md) lists them with their pack and stage. Worked examples for Harbor Pine Supply are in `examples/harbor-pine/`.
