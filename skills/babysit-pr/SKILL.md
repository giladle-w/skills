---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR.
---

# Babysit PR

Follow [PR-RULES.md](../gl-mode/PR-RULES.md) for branch updates, drafts, approval and merging.

## Waiting

Never write your own polling or `sleep` loop. Use one watcher per PR:

- **When you wait for a person's review:** Run `pr-wait` with `--until any-change`,
  even if the harness has a watcher tool. Never use `green` for this. It prints a
  review without waking you.
- **When you wait for CI and the harness has a PR watcher tool, such as
  `watch_pull_request`:** Handle current checks and comments first, then start
  the watcher and end your turn. Stop the watcher before handing off, blocking,
  or asking the user a question.
- **Otherwise:** Run `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]`
  from this skill's directory. It exits 0 when the state is reached or the PR
  merged, 1 when you need to act, and 2 on bad input. Use `ready` to wait for CI.
  `any-change` exits at each new event, so handle the event and start it again
  until the PR merges.

A watcher tool may use its own meaning of ready. Check the two states below
yourself before you report one.

## Ready and green

- **Ready for review:** every CI check passes, the PR is not a draft, it has no
  conflicts, and every comment is answered with its thread resolved. `full-pr`
  stops here.
- **Green:** ready, a code owner of each changed file approved, nobody
  requests changes, and GitHub says the PR can merge now. `full-send` needs this
  before it merges.

GitHub alone does not prove green. It can allow a merge with open threads, and a
stacked PR can be mergeable with no approval. When the base branch does not
require code owners, `pr-wait` exits 1 and asks you to compare the approvers with
`CODEOWNERS`. When the file names no owner, one human approval is enough.

A check that waits for an approval does not block ready. Pass it to `pr-wait`
with `--ignore-check`. Do the same for a failing check that is not required only
after you proved the PR did not cause it and told the user.

If a wake needs no action, end your turn silently (never post "still waiting").
If watching fails on GitHub rate limits, check
`gh api rate_limit --jq .resources.graphql` and use REST endpoints
(`gh api repos/<owner>/<repo>/pulls/<n>` and `.../commits/<sha>/check-runs`)
when GraphQL is low.

## Reviews and CI

- Act on checks for the latest push, and on every comment that has no answer yet.
  Separate real breaks from CI flakes.
- Treat a bot and a person the same way. Verify each finding against the code,
  then fix it, or reject it with a written reason (`leaving-pr-comments`).
  Resolve the thread after the fix is pushed or the reply is posted.
- Answer comments outside a thread too, and read them again before you report
  ready, because an edited comment does not wake `pr-wait`.
- When someone requests changes, fix or answer every point and tell the user.
  Only that reviewer can approve or withdraw the request. Never dismiss it.
- Keep the PR small: prove each fix, keep a permanent test only if it clears
  the repo's testing bar, and prefer deleting or narrowing code. If review
  fixes start growing the PR meaningfully, stop immediately and check with the
  user.

## Base branch and merge

- Run `git fetch` and check `main` before calling the PR ready or merging
  (`watch_pull_request` alerts on conflicts, not `BEHIND`). Update the branch when the PR rules say so,
  and always when it is `DIRTY`.
- If another PR makes this one obsolete, unwatch, report it, and ask before
  closing unless closure was authorized.
- Merge only if explicitly requested or when **full-send** is running. Otherwise
  unwatch and report that the PR is ready.
