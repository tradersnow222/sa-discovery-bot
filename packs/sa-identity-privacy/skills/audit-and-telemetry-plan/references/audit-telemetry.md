# Audit and telemetry facts

Last checked: 2026-12-08. Both pages are first-party and reached from the [enterprise index](https://cursor.com/docs/enterprise). Product names are mid-rename, so re-check before a customer call.

## Audit logs (Enterprise)

| Fact | Source |
| --- | --- |
| Audit logs record who changed what in the team and organization, such as sign-ins, membership, roles, API keys and settings. They are available on the Enterprise plan. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |
| Payloads carry identifiers, names and changed settings, and never prompts, agent output, generated code or credentials. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |
| Not logged: agent responses and prompts, Grok Bot actions, cloud agent automation runs, failed sign-in attempts and secret values. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |
| In the dashboard, admins filter by date range, event type, actor or application and export the result to CSV. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |
| The Admin API defaults to the last 7 days and accepts a window of up to 30 days per query, with up to 500 events per page. That is a query window, not a retention period. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |
| Events can be streamed to a Splunk HTTP Event Collector, Sumo Logic, an HTTPS webhook, or an S3 bucket. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |
| The page says to use hooks to log development activity, and to log metadata rather than content where possible. | [compliance and monitoring](https://cursor.com/docs/enterprise/compliance-and-monitoring#audit-logs) |

The pages do not state how long audit events are kept. Confirm retention with the vendor (my read).

## OpenTelemetry export (Enterprise)

| Fact | Source |
| --- | --- |
| Export sends usage metrics and logs to one team-managed destination. Admins set it up in team settings. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| The destination must be an HTTPS endpoint that takes OTLP over HTTP with protobuf, reachable from the public internet. The vendor connects from a fixed set of source IP addresses, so copy the current list from the page. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Prompts, responses and tool arguments and results are not exported unless the team opts in. Every other log event carries ids, counts and low-cardinality attributes. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Conversation content is off by default. It needs a team-level opt-in and then a toggle on the destination. Exported text is scrubbed and capped, and the scrubbing is best effort. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Teams on Privacy Mode (Legacy) cannot turn on the conversation content opt-in. The control is unavailable. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| Action Recording is a team setting that is off by default. Recorded action events are metadata and flow only after an admin turns it on. Privacy Mode (Legacy) forces it off. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
| New metric and log families turn on automatically unless the auto-enable setting is turned off. | [OpenTelemetry export](https://cursor.com/docs/enterprise/opentelemetry-export) |
