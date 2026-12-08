# Audit and telemetry plan

Account: harbor-pine (Harbor Pine Supply)
Skill: audit-and-telemetry-plan
Stage: kickoff-brief
Written: 2026-12-08
Status: draft

## Audit log review

- Audit logs are an Enterprise feature that records who changed what [enterprise index](https://cursor.com/docs/enterprise).
- Idris Pell reviews them weekly and watches privacy mode, team rules and hooks first (my read)
- Events pulled through the API are kept for 30 days, so the review cannot wait a month [Elastic integration](https://www.elastic.co/docs/reference/integrations/cursor).

## Streaming destination

- Usage metrics and logs go to a collector Nim Quorley runs, over OTLP with protobuf on a public HTTPS address. The vendor connects from fixed source IP addresses that Nim copies from the page [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export).

## Conversation content

- Conversation content stays off. Prompts and responses are not exported unless the team opts in and the destination turns it on [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export).
- Idris Pell signs off in writing before that changes (my read)
