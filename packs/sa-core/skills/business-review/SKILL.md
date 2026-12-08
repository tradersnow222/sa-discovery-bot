---
name: business-review
description: Writes the customer business review from adoption readings already on the account record, with a short agenda and three to five KPIs. Use when adoption readings exist and a review with the customer is due. Not for taking new readings, use adoption-monitor.
metadata:
  maturity: worked-example
---

# Business review

Report what changed for the customer, using readings that are already on the record.

## Use it when

- The `adoption-monitor` payload has readings.
- A review with the customer's sponsor is on the calendar.

## Not for

- Taking new readings. Use adoption-monitor first.
- Re-scoring the proof of concept. That is FE handoff, not SA work.

## Inputs

- The account record with adoption readings.
- A one-paragraph summary you write.
- Three to five customer KPIs, each with a baseline and a target agreed earlier.

## Steps

1. Check for readings. With none, stop. The code refuses to write a review without them.
2. Pick three to five KPIs the customer cares about. Public review templates keep the list this short, with a baseline and a result for each ([template](https://www.revspire.io/resources/templates/executive-business-review-template), [handbook](https://handbook.gitlab.com/handbook/customer-experience/csm/ebr/)).
3. Fill the KPI table: baseline, target, result, evidence.
4. Keep the agenda short: results, what is stuck, asks, next steps with owners and dates.
5. Write the summary onto the record:

   ```python
   from discovery_template.business_review import write_business_review
   record = write_business_review(record, "Git host is live. The pilot repos are not used yet.")
   ```

## Output

The `business-review` payload on the record, and a review note that starts with the shared artifact header.

```markdown
# Business review

## Agenda
## KPIs
## Next steps
```

The KPI table has the columns KPI, Baseline, Target, Result, Evidence.

## Evidence

- Every KPI result names its evidence: a link, or "(my read)" when it is your estimate.
- Readings on the record keep their notes as written.

## Watch for

- KPIs about individual people. Report team results only.
- A result with no baseline. Say the baseline is unknown instead of guessing it.

## Next skill

An expansion or recovery plan, depending on the results. Those skills come later.
