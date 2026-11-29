import json
import sys
from pathlib import Path

from discovery_template.workflow import run_discovery


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2:
        print("usage: python3 -m discovery_template ACCOUNT NOTES", file=sys.stderr)
        return 2
    record = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    notes = json.loads(Path(args[1]).read_text(encoding="utf-8"))
    updated = run_discovery(record, notes)
    out = Path("out") / f"{updated['identity']['id']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(updated, indent=2) + "\n", encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
