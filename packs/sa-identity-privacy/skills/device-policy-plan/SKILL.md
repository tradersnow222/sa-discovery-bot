---
name: device-policy-plan
description: Plans the device management policies for a customer, covering allowed team IDs, the extension allowlist, and how to reset an allowlist. Use when discovery shows company devices are managed or the customer wants to stop personal account sign-in. Not for identity provider setup, use sso-setup-plan, and not for data decisions, use privacy-and-data-review.
metadata:
  maturity: draft
---

# Device policy plan

Plan the policies the customer's device management team will push. Product facts live in `references/device-policy.md`.

## Use it when

- The `mdm-allowed-team-ids` discovery question is open.
- The customer wants to limit which extensions can be installed.

## Not for

- SSO or SCIM. Use sso-setup-plan and scim-and-groups-plan.
- Privacy decisions. Use privacy-and-data-review.

## Inputs

- The account record after discovery.
- The customer's device management tool and the name of its admin.
- The customer's team ID, from the dashboard.
- The list of extensions the customer trusts, if they want an allowlist.

## Steps

1. Allowed team IDs: list the team IDs company devices may sign in to. Any other team ID is logged out. Personal accounts are the reason this exists.
2. Decide whether the customer needs an extension allowlist at all. It is optional.
3. If yes, choose the model. To allow only a trusted set, list those entries and no wildcard. Any entry blocks everything not listed. To block a few and allow the rest, add a wildcard entry set to true next to the denials.
4. Remember the device policy overrides the admin portal value and the user setting.
5. Write the reset steps before you push anything. To go back to allow all, push the wildcard set to true, wait for clients to pick it up, and only then clear the field. Clearing the field first leaves the old policy in place on devices.
6. Pilot on one small device group before the whole fleet (my read).

## Output

A plan note that starts with the shared artifact header.

```markdown
# Device policy plan

## Allowed team IDs
## Extension allowlist
## Reset steps
```

## Evidence

- Product facts link the page in `references/device-policy.md`.
- Choices about groups and timing say "(my read)".

## Watch for

- Adding one entry to the extension allowlist and blocking everything else by accident.
- Clearing the admin portal field and expecting devices to reset.
- A team ID typo that locks out the whole team.

## Next skill

network-readiness, or agent-governance-plan.
