---
name: spend-and-usage-controls
description: Sets up spend alerts, limits, pooled usage and reporting groups for a customer, naming the plan tier each needs. Use when the usage-alerts discovery question is open, or finance asks how spend will be capped or reported. Not for measuring adoption or outcomes, use ai-code-measurement.
metadata:
  maturity: draft
---

# Spend and usage controls

Choose which spend controls a customer needs and confirm each is on their plan. Facts live in `references/spend.md`.

## Use it when

- The `usage-alerts` discovery question is open.
- Finance asks how spend will be capped, alerted on, or split by team.

## Not for

- Measuring adoption or outcomes. Use ai-code-measurement.
- Per-person performance. Nothing in this library does that.

## Inputs

- The account record and the finance contact.
- The customer's plan tier, confirmed with the account team.
- Whether they want a cap, an alert, a shared pool, or reporting by group.

## Steps

1. Confirm the plan tier first. Several controls need Enterprise, so say which ones the customer actually has.
2. Alerts: set them from the dashboard for the team and, where available, for members. They are available on legacy Teams plans and to Teams admins on The X Subscription, not on individual plans. Alerts notify and do not block.
3. Limits: set a team limit. On a legacy Teams plan, tell the customer that when the team limit is reached, all members consuming on-demand usage lose access to AI features. Tell the customer enforcement is not instant, so usage can briefly go over and the limit is not a hard cap. On Enterprise, decide whether any member or group overrides are needed, and remember a change to the team limit does not move existing overrides.
4. Turn on Only Admins Can Edit Usage Settings where it exists, so members cannot change the limit.
5. Decide on Dynamic Spend Limits if headcount changes often.
6. If the customer is on Enterprise and wants one budget, discuss pooled usage and what it changes. On pooled accounts, member limits and member-level alerts apply to total usage, not just on-demand.
7. For chargebacks, set up billing groups and say that each member is in one group at a time.
8. Write each control with its plan tier and its owner.

## Output

A controls note that starts with the shared artifact header.

```markdown
# Spend and usage controls

## Alerts and limits
## Pooled usage and reporting
## Owners
```

## Evidence

- Each control links the page in `references/spend.md` and names its plan tier.
- Owners and thresholds are choices and say "(my read)".

## Watch for

- Promising an Enterprise control on a smaller plan.
- Treating an alert as a cap.
- Leaving the usage settings editable by every member.

## Next skill

ai-code-measurement.
