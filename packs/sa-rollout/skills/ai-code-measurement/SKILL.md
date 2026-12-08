---
name: ai-code-measurement
description: Plans how a customer measures AI coding use, with adoption numbers first, outcome numbers second and cohort comparison, never for individual performance. Use when the analytics or ai-code-tracking discovery question is open, or a sponsor asks how they will know it worked. Not for audit logs or telemetry export, use audit-and-telemetry-plan.
metadata:
  maturity: draft
---

# AI code measurement

Choose what to measure, in what order, and what the numbers may not be used for. Facts live in `references/measurement.md`.

## Use it when

- The `analytics` or `ai-code-tracking` discovery question is open.
- A sponsor asks how the team will know the rollout worked.

## Not for

- Audit logs and usage export to the customer's own tools. Use audit-and-telemetry-plan.
- Spend limits. Use spend-and-usage-controls (planned).
- Judging a person. Never use these numbers for individual performance review.

## Inputs

- The account record and the sponsor's question in their own words.
- The pilot cohort and the comparison group, from pilot-cohort-design (planned).
- Which outcome numbers the customer already tracks.

## Steps

1. Write the sponsor's question first, then the date it will be answered (my read).
2. Adoption first: active users and AI share of committed code, per cohort, from the analytics dashboard. The dashboard filters up to 10 users at a time, so use groups and not a user list for a large cohort [usage analytics](https://cursor.com/docs/account/teams/analytics). This is the `analytics` question.
3. Check the dashboard limits with the customer before trusting a number: the client version and code formatters.
4. Outcomes second: pick two or three of speed, effectiveness, quality and business impact that the customer already measures (my read). Treat adoption as context for those, not proof.
5. Compare cohorts, not people. Use the pilot group against a similar group on the same repositories (my read).
6. Offer the AI code tracking API only to Enterprise customers who want per-commit numbers. It is Alpha, and each record carries an author email, so aggregate before sharing. This is the `ai-code-tracking` question.
7. Write the rule in the note and tell the sponsor: never use these numbers for individual performance review. Say that the leaderboard is visible to all users in the team [usage analytics](https://cursor.com/docs/account/teams/analytics).

## Output

A measurement plan that starts with the shared artifact header.

```markdown
# AI code measurement

## Adoption measures
## Outcome measures
## Cohorts and limits
```

## Evidence

- Product facts link the pages in `references/measurement.md`.
- Method comes from a vendor's blog post and is labeled so. Choices about targets and dates say "(my read)".

## Watch for

- Reporting a high adoption number as proof of impact.
- Ranking people from the leaderboard or per-commit rows.
- Trusting a share-of-code number after a formatter changed the lines.

## Next skill

business-review (planned).
