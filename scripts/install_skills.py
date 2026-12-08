"""Copy skill packs into a project's skills folder.

Usage: python scripts/install_skills.py [--target DIR] [--source REPO] [PACK ...]

Each skill folder packs/<pack>/skills/<name>/ is copied to <target>/<name>/,
and packs/_shared/ is copied to <target>/_shared/. With no PACK names, every
pack is installed. A folder that already matches is skipped. If any existing
folder differs, nothing is written and the script exits 1.
"""
import argparse
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def files_of(folder):
    folder = Path(folder)
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def plan(source, target, packs):
    packs_dir = Path(source) / "packs"
    if not packs_dir.is_dir():
        raise SystemExit(f"no packs folder at {packs_dir}")
    chosen = packs or sorted(p.name for p in packs_dir.iterdir() if p.is_dir() and p.name != "_shared")
    pairs = []
    if (packs_dir / "_shared").is_dir():
        pairs.append((packs_dir / "_shared", Path(target) / "_shared"))
    for pack in chosen:
        skills = packs_dir / pack / "skills"
        if not skills.is_dir():
            raise SystemExit(f"unknown pack: {pack}")
        pairs += [(s, Path(target) / s.name) for s in sorted(skills.iterdir()) if s.is_dir()]
    copy, skip, conflict = [], [], []
    for src, dest in pairs:
        if not dest.exists():
            copy.append((src, dest))
        elif files_of(src) == files_of(dest):
            skip.append(dest)
        else:
            conflict.append(dest)
    return copy, skip, conflict


def install(source, target, packs=()):
    copy, skip, conflict = plan(source, target, list(packs))
    if conflict:
        return copy, skip, conflict
    for src, dest in copy:
        shutil.copytree(src, dest)
    return copy, skip, conflict


def main(argv):
    parser = argparse.ArgumentParser(description="Install skill packs into a skills folder.")
    parser.add_argument("packs", nargs="*")
    parser.add_argument("--target", default=".cursor/skills")
    parser.add_argument("--source", default=str(REPO))
    args = parser.parse_args(argv)
    copy, skip, conflict = install(args.source, args.target, args.packs)
    for dest in conflict:
        print(f"conflict, nothing written: {dest}")
    if conflict:
        return 1
    for _, dest in copy:
        print(f"installed {dest}")
    for dest in skip:
        print(f"already up to date {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
