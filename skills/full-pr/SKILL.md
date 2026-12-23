---
name: full-pr
description: "Take a change from its current state to a merged PR: prove it, open the PR, keep it green, ask people for review in Slack, and let auto-merge land it after a human approves. Use when the user says 'full pr', 'full-pr', 'full send' or 'full stop' about a change or PR."
---

# Full PR

Finish the change and keep working on its PR until it merges. A human approval is the only step you wait for. Follow [PR-RULES.md](../gl-mode/PR-RULES.md) throughout.

If the user says not to merge, do not merge by any method, and turn auto-merge off if it is on. Stop and report when the PR is green and approved.

## What this authorizes

- Commit, push and rebase this task's branch.
- Run any test or app check the change needs.
- Turn on auto-merge under the PR rules.
- Send the review request in step 5 to the two people it names, once each per PR.

It does not authorize deploys, data deletion, other Slack messages, or changes to other PRs.

## Steps

1. **Finish the change.** Create a branch if you are on the default branch. Build with **craft-code**.
2. **Prove it.** Run the changed behavior in the real app, endpoint or script. Save the output for the PR body.
3. **Open the PR.** Use **file-pr**. If the PR exists, update it.
4. **Get it green.** Use **babysit-pr**. Fix failing checks and conflicts. Answer every review comment, and resolve its thread after the fix is pushed or the reply is posted. Turn on auto-merge when the PR rules allow it.
5. **Ask for review.** Do this once the required checks pass, apart from checks that wait for an approval. See the next section.
6. **Stay until it merges.** Keep watching. Fix new failures, conflicts and comments. When the PR merges, read its state from GitHub to confirm it.
7. **Report.** Give the PR link, the merge commit, the proof, who was asked for review, and the choices you made.

## Ask for review in Slack

Send one direct message to each of these people:

1. **The default reviewer** named in the user's global instructions. If none is named, ask the user once.
2. **The best owner of the code.** Pick the person who can approve the PR and knows the changed lines best. Read `CODEOWNERS` for the changed paths, then compare its people with the recent authors and reviewers of those files from `git log` and merged PRs. If the best owner is the default reviewer, send one message.

Skip the user, the PR author, bots, people who have left, and anyone who cannot approve the PR. If that leaves nobody, tell the user.

Find each person with the Slack user search, and match the full name or email. If two people match, ask the user which one. Never guess.

Before you send, check whether you or the user already sent this PR to that person.

Write two sentences at most, in the user's voice, and then the link. Say what gets better for users or the team, and how big the review is. Name the part that needs the person's eye when there is one. Leave out CI status, process and flattery.

> Hey Dana, retried payments no longer charge the customer twice. It's about 80 lines, and the retry key in `charge.go` is the part worth your eye: <link>

Do not send reminders. If a push made an approval stale, tell the user at once, because the reviewer has to look again. If the PR waits for more than one working day, tell the user and suggest a person to ask.

## When you are blocked

Ask the user when you cannot prove the change, the goal is unclear, another PR made this one obsolete, or the next step is not authorized. Give the PR link, the blocker and your recommendation.
