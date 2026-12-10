from pathlib import Path

from discovery_template.questions import QUESTIONS_BY_ID
from scripts.check_examples import check_example
from scripts.check_skills import check_skill
from scripts.check_sources import URL, register_rows

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "packs" / "sa-rollout" / "skills" / "git-host-and-repo-readiness" / "SKILL.md"
REFERENCE = SKILL.parent / "references" / "git-host.md"
EXAMPLE = ROOT / "examples" / "harbor-pine" / "git-host-and-repo-readiness.md"


def steps():
    return SKILL.read_text(encoding="utf-8").split("## Steps", 1)[1].split("## ", 1)[0]


def test_skill_and_example_pass_their_checks():
    assert check_skill(SKILL) == []
    assert check_example(EXAMPLE, SKILL) == []


def test_order_matches_the_git_host_question():
    prompt = QUESTIONS_BY_ID["git-host"].prompt
    assert prompt.index("connected") < prompt.index("cloud agent")
    text = steps()
    assert text.lstrip().startswith("1. Connect the git host.")
    assert text.index("Connect the git host") < text.index("tell the pilot group they can start cloud agents")


def test_pointers_to_unbuilt_skills_say_planned():
    text = SKILL.read_text(encoding="utf-8")
    assert "network-readiness (planned)" not in text and "pilot-cohort-design (planned)" not in text


def test_every_reference_link_is_registered():
    cited = {u.rstrip(".,;:") for u in URL.findall(REFERENCE.read_text(encoding="utf-8"))}
    assert cited and cited <= register_rows(ROOT).keys()


def test_reference_notes_the_contradiction_private_connectivity_and_plugins():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "contradicts itself on on-premises GitHub Enterprise Server" in text
    assert "AWS PrivateLink and Cloudflare Tunnel" in text
    assert "GitLab, Bitbucket or Azure DevOps are not installed in cloud agents" in text
    assert "https://cursor.com/docs/cloud-agent/setup" in text


def test_network_team_step_is_labeled_my_read():
    line = next(l for l in steps().splitlines() if l.startswith("2. "))
    assert line.rstrip().endswith("(my read).")


def test_plugin_fact_comes_from_the_cloud_agents_help_page_not_the_md_url():
    line = next(l for l in steps().splitlines() if l.startswith("7. "))
    assert "Cloud Agents help page" in line
    text = REFERENCE.read_text(encoding="utf-8")
    assert "https://cursor.com/help/ai-features/cloud-agents)" in text
    assert "cloud-agents.md" not in text
