---
name: handoff
description: Compact the current conversation into a handoff, sent as the final chat message, ready to copy and paste to another agent.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff summarising the current conversation so a fresh agent can continue the work.

Deliver it as your final chat message, so the user can copy that one message and paste it into a new session. Do not save it to a file.

- Finish all tool calls first. The handoff is the last thing you send.
- The message is the handoff and nothing else: no intro, no sign-off, no question to the user.
- Write plain Markdown, and do not wrap the whole handoff in a code fence.
- Address it to the next agent, who has not seen this conversation. Use absolute paths and full URLs.
- Include everything the next agent needs, even where general reply-style rules ask for a shorter answer.

Start the handoff with the date and time you wrote it, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the handoff accordingly.
