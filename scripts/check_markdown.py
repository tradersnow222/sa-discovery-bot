"""Check every shipped .md file and image file for house-style and affiliation rules.

Usage: python scripts/check_markdown.py [ROOT]

Fails on:
- an em dash in any .md file
- an image file, or a markdown image link, named like a Cursor or SpaceXAI logo
- "official" or "by Cursor" wording (a plain "not an official tool" is allowed)

Prints one problem per line and exits 1 when there are any.
"""

import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "build", "out", "dist"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico"}
VENDOR = r"(?:cursor|spacexai|spacex-ai|spacex_ai|spacex)"
LOGO_WORD = r"(?:logo|wordmark|mark|icon|brand)"
LOGO_NAME = re.compile(rf"^{VENDOR}$|{VENDOR}.*{LOGO_WORD}|{LOGO_WORD}.*{VENDOR}", re.IGNORECASE)
IMAGE_LINK = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
OFFICIAL = re.compile(r"(?<!not an )(?<!not )(?<!un)\bofficial(?:ly)?\b", re.IGNORECASE)
BY_VENDOR = re.compile(r"\bby (?:cursor|spacexai)\b", re.IGNORECASE)


def walk(root):
    for path in sorted(Path(root).rglob("*")):
        relative = path.relative_to(root)
        if path.is_file() and not SKIP_DIRS.intersection(relative.parts[:-1]):
            yield path, relative


def is_logo_name(filename):
    return bool(LOGO_NAME.search(Path(filename).stem))


def check(root="."):
    problems = []
    for path, relative in walk(root):
        if path.suffix.lower() in IMAGE_SUFFIXES and is_logo_name(path.name):
            problems.append(f"{relative}: image named like a Cursor or SpaceXAI logo")
        if path.suffix.lower() != ".md":
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if "\u2014" in line:
                problems.append(f"{relative}:{number}: em dash")
            for target in IMAGE_LINK.findall(line):
                name = target.split("?")[0].rstrip("/").rsplit("/", 1)[-1]
                if Path(name).suffix.lower() in IMAGE_SUFFIXES and is_logo_name(name):
                    problems.append(f"{relative}:{number}: image link named like a Cursor or SpaceXAI logo")
            if OFFICIAL.search(line):
                problems.append(f'{relative}:{number}: "official" wording')
            if BY_VENDOR.search(line):
                problems.append(f'{relative}:{number}: "by Cursor" wording')
    return problems


def main(argv):
    problems = check(argv[1] if len(argv) > 1 else ".")
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
