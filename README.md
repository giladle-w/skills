# skills

A software-construction skill pack for AI coding agents, written for Go. `craft-code` is the router: it picks Feature or Refactor mode and walks the agent through its steps. Each step points to `principle-*` leaves, which the agent reads only when it needs them.

## Install

```sh
npx skills add giladle-w/skills --skill '*'
```

Install every skill: the router reads its leaves from sibling folders (`../principle-<name>/SKILL.md`).

## Use

Run `/craft-code` in your agent, or just ask it to write or change code. It infers the mode from your request: a new feature, or refactoring the current branch's PR or a named package until it can be merged.

## Shared with pstack

The leaves use the same `principle-*` prefix as poteto's [pstack](https://github.com/cursor/plugins/tree/main/pstack). Six of them are verbatim copies of pstack's leaves (model-the-domain, type-system-discipline, boundary-discipline, test-behavior-not-implementation, prove-it-works, foundational-thinking), so the pack stands alone and installs cleanly next to pstack.
