---
name: device-policy-plan
description: Plans the device management policies for a customer, covering allowed team IDs, the extension allowlist, and how to reset an allowlist. Use when discovery shows company devices are managed or the customer wants to stop personal account sign-in. Not for identity provider setup, use sso-setup-plan (planned), and not for data decisions, use privacy-and-data-review (planned).
metadata:
  maturity: draft
---

# Device policy plan

Plan the policies the customer's device management team will push. Product facts live in `references/device-policy.md`.

## Use it when

- The `mdm-allowed-team-ids` discovery question is open.
- The customer wants to limit which extensions can be installed.

## Not for

- SSO or SCIM. Use sso-setup-plan (planned) and scim-and-groups-plan (planned).
- Privacy decisions. Use privacy-and-data-review (planned).

## Inputs

- The account record after discovery.
- The customer's device management tool and the name of its admin.
- The customer's team ID, from the dashboard.
- The list of extensions the customer trusts, if they want an allowlist.

## Steps

1. Allowed team IDs: list the team IDs company devices may sign in to, and give the list to the device management admin for the `AllowedTeamId` policy. The behavior is in the reference.
2. Decide whether the customer needs an extension allowlist at all. It is optional.
3. If yes, choose the model from the reference: an approved set with no wildcard, or a few denials next to a wildcard. Read the reference's allowlist rows aloud with the admin before anything is pushed.
4. Say which layer sets it, the dashboard or the `AllowedExtensions` policy, and read the precedence row.
5. Write the reset steps before you push anything. The reference gives the order. Do not clear the dashboard field first.
6. Pick a small pilot device group and write its size down with the admin (my read).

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
- Choices about groups, sizes and timing say "(my read)".

## Watch for

- An allowlist entry that blocks more than the customer meant.
- A reset done in the wrong order.
- A team ID typo that locks out the whole team.

## Next skill

network-readiness (planned), or agent-governance-plan (planned).
