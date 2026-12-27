---
name: full-send
description: "Take a PR all the way to merged: get it ready, ask people for review in Slack, and let auto-merge land it after a human approves. Use only when the user says 'full send' or 'full-send', or asks to keep going until the PR merges."
---

# Full send

Finish the change and keep working on its PR until it merges. A human approval is the only step you wait for. Follow [PR-RULES.md](../gl-mode/PR-RULES.md) throughout.

If the user says not to merge, do not merge by any method, and turn auto-merge off if it is on. Stop and report when the PR is green.

## What this authorizes

- Commit to this task's branch, merge the base branch into it, and push.
- Run any test or app check the change needs.
- Reply to review comments on this PR with **leaving-pr-comments**.
- Turn on auto-merge under the PR rules.
- Create one Routine that checks this PR every 30 minutes, and delete it when the PR merges or closes.
- Send the Slack review request in step 3 to the people it names, without asking the user first. Send one message per person for each approval the PR needs.
- Send the Slack re-review requests described under "Ask for a re-review", without asking the user first.

It does not authorize deploys, data deletion, other Slack messages, or changes to other PRs.

## Steps

1. **Get the PR ready.** Follow steps 1 to 5 of [full-pr](../full-pr/SKILL.md), which include its four-agent review, but turn auto-merge off only when the PR rules or the user require it.
2. **Turn on auto-merge.** The PR rules say whether to do it now or after a human approves.
3. **Ask for review.** Do this once the PR is ready for review. See the next section.
4. **Stay until it merges.** Wait for the review as described under "Wait for the review". Fix new failures, conflicts and comments. When the PR merges, read its state from GitHub to confirm it.
5. **Report.** Give the PR link, the merge commit, the proof, who was asked for review, and the choices you made.

## Ask for review in Slack

Send one direct message to each of these people:

1. **The default reviewer** named in the user's global instructions. If none is named, ask the user once.
2. **The best owner of the code.** Pick the person who can approve the PR and knows the changed lines best. Read `CODEOWNERS` for the changed paths, then compare its people with the recent authors and reviewers of those files from `git log` and merged PRs. If the best owner is the default reviewer, send one message.

Skip the user, the PR author, bots, people who have left, and anyone who cannot approve the PR. If that leaves nobody, tell the user.

Find each person with the Slack user search, and match the full name or email. If two people match, ask the user which one. Never guess.

Before you send, check whether you or the user already sent this PR to that person.

Write two sentences at most, in the user's voice, and then the link. Say what gets better for users or the team, and how big the review is. Name the part that needs the person's eye when there is one. Leave out CI status, process and flattery.

> Hey Dana, retried payments no longer charge the customer twice. It's about 80 lines, and the retry key in `charge.go` is the part worth your eye: <link>

### Ask for a re-review

When you have fixed or answered every point in a person's review, pushed, and CI passes, send that person one Slack message asking for a re-review. Say what changed since their review, and link the PR. Send one message per review round, not one per comment. Skip it if they have already approved and the approval still stands.

If a person's approval was dismissed, send them one message that says what changed since they approved, and tell the user.

Do not send any other reminders. If the PR waits for more than one working day, tell the user and suggest a person to ask.

## Wait for the review

1. Stop the harness's own PR watcher if one is running, because it can ignore comments and approvals.
2. Right after you send the Slack request, run the **babysit-pr** script in the background: `pr-wait <pr> --until any-change`. Set it to wake you when it exits, then end your turn.
3. If the harness can schedule a Routine that continues this task, create one that runs every 30 minutes. Its prompt: check the PR for a review or comment with no answer, handle it, start `pr-wait` again if it is not running, and end silently if there is nothing to do.
4. On each wake, read every new review and comment, including approvals. Fix or answer each one at once, ask for a re-review when the rules above say so, then start `pr-wait` again.
5. When the PR merges or closes, stop `pr-wait` and delete the Routine.

## When you are blocked

Ask the user when you cannot check or prove part of the change, the goal is unclear, another PR made this one obsolete, or the next step is not authorized. Give the PR link, the blocker and your recommendation.
