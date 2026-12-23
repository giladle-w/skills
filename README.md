# skills

One engineering workflow for AI coding agents: understand, design, build, check, ship and close.

- **`gl-mode`** is the entry point. It matches a task to its steps and names the skills to use.
- **`craft-code`** is how code gets written, in any language. Go rules are in its `GO.md`.
- **`full-pr`** takes a change to a green PR and stops, so you can review it.
- **`full-send`** continues until the PR merges. It asks people for review in Slack, and a human always approves.
- **`gl-mode/PR-RULES.md`** holds the only copy of the rules for size, drafts, rebases, approval and merging.

## Install

```sh
npx skills add giladle-w/skills --skill '*'
```

Install every skill, because they read each other from sibling folders.

## Set up

`full-send` asks a default reviewer for review in Slack. Name that person in your global agent instructions, not in this repository:

```md
- Default PR reviewer: <full name>
```

To use the workflow for every engineering task, add this line too:

```md
- For any task that writes, changes, reviews or ships code, load the `gl-mode` skill first.
```

## Check the pack

```sh
python3 scripts/check.py
```

It checks frontmatter, links and references between skills.

## Sources

Many skills come from poteto's pstack, Theo's tstack and Matt Pocock's skills. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
