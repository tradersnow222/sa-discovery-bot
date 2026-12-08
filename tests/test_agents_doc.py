from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_agents_doc_states_the_git_workflow():
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8").lower()
    assert "never push to main" in text
    assert "squash" in text
    assert "co-authored-by" in text
    assert "\u2014" not in text
