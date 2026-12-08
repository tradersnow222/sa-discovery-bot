# Artifact header

Skills that write a markdown artifact start it with this header, so a reader knows which account and stage it belongs to.

```markdown
# <Artifact title>

Account: <identity.id> (<identity.name>)
Skill: <skill name>
Stage: <stage from the account record>
Written: <YYYY-MM-DD>
Status: draft
```

## Rules

- `Account` and `Stage` come from the account record. Do not retype them from memory.
- `Status` is `draft` until a person has reviewed it, then `reviewed`.
- Claims below the header follow the evidence labels in `evidence-labels.md`.
- Artifacts never carry the proof of concept scorecard. That stays FE handoff.
