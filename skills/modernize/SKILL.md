---
name: modernize
description: >-
  For getting old prs up to date. Use when asked to rebase a pr or
  "modernize".
---

# Modernize

Follow [PR-RULES.md](../gl-mode/PR-RULES.md) for every branch update.

Modernize the idea, not just the branch. A clean merge does not prove the PR
still belongs.

## Guardrails

- Use a disposable worktree if the active checkout is dirty or in use.
- Modernizing authorizes merging the base into the PR branch and pushing
  it, nothing else, unless the user asked for a rebase. Never merge the PR, close, retarget, or post unasked PR comments (`leaving-pr-comments` if
  asked).

## Check intent and drift

Fetch latest base and PR head, record the PR head SHA, and read the
PR's goal, reviews, and full diff. Inspect commits and merged/open PRs on the
base branch since divergence for conceptual conflicts:

- Was the problem already solved or replaced?
- Did APIs, types, schemas, or ownership boundaries change?
- Was the touched code deleted, moved, or intentionally simplified?
- Would landing this restore old behavior or create two ways to do the same
  thing?

## Choose a disposition before pushing

- **MODERNIZE:** Goal and shape still fit. Merge the fetched base into the branch per the PR rules, resolve
  conflicts to preserve intent and newer invariants (reassess if a conflict
  reveals an architecture clash), inspect the final diff against the base, run
  focused checks, and push.
- **REWORK:** Goal still holds, but a mechanical update keeps the wrong design.
  Explain the smallest rewrite and stop before pushing unless rework was asked.
- **CLOSE:** Superseded, obsolete, or not worth the cost. Cite concrete
  evidence and stop. Do not update or close without permission.

## Report

Lead with `MODERNIZE`, `REWORK`, or `CLOSE` and the reason. Include clickable
PR link, meaningful base-branch changes or conceptual conflicts, update/push
and check results, and the remaining decision or unverified gaps.
