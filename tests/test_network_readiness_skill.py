from pathlib import Path

from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-identity-privacy" / "skills" / "network-readiness" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "network.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "network-readiness.md"


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_reference_has_a_last_checked_date_and_the_nested_host_pattern():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "Last checked: 2026-12-08" in text
    assert "`*.cursorvm.com`, `*.*.cursorvm.com`" in text


def test_every_reference_link_is_registered():
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_skill_covers_roaming_profiles_and_the_streaming_tests():
    steps = SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]
    assert "roaming and off-network" in steps
    assert "streaming tests" in steps


def test_reference_labels_the_host_table_as_an_excerpt_and_links_the_full_list():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "## Hosts (excerpt)" in text
    assert "The full allowlist" in text and "https://cursor.com/docs/enterprise/network-configuration" in text


def test_pointers_name_skills_plainly_and_no_wording_depends_on_a_merge():
    text = SKILL.read_text(encoding="utf-8")
    assert "device-policy-plan (planned)" not in text and "git-host-and-repo-readiness (planned)" not in text
    assert "rollout-tracker (planned)" not in text
    assert "on main" not in text
    assert "slower" not in text


def test_reference_flags_the_ghes_contradiction_and_example_marks_the_customer_fact():
    ref = next((SKILL.parent / "references").glob("*.md")).read_text(encoding="utf-8")
    assert "contradicts itself on on-premises GitHub Enterprise Server" in ref
    example = EXAMPLE.read_text(encoding="utf-8")
    line = next(l for l in example.splitlines() if "warehouse systems sit behind" in l)
    assert line.rstrip().endswith("(my read).") or line.rstrip().endswith("(my read)")
