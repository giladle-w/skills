---
name: handoff
description: Compact the current conversation into a handoff, sent as the final chat message, ready to copy and paste to an agent on another computer.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff summarising the current conversation so a fresh agent can continue the work on a different computer.

Deliver it as your final chat message, so the user can copy that one message and paste it into a new session. Do not save it to a file.

- Finish all tool calls first. The handoff is the last thing you send.
- The message is the handoff and nothing else: no intro, no sign-off, no question to the user.
- Write plain Markdown, and do not wrap the whole handoff in a code fence.
- Address it to the next agent, who has not seen this conversation. Use full URLs.
- Include everything the next agent needs, even where general reply-style rules ask for a shorter answer.

## Assume this computer is gone

The next agent has only this message and what it can reach over the network. It cannot open local files, worktrees, stashes, unpushed commits, temporary files, logs, running processes, local databases, or this chat.

Before you write the handoff:

1. List everything the next agent needs, and check where each item lives. Run `git status`, `git stash list` and `git log @{u}..` in every repository and worktree this session used. If a branch has no upstream, treat its commits as unpushed.
2. Commit and push this session's unfinished work to its own branch. Never push it to the default branch, never force-push, and leave out secrets and changes this session did not make. Confirm that the remote has the commit.
3. Put everything else in the message itself: plans, notes, decisions, findings, the log lines or command output that matter, and the diff of any work you could not push. Summarise long material, but keep exact values, errors and commands.

For each repository, give the clone URL, the branch, the full commit SHA and the PR URL if there is one. Write file paths relative to the repository root.

Mention a local path only to say what is lost or must be set up again, such as an environment file, a login or a running service. Give the steps to recreate it, and name secrets without their values.

Before you send it, read each reference and ask whether it opens on a new computer. If it does not, replace it with its content. If something needed can be neither pushed nor included, say so at the top of the handoff.

## What to write

Start the handoff with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section, naming which skills the next agent should call the Skill tool for. If a skill may not be installed on the other computer, also say in one line what it does.

Link to content instead of repeating it only when it is already online: pushed commits, PRs, issues and shared documents. Include the content of anything that exists only on this computer.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the handoff accordingly.
