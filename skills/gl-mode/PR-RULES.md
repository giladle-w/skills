# PR rules

Every skill in this pack that opens, updates, watches or merges a PR follows these rules.

## Size and ownership

Before you design the change, read `CODEOWNERS` for the paths it touches. The last matching line in the file decides who owns a path. The user owns the path when that line lists them or a team they belong to. Check the team with `gh api orgs/<org>/teams/<team>/memberships/<login>`. If you cannot tell, treat the path as not owned.

- **The user owns every path.** The PR can be big when the change needs it. Keep it to one goal, and improve poor code with **craft-code**.
- **Someone else owns a path.** Make the PR small and easy to review. Aim for fewer than 100 added and 100 removed lines, not counting generated files. Follow **principle-laziness-protocol**: change only what the goal needs, keep the pattern that is there, and tell the user about any cleanup you left out.
- **Mixed ownership.** Split the work by owner when each PR works on its own. Put the small PR first when the other needs it. Do not split further than that, because many PRs also cost reviewers time.

If the repository has no `CODEOWNERS`, the user owns the paths only when the repository is theirs.

## Title and body

The repository's PR template and title format win. Fill in every section of the template. Use the format in **file-pr** only for what the repository does not specify.

## Before you open a PR

Open a PR only when all of these are true:

- The change is finished, and the tests for the changed code pass locally.
- You ran every changed behavior and read the output.
- Every review finding is fixed, or rejected with a reason.
- No question about the change is open.

**If you cannot check something, tell the user before you open the PR.** Say what is unchecked, why, what could break, and what would make it checkable. Then wait for the user's decision. If they accept the risk, name it in the PR body. A test suite that only CI can run does not count as unchecked, but the changed behavior itself does.

When you find an unchecked behavior or an open issue on a PR that already exists, tell the user at once. Do not call the PR ready until it is settled.

Open the PR ready for review, not as a draft. Keep unfinished work on the branch without a PR. If an open PR needs several more pushes, turn it back into a draft until the work is finished, so that unfinished commits do not use CI. Mark it ready as soon as the list above is true again.

## Updating the branch

- Merge the latest base branch into the PR branch and push without force. Rebase or force-push only when the user asks for it.
- Update the branch when it conflicts, when new base commits touch the PR's files, or when the repository requires an up-to-date branch. Do not update it only because the base moved, since each push restarts CI.
- Resolve conflicts yourself. Keep the intent of both sides, and search the new base commits for callers of code the PR moves or deletes. Ask only when the conflict needs a product or ownership decision.
- Before you push a hand-resolved conflict or a behavior change after an approval, turn auto-merge off and confirm that it is off. Turn it on again only after a human approves the new head. Tell the user at once.
- After an approval, push only to fix a conflict, a failing check or a review comment. A push can make the approval stale.

## Tests in the PR

Keep the tests that **tdd** says to keep. Put the proof from temporary tests in the PR body, then delete those tests.

## Approval and merge

- A human approves. Never approve for the user, and never use `--admin` or another bypass.
- Turn on auto-merge as soon as the PR is ready when the base branch requires a code owner's approval, every changed path has a code owner, and the code owners are people. A bot cannot satisfy that rule. Check with `gh api repos/<owner>/<repo>/rules/branches/<base>`, the branch protection settings and `CODEOWNERS`.
- In any other case, leave auto-merge off until a human approves the current head. Then turn it on, or merge if the repository does not support it.
- Merge or turn on auto-merge only when **full-send** is running and the user did not say to hold the merge.
