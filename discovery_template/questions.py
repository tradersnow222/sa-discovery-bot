from dataclasses import dataclass


GUIDE = "https://cursor.com/docs/enterprise/admin-setup-guide"
PRIVACY = "https://cursor.com/docs/enterprise/privacy-and-data-governance"
ENTERPRISE = "https://cursor.com/docs/enterprise"
TRACKING = "https://cursor.com/docs/account/teams/ai-code-tracking-api"


@dataclass(frozen=True)
class Question:
    id: str
    prompt: str
    source_label: str
    source_url: str


QUESTIONS: tuple[Question, ...] = (
    Question(
        id="trust-center",
        prompt="Has the team reviewed the trust center for audits, certifications, policies, and subprocessors?",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="sso",
        prompt="Is SSO complete with a SAML 2.0 provider? Do this before SCIM.",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="scim",
        prompt="Will you enable SCIM for automated provisioning? This is optional, and it comes after SSO.",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="org-teams-groups",
        prompt="Do you need organizations, teams, and groups beyond a single team? This is optional, and it comes after SCIM.",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="git-host",
        prompt="Is the git host connected before anyone starts a cloud agent from a repository?",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="mdm-allowed-team-ids",
        prompt="Are company devices managed with MDM, including AllowedTeamIDs, so personal accounts cannot be used there?",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="usage-alerts",
        prompt="Are usage alerts set from the admin dashboard?",
        source_label="admin setup guide",
        source_url=GUIDE,
    ),
    Question(
        id="privacy-mode",
        prompt="Is Privacy Mode still on for the enterprise team, and enforced so members cannot turn it off? It is on by default for enterprise teams.",
        source_label="privacy and data governance",
        source_url=PRIVACY,
    ),
    Question(
        id="cloud-agent-storage",
        prompt="If cloud agents will be used, has the team accepted that they are the feature that stores code? If policy forbids code storage, leave them off. They are optional.",
        source_label="privacy and data governance",
        source_url=PRIVACY,
    ),
    Question(
        id="model-retention",
        prompt="Have admins approved any models that keep provider-side data retention? Those requests fail until that approval.",
        source_label="privacy and data governance",
        source_url=PRIVACY,
    ),
    Question(
        id="analytics",
        prompt="How will the team measure usage with the analytics dashboard?",
        source_label="enterprise overview",
        source_url=ENTERPRISE,
    ),
    Question(
        id="ai-code-tracking",
        prompt="Will the team use the AI code tracking API for per-commit measurement?",
        source_label="ai code tracking api",
        source_url=TRACKING,
    ),
)

QUESTIONS_BY_ID = {question.id: question for question in QUESTIONS}
