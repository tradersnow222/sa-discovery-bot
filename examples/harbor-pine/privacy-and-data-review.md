# Privacy and data review

Account: harbor-pine (Harbor Pine Supply)
Skill: privacy-and-data-review
Stage: discovery
Written: 2026-12-08
Status: draft

## Decisions

- `privacy-mode`: Harbor Pine Supply keeps Privacy Mode on and enforces it so members cannot turn it off (my read)
- `cloud-agent-storage`: code storage is allowed for two pilot repos, so cloud agents stay on for them (my read)
- `model-retention`: not approved yet. Requests to models that keep provider-side data fail until an admin approves, and the approval covers the whole team [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance).

## Who approved what

- `privacy-mode`: approved by Idris Pell on 2026-12-02 (my read)
- `cloud-agent-storage`: approved by Idris Pell on 2026-12-02 (my read)
- `model-retention`: Idris Pell decides by 2026-12-15, and Quinn Adler records the answer (my read)

## Open items

- Ask whether anyone on the pilot uses their own API keys, which zero data retention does not cover [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance).
- If Harbor Pine Supply asks for US-only data residency, it adds a 10% uplift on pricing for eligible models and is not supported with bring-your-own-key [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance).
