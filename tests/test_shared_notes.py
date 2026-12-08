from pathlib import Path

from discovery_template.workflow import POC_HANDOFF
from scripts.check_skills import check_shared

SHARED = Path(__file__).resolve().parents[1] / "packs" / "_shared"
FILES = ["evidence-labels.md", "post-sale-scope.md", "made-up-names.md", "artifact-header.md"]


def test_shared_notes_pass_the_format_check():
    for name in FILES:
        assert check_shared(SHARED / name) == [], name


def test_evidence_labels_match_the_code():
    text = (SHARED / "evidence-labels.md").read_text(encoding="utf-8")
    assert '`"my read"`' in text
    assert "`source_url`" in text
    assert "(my read)" in text


def test_post_sale_scope_quotes_the_handoff_rule():
    text = (SHARED / "post-sale-scope.md").read_text(encoding="utf-8")
    assert POC_HANDOFF in text
    assert "FE handoff, not SA work" in text


def test_check_shared_flags_an_em_dash(tmp_path):
    bad = tmp_path / "bad.md"
    bad.write_text("# Bad\n\nOne \u2014 two.\n", encoding="utf-8")
    assert check_shared(bad) == ["contains an em dash"]
