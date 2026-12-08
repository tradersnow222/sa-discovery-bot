"""Check worked examples against the skills they come from.

Each example is examples/<account-id>/<skill-name>.md. The skill is
packs/<pack>/skills/<skill-name>/SKILL.md. Its "## Output" section holds a
fenced markdown template; the "## " headings in that template are the headings
the example must have, in the same order. Every bullet line in the example is
a claim and must end with a markdown link or with "(my read)". So must the
last cell of every table row below a header row.

Usage: python scripts/check_examples.py [ROOT]
"""
import re
import sys
from pathlib import Path

SEPARATOR = re.compile(r"^\|[\s:|-]+\|$")
CLAIM_END = re.compile(r"(\]\(https?://[^)\s]+\)|\(my read\))\.?$")


def output_headings(skill_md):
    lines = Path(skill_md).read_text(encoding="utf-8").splitlines()
    headings, in_output, in_fence = [], False, False
    for line in lines:
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and line.startswith("## "):
            in_output = line[3:].strip() == "Output"
            continue
        if in_output and in_fence and line.startswith("## "):
            headings.append(line[3:].strip())
    return headings


def check_example(example_md, skill_md):
    lines = Path(example_md).read_text(encoding="utf-8").splitlines()
    problems = []
    found = [line[3:].strip() for line in lines if line.startswith("## ")]
    expected = output_headings(skill_md)
    if found != expected:
        problems.append(f"headings {found} do not match the skill's Output {expected}")
    for number, line in enumerate(lines, 1):
        if line.lstrip().startswith("- ") and not CLAIM_END.search(line.rstrip()):
            problems.append(f"line {number}: claim has no link and no (my read) label")
        if is_table_row(lines, number - 1):
            last_cell = line.strip().strip("|").split("|")[-1].strip()
            if not CLAIM_END.search(last_cell):
                problems.append(f"line {number}: table row has no link and no (my read) label in its last cell")
    return problems


def is_table_row(lines, index):
    line = lines[index].strip()
    if not line.startswith("|") or SEPARATOR.match(line):
        return False
    is_header = index + 1 < len(lines) and SEPARATOR.match(lines[index + 1].strip())
    return not is_header


def check_all(root):
    root = Path(root)
    skills = {p.parent.name: p for p in root.glob("packs/*/skills/*/SKILL.md")}
    problems = []
    for example_md in sorted(root.glob("examples/*/*.md")):
        skill_md = skills.get(example_md.stem)
        if skill_md is None:
            problems.append(f"{example_md}: no skill named {example_md.stem!r}")
            continue
        problems += [f"{example_md}: {p}" for p in check_example(example_md, skill_md)]
    return problems


def main(argv):
    problems = check_all(argv[1] if len(argv) > 1 else ".")
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
