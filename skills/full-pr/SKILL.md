---
name: full-pr
description: "Take a change to a green PR and hand it to the user for their own review. Prove the change, open the PR, and fix CI, conflicts and comments until it is ready. Never merges and never messages anyone. Use when the user says 'full pr', 'full-pr' or 'full stop', or asks for a PR without saying to merge it."
---

# Full PR

Finish the change, keep working until its PR is green, then give it to the user to review. Follow [PR-RULES.md](../gl-mode/PR-RULES.md) throughout. To go on until the PR merges, the user says "full send", which runs **full-send**.

## What this authorizes

- Commit, push and rebase this task's branch.
- Run any test or app check the change needs.

It does not authorize a merge, auto-merge, a Slack message, a review request, a deploy, data deletion, or a change to another PR.

## Steps

1. **Finish the change.** Create a branch if you are on the default branch. Build with **craft-code**.
2. **Prove it.** Run the changed behavior in the real app, endpoint or script. Save the output for the PR body.
3. **Open the PR.** Use **file-pr**. If the PR exists, update it. If auto-merge is on, turn it off.
4. **Get it green.** Use **babysit-pr**. Fix failing checks and conflicts. Answer every review comment, and resolve its thread after the fix is pushed or the reply is posted.
5. **Hand it over.** Stop when the required checks pass, apart from checks that wait for an approval, the PR has no conflicts, and no review thread is open. Stop the watcher.

**Reply:** the PR link first, then what changed, the proof, the size of the diff, and the one or two places that most need the user's eye.

## When you are blocked

Ask the user when you cannot prove the change, the goal is unclear, another PR made this one obsolete, or the next step is not authorized. Give the PR link, the blocker and your recommendation.
