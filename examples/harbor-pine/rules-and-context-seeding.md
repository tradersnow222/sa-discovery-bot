# Rules and context seeding

Account: harbor-pine (Harbor Pine Supply)
Skill: rules-and-context-seeding
Stage: rollout-tracker
Written: 2026-12-08
Status: draft

## Team rules

- The pilot group names three conventions agents get wrong, and the first is the order number format (my read).
- Company-wide standards go in a team rule managed from the dashboard, which needs a Team or Enterprise plan [rules page](https://cursor.com/docs/context/rules).

## Project rules

- The warehouse scheduling repository keeps its rules in `.cursor/rules` as `.mdc` files, because a plain `.md` file there is ignored [rules page](https://cursor.com/docs/context/rules).
- Willa Brent checks that one rule loads before the first session (my read).
- Rules guide the model and do not enforce, so the rule about not touching the generated folder is paired with a hook for the final say [LLM safety and controls](https://cursor.com/docs/enterprise/llm-safety-and-controls).

## Review process

- Willa Brent owns the rules for the repository, and Nim Quorley reviews each change (my read).
- The rules are reviewed after two weeks, and any that nobody noticed are removed (my read).
