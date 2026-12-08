# Audit and telemetry facts

Last checked: 2026-12-08. The audit log page itself was not reachable at the address I tried, so the audit log rows rest on two third-party pages. Confirm them on the vendor page before a customer call.

## Audit logs (Enterprise)

| Fact | Source |
| --- | --- |
| The enterprise index lists audit logs, with the Enterprise badge, as the record of who changed what across the team and organization. | [enterprise index](https://cursor.com/docs/enterprise) |
| Events cover sign-in, member and role changes, API keys, team settings, privacy mode toggles, team rules, team hooks, repository settings and directory groups. Third-party summary. | [Elastic integration](https://www.elastic.co/docs/reference/integrations/cursor) |
| The Admin API keeps audit events for the last 30 days. Delivery to a customer-owned S3 bucket has to be requested from the vendor. Third-party summary. | [Elastic integration](https://www.elastic.co/docs/reference/integrations/cursor) |
| Payloads carry identifiers, names and changed settings, and never prompts, agent output, generated code or credentials. Third-party summary. | [Learn Cursor](https://www.learncursor.dev/learn/cursor-for-teams/enterprise-compliance-monitoring) |

## OpenTelemetry export (Enterprise)

| Fact | Source |
| --- | --- |
| Export sends usage metrics and logs to one team-managed destination. Admins set it up in team settings. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| The destination must be an HTTPS endpoint that takes OTLP over HTTP with protobuf, reachable from the public internet. The vendor connects from a fixed set of source IP addresses, so copy the current list from the page. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Prompts, responses and tool arguments and results are not exported unless the team opts in. Every other log event carries ids, counts and low-cardinality attributes. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Conversation content is off by default. It needs a team-level opt-in and then a toggle on the destination. Exported text is scrubbed and capped, and the scrubbing is best effort. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Recorded action events are metadata and flow only after an admin turns on a separate team setting that is off by default. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| New metric and log families turn on automatically unless the auto-enable setting is turned off. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
