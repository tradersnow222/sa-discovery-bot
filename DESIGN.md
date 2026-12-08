# Design notes

Why the template is built the way it is. This is a discovery template I built for post-sale solutions architect work, not an official tool.

## One account record

Every stage reads and writes one JSON account record, checked against `discovery_template/account_record.schema.json`. The schema fixes the top-level shape: identity, owners, claims, and one payload slot per stage. Each slot is an open object, so the schema does not check what is inside a payload. The stage writers in code check their own inputs and refuse bad ones: a blank kickoff person, a rollout owner who did not attend the kickoff, an adoption state other than in-use or not-in-use. Beyond those checks, nothing validates the shape of what ends up inside a payload. My read: a single validated record is the part that makes the playbooks checkable, so it stays at the center.

## Why skills write artifacts

Skills that have no stage in the record write a short markdown artifact instead. A person can read it, edit it, and paste it into a customer note. The record stays small and strict, and the artifacts carry the prose. Adding new record stages is a separate decision and is not part of this design.

## Why two evidence labels

A claim is either sourced, with a link, or labeled "my read". Two labels are easy to apply on a live call and easy to check in code. A third label for "unverified" would blur into "my read" in practice (my read). Gaps cover the rest: a question nobody answered stays open instead of getting a guessed answer.

## The Field Engineer boundary

The Field Engineer owns the pre-sale proof of concept and its scorecard. The solutions architect receives that work as FE handoff and never fills or edits the scorecard. A record with no field engineer is not a gap, because they may have moved on.

## What is deliberately not built

- No proof of concept scorecard writer. That stays with the Field Engineer.
- No network calls from the stages. The Jira export returns plain issues and sends nothing.
- No model calls in the tests. Checks run offline.
- No test counts or numeric badges in the README, because they go stale.
