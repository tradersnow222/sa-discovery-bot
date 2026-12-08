"""Check that every link cited in a skill's references/ is in docs/sources.md.

Usage: python scripts/check_sources.py [ROOT] [--online]

Offline (the default) compares the links in packs/*/skills/*/references/*.md
with the rows of docs/sources.md. A row is `| <url> | <YYYY-MM-DD> |`.
With --online it also fetches each registered link and reports any that do
not answer with a success or redirect status.
"""
import datetime
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL = re.compile(r"https?://[^\s)>\]|]+")
ROW = re.compile(r"^\|\s*(https?://\S+?)\s*\|\s*([^|]+?)\s*\|$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def reference_urls(root):
    urls = set()
    for md in Path(root).glob("packs/*/skills/*/references/*.md"):
        urls |= {u.rstrip(".,;:") for u in URL.findall(md.read_text(encoding="utf-8"))}
    return urls


def read_register(root):
    rows, unreadable = {}, []
    for line in (Path(root) / "docs" / "sources.md").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        match = ROW.match(line)
        if match:
            rows[match.group(1)] = match.group(2)
        elif line.startswith("|") and not line.startswith(("| Link", "| ---")):
            unreadable.append(line)
    return rows, unreadable


def register_rows(root):
    return read_register(root)[0]


def real_date(text):
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return bool(DATE.match(text))


def check_offline(root):
    cited = reference_urls(root)
    rows, unreadable = read_register(root)
    problems = [f"reference link not in the register: {u}" for u in sorted(cited - rows.keys())]
    problems += [f"register link not cited by any reference: {u}" for u in sorted(rows.keys() - cited)]
    problems += [f"bad last-checked date for {u}: {d}" for u, d in sorted(rows.items()) if not real_date(d)]
    problems += [f"unreadable register row: {line}" for line in unreadable]
    return problems


def fetch_status(url):
    request = urllib.request.Request(url, headers={"User-Agent": "sa-discovery-bot-link-check"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except (urllib.error.URLError, TimeoutError) as error:
        return str(error.reason if hasattr(error, "reason") else error)


def check_online(root, fetch=fetch_status):
    problems = []
    for url in sorted(register_rows(root)):
        status = fetch(url)
        if not (isinstance(status, int) and 200 <= status < 400):
            problems.append(f"{url} answered {status}")
    return problems


def main(argv):
    args = [a for a in argv[1:] if a != "--online"]
    root = args[0] if args else "."
    problems = check_offline(root)
    if "--online" in argv:
        problems += check_online(root)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
