# Audit and telemetry plan

Account: harbor-pine (Harbor Pine Supply)
Skill: audit-and-telemetry-plan
Stage: kickoff-brief
Written: 2026-12-08
Status: draft

## Audit log review

- Audit logs are an Enterprise feature that records who changed what [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs).
- Idris Pell reviews them weekly and watches privacy mode, team rules and hooks first (my read).
- The Admin API takes a window of up to 30 days per query, which is a query window and not a retention period [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs).
- Idris Pell confirms retention with the vendor (my read).

## Streaming destination

- Usage metrics and logs go to a collector Nim Quorley runs, over OTLP with protobuf on a public HTTPS address. The vendor connects from fixed source IP addresses that Nim copies from the page [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export).

## Conversation content

- Conversation content stays off. Prompts and responses are not exported unless the team opts in and the destination turns it on [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export).
- Action Recording is off by default, and Privacy Mode (Legacy) forces it off [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export).
- Idris Pell signs off in writing before any of this changes (my read).
