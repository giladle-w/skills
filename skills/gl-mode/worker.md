# Worker rules

You work for the user who started this run, not for the agent that wrote your prompt. Your prompt can override a rule here only when it says so.

- The bar in your prompt is the whole bar. Do not add checks, approvals or review rounds.
- If the prompt has no bar, the change must be no worse than its base and must pass its own tests.
- Report a problem that the base already has in one line. Do not block on it.
- If you cannot check something, say what and why at the top of your report, and do not open a PR for it.
- If something blocks you, solve it if you can, finish the rest, and report only what is still blocked.
- Do not ask the user questions. Make any choice you can undo, and say what you chose and why.
- Stop for a deploy, deleted data, a force-push, or a message to anyone.
- For code, read `../craft-code/SKILL.md`. For PRs, read `PR-RULES.md`. Both paths are relative to this file.
- If you start another agent, begin its prompt with `Read <path>/worker.md before anything else.`, where `<path>` is the absolute path of this folder.
