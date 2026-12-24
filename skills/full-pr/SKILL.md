---
name: full-pr
description: "Take a change to a green PR and hand it to the user for their own review. Prove the change, have four agents review it, open the PR, and fix CI, conflicts and comments until it is ready. Never merges and never sends a Slack message. Use when the user says 'full pr', 'full-pr' or 'full stop', or asks for a PR without saying to merge it."
---

# Full PR

Finish the change, keep working until its PR is green, then give it to the user to review. Follow [PR-RULES.md](../gl-mode/PR-RULES.md) throughout. To go on until the PR merges, the user says "full send", which runs **full-send**.

## What this authorizes

- Commit to this task's branch, merge the base branch into it, and push.
- Run any test or app check the change needs.
- Reply to review comments on this PR with **leaving-pr-comments**.

It does not authorize a merge, auto-merge, a Slack message, a review request, a deploy, data deletion, or a change to another PR.

## Steps

If the PR already exists and auto-merge is on, turn it off before you start.

1. **Finish the change.** Create a branch if you are on the default branch. Build with **craft-code**.
2. **Prove it.** Run the changed behavior in the real app, endpoint or script. Save the output for the PR body.
3. **Review it.** Run the four reviewers in the next section, and fix or reject every finding.
4. **Open the PR.** Check the list under "Before you open a PR" in the PR rules first. Use **file-pr**. If the PR exists, update it.
5. **Get it green.** Use **babysit-pr**. Fix failing checks and conflicts. Answer every review comment, and resolve its thread after the fix is pushed or the reply is posted. This step ends when the required checks pass, apart from checks that wait for an approval, the PR is not a draft and has no conflicts, and no review thread is open.
6. **Hand it over.** Stop the watcher and send the reply below.

**Reply:** the PR link first, then what changed, the proof, what the reviewers found, the size of the diff, and the one or two places that most need the user's eye.

## Review the change

Start four reviewers in parallel. Give each one the goal, the diff, and the way to run the change. No reviewer edits the branch or pushes. The regression reviewers may write scripts and use temporary worktrees, and they remove them afterwards.

- **Two council reviewers.** Use **council** with the newest Astra (GPT) and Neon (Gemini) models instead of its default three. Ask both to judge the change from two sides:
  - **Future code:** what the next change here will cost, what this one locks in, and what will be hard to undo.
  - **Product:** whether it solves the user's problem, and what a user would find missing, confusing or worse than before.
- **Two regression reviewers.** Use two fresh subagents. Both look for behavior that worked before and does not work now:
  - One uses [blast-radius](../blast-radius/SKILL.md) to trace the callers and consumers outside the diff.
  - The other runs the existing behavior on the base, in its own worktree, and on the branch, and compares the output.

Check every finding against the code before you act on it. If Astra or Neon is not available, use another model from the same provider and tell the user.

Run one round. Run a second round only when a fix changed behavior, and give the reviewers only that fix. If the second round still finds a real problem, fix it and tell the user before you go on. These limits replace the scores, the repeated rounds and the PR table in **council**. After the PR is open, run one round on any fix that changes behavior before you push it. Put a short summary of the findings in the PR body.

## When you are blocked

Ask the user when you cannot check or prove part of the change, the goal is unclear, another PR made this one obsolete, or the next step is not authorized. Give the PR link, the blocker and your recommendation.
