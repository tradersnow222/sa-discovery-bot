import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)]+)\)")


def readmes():
    return sorted((ROOT / "modules").glob("*/README.md"))


def test_every_module_readme_links_an_existing_skill_or_says_planned():
    assert readmes()
    for readme in readmes():
        text = readme.read_text(encoding="utf-8")
        links = [t for t in LINK.findall(text) if not t.startswith("http")]
        targets = [t for t in links if t.endswith("SKILL.md")]
        assert all((readme.parent / t).resolve().is_file() for t in links), readme
        if targets:
            assert targets, readme
        else:
            name = re.search(r"skill (\S+) \(planned\)", text)
            assert name, readme
            assert not list(ROOT.glob(f"packs/*/skills/{name.group(1)}")), f"{readme}: skill exists, link it"


def test_readme_links_the_catalog_and_the_target_exists():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "(docs/catalog.md)" in text
    assert (ROOT / "docs" / "catalog.md").is_file()
    assert "\u2014" not in text
