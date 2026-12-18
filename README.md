# skills

A software-construction skill pack for AI coding agents writing Go. `crafting-code` is the router: it picks Feature or Refactor mode and walks the agent through its steps. Each step points to `craft-*` principle leaves, which the agent reads only when it needs them.

## Install

```sh
npx skills add giladle-w/skills --skill '*'
```

Install every skill: the router reads its leaves from sibling folders (`../craft-<name>/SKILL.md`).

## Use

Run `/crafting-code` in your agent. It infers the mode from your request: a new feature, or refactoring the current branch's PR or a named package until it can be merged.

## Upstream copies

Five leaves are copies of poteto's `principle-*` skills, each with an `UPSTREAM.md` snapshot. `skills/crafting-code/scripts/sync-upstream.sh` reports which of them poteto has changed or deleted since the snapshot.
