# Evidence labels

Every claim in an account record or a skill artifact carries one of two labels.

## Sourced

The claim came from somewhere you can point to: a call note, a customer document, or a product guide. Keep the `source_label` that says where the words came from. When the source is a published page, store its link in `source_url`.

Example: "SSO is in place with the company identity provider." Label `discovery-call`, with the guide link for the SSO question.

## My read

The claim is your own inference. Set `source_label` to `"my read"` and leave `source_url` out. The code never attaches a guide link to a "my read" claim.

Example: "Rollout can start before SCIM is done." Label `"my read"`.

## Rules

- Never upgrade a "my read" claim to sourced without adding the source.
- Never invent a customer answer. An open question stays open and becomes a gap.
- In markdown artifacts, end a claim line with its link or with "(my read)".
