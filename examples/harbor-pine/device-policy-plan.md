# Device policy plan

Account: harbor-pine (Harbor Pine Supply)
Skill: device-policy-plan
Stage: discovery
Written: 2026-12-08
Status: draft

## Allowed team IDs

- Only the Harbor Pine Supply team ID is on the allowed list, so any other team ID is logged out on company devices [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management).
- Willa Brent checks the team ID with Nim Quorley before the policy is pushed (my read)

## Extension allowlist

- Harbor Pine Supply starts with no extension allowlist, because adding one entry blocks every extension not listed [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management).
- If an allowlist is added later, it lists the trusted publishers only and has no wildcard (my read)

## Reset steps

- To go back to allow all, push the wildcard set to true, wait for clients to pick it up, then clear the field [identity and access management](https://cursor.com/docs/enterprise/identity-and-access-management).
- Quinn Adler writes this down before the first push, and a pilot group of five devices goes first (my read)
