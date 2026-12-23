# PR rules

Every skill in this pack that opens, updates, watches or merges a PR follows these rules.

## Title and body

The repository's PR template and title format win. Fill in every section of the template. Use the format in **file-pr** only for what the repository does not specify.

## Draft or ready

Open the PR ready for review. Use a draft only while the change is unfinished and you still expect several pushes, so that unfinished commits do not use CI. Mark the PR ready as soon as the tests for the changed code pass locally. CI can take an hour, so start it early and finish the wider checks while it runs.

## Updating the branch

- Rebase onto the latest base branch and push with `--force-with-lease=<branch>:<sha>`, where `<sha>` is the remote head you last read.
- Before a rebase, check the remote branch for commits by someone else. If there are any, merge the base branch in and push without force.
- Update the branch when it conflicts, when new base commits touch the PR's files, or when the repository requires an up-to-date branch. Do not update it only because the base moved, since each push restarts CI.
- Resolve conflicts yourself. Keep the intent of both sides, and search the new base commits for callers of code the PR moves or deletes. Ask only when the conflict needs a product or ownership decision.
- Before you push a hand-resolved conflict or a behavior change after an approval, turn auto-merge off and confirm that it is off. Turn it on again only after a human approves the new head. Tell the user at once.
- After an approval, push only to fix a conflict, a failing check or a review comment. A push can make the approval stale.

## Tests in the PR

Keep the tests that **tdd** says to keep. Put the proof from temporary tests in the PR body, then delete those tests.

## Approval and merge

- A human approves. Never approve for the user, and never use `--admin` or another bypass.
- Turn on auto-merge as soon as the PR is ready when the base branch requires a code owner's approval and the code owners are people. A bot cannot satisfy that rule. Check with `gh api repos/<owner>/<repo>/rules/branches/<base>`, the branch protection settings and `CODEOWNERS`.
- In any other repository, leave auto-merge off until a human approves the current head. Then turn it on, or merge if the repository does not support it.
- Merge or turn on auto-merge only when **full-pr** is running and the user did not say to hold the merge.
