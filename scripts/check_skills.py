"""Check the format of every SKILL.md under packs/.

Usage: python scripts/check_skills.py [PACKS_DIR]
Prints each problem and exits 1 if any are found.
"""
import re
import sys
from pathlib import Path

SECTIONS = ["Use it when", "Not for", "Inputs", "Steps", "Output", "Evidence", "Watch for", "Next skill"]
MATURITY = {"draft", "worked-example", "field-tested"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_LINES = 500
MAX_DESCRIPTION = 1024


def split_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return None, lines
    end = lines.index("---", 1)
    fields, parent = {}, None
    for line in lines[1:end]:
        key, _, value = line.strip().partition(":")
        value = value.strip().strip('"')
        if line.startswith("  ") and parent:
            fields[f"{parent}.{key}"] = value
        else:
            fields[key], parent = value, (key if not value else None)
    return fields, lines[end + 1:]


def check_skill(skill_md):
    skill_md = Path(skill_md)
    text = skill_md.read_text(encoding="utf-8")
    fields, body = split_frontmatter(text)
    if fields is None:
        return ["missing frontmatter"]
    problems = []
    name = fields.get("name", "")
    if not NAME.match(name):
        problems.append("name must be lowercase words joined by hyphens")
    if name != skill_md.parent.name:
        problems.append(f"name {name!r} does not match folder {skill_md.parent.name!r}")
    description = fields.get("description", "")
    if not description:
        problems.append("description is missing")
    elif len(description) > MAX_DESCRIPTION:
        problems.append(f"description is over {MAX_DESCRIPTION} characters")
    elif "Use when" not in description:
        problems.append("description does not say 'Use when'")
    if fields.get("metadata.maturity") not in MATURITY:
        problems.append("metadata.maturity must be draft, worked-example, or field-tested")
    if len(body) >= MAX_LINES:
        problems.append(f"body is {len(body)} lines, limit is under {MAX_LINES}")
    headings = {line[3:].strip() for line in body if line.startswith("## ")}
    problems += [f"missing section '## {s}'" for s in SECTIONS if s not in headings]
    if "\u2014" in text:
        problems.append("contains an em dash")
    references = skill_md.parent / "references"
    if references.is_dir() and any(p.is_dir() for p in references.iterdir()):
        problems.append("references/ must be one level deep")
    return problems


def check_shared(shared_md):
    lines = Path(shared_md).read_text(encoding="utf-8").splitlines()
    problems = []
    if not lines or not lines[0].startswith("# "):
        problems.append("must start with a '# ' title")
    if any("\u2014" in line for line in lines):
        problems.append("contains an em dash")
    return problems


def check_all(packs_dir):
    problems = []
    for shared_md in sorted(Path(packs_dir).glob("_shared/*.md")):
        problems += [f"{shared_md}: {p}" for p in check_shared(shared_md)]
    for skill_md in sorted(Path(packs_dir).glob("*/skills/*/SKILL.md")):
        problems += [f"{skill_md}: {p}" for p in check_skill(skill_md)]
    for folder in sorted(Path(packs_dir).glob("*/skills/*/")):
        if folder.is_dir() and not (folder / "SKILL.md").is_file():
            problems.append(f"{folder}: missing SKILL.md")
    return problems


def main(argv):
    packs_dir = argv[1] if len(argv) > 1 else "packs"
    problems = check_all(packs_dir)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
