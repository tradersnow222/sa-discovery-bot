"""Fail when a commit or a PR body carries a Co-authored-by trailer.

Usage: python scripts/check_trailers.py [--baseline REV] [--head REV] [--body-file PATH]

Checks every commit in BASELINE..HEAD (default 4669957..HEAD, so commits made
before the baseline are not judged). With --body-file it also checks that text.
Needs the baseline commit in the local clone: a shallow clone has to be
fetched in full (in GitHub Actions, actions/checkout with fetch-depth: 0).

Prints one line per offending commit and exits 1; exits 2 when git cannot
resolve the baseline or head.
"""

import re
import subprocess
import sys

DEFAULT_BASELINE = "4669957"
TRAILER = re.compile(r"^co-authored-by:", re.IGNORECASE | re.MULTILINE)


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def offending_commits(baseline=DEFAULT_BASELINE, head="HEAD"):
    result = git("log", "--format=%h%x1f%s%x1f%B%x1e", f"{baseline}..{head}")
    if result.returncode != 0:
        raise ValueError(
            f"cannot list {baseline}..{head} ({result.stderr.strip()}); "
            "in CI use actions/checkout with fetch-depth: 0"
        )
    found = []
    for record in result.stdout.split("\x1e"):
        if not record.strip():
            continue
        short, subject, message = record.strip("\n").split("\x1f", 2)
        if TRAILER.search(message):
            found.append(f"{short} {subject}")
    return found


def main(argv):
    options = {"--baseline": DEFAULT_BASELINE, "--head": "HEAD", "--body-file": None}
    args = argv[1:]
    while args:
        if args[0] not in options or len(args) < 2:
            print(__doc__)
            return 2
        options[args[0]] = args[1]
        args = args[2:]
    try:
        problems = offending_commits(options["--baseline"], options["--head"])
    except ValueError as error:
        print(error)
        return 2
    if options["--body-file"]:
        with open(options["--body-file"], encoding="utf-8") as handle:
            if TRAILER.search(handle.read()):
                problems.append("PR body: Co-authored-by trailer")
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
