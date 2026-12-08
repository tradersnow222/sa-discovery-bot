# Objection facts

Last checked: 2026-12-08. Each row is one objection heard after the sale, with the fact an answer can stand on. Only the Cursor docs are cited. I found no usable public source on how objections are handled in this role, so the handling method itself is "(my read)". The pages cover two surfaces that differ in places, so re-check which one the customer uses.

| Objection | Fact to answer with | Source |
| --- | --- | --- |
| Our security team will not let code leave our environment. | Cloud Agents are the only feature that requires the vendor to store code, and they are optional. If policy prohibits code storage, leave them off and use the other features. | [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance) |
| Our data will be used for training. | With Privacy Mode on, code is never used for training by the vendor or other model providers. It is on by default for Enterprise teams. | [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance) |
| Some models keep our data. | A few models require data retention with the provider and fall outside the zero-retention agreements. An admin must approve them before use. | [privacy and data governance](https://cursor.com/docs/enterprise/privacy-and-data-governance) |
| Agents might run something dangerous. | Terminal commands need approval by default. Hooks, approvals and sandboxing enforce. Rules only guide. | [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls) |
| We cannot see or cap what this costs. | Enterprise pooled usage gives one shared pool, with spend alerts and Dynamic Spend Limits for ongoing governance. | [pooled usage](https://cursor.com/docs/enterprise/pooled-usage) |
| Our proxy breaks the streaming. | All traffic is HTTPS on port 443. The listed hosts must be excluded from TLS inspection, or streaming responses stall. | [network configuration](https://cursor.com/docs/enterprise/network-configuration) |
| How will we know it is working? | The usage analytics dashboard reports active users and the AI share of committed code for Team and Enterprise. | [usage analytics](https://cursor.com/docs/account/teams/analytics) |
| We want to wait a quarter. | No source speaks to timing. Ask what would have to be true by then, and write it down. | (my read) |
