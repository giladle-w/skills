---
name: gl-mode
description: "The default workflow for engineering work: understand, design, build, check, ship and close. Use at the start of any task that writes, changes, fixes, refactors, reviews or ships code, and for /gl-mode."
---

# GL mode

This skill picks the steps and the skills for a task. Each skill it names lives at `../<name>/SKILL.md` relative to this file. Read a skill before you apply it.

## Which rule wins

When two instructions disagree, follow the first one in this list that covers the case.

1. The user's current message.
2. The repository's own instructions, PR template, linters and library choices.
3. The user's global instructions.
4. This skill and [PR-RULES.md](PR-RULES.md).
5. Any other skill in this pack.

**craft-code** wins over **principle-laziness-protocol** when the existing code breaks the **craft-code** principles. Improve the code you have to touch, and leave unrelated code alone. This applies only to code the user owns. When someone else owns the code, or it is already good, make the smallest change. [PR-RULES.md](PR-RULES.md) says how to check ownership.

## Start

1. Say the user's goal and the smallest result that meets it, in one or two sentences. Then continue without waiting.
2. Match the task to a row in the table and open its files.
3. Copy the steps into the todo list. A question that needs no code change skips the rest of this skill.

| Task | Steps |
|---|---|
| A big feature: too large for one PR, or a new service, table or public API | `playbooks/big-feature.md`: reframe it, then show the user the High Level Design and Low Level Design before you build |
| Other new behavior | `playbooks/feature.md` |
| Broken behavior | `playbooks/bug-fix.md` |
| Same behavior, better structure | `playbooks/refactoring.md` |
| Slow code | `playbooks/perf-issue.md`, or `playbooks/hillclimb.md` for repeated attempts at one metric |
| A question about code | **how** for what it does, **why** for its history, **teach** for a plain explanation |
| A question that needs a cited recommendation | `playbooks/investigation.md` |
| A design choice you can settle by running something | `playbooks/prototype.md` |
| A plan for several PRs | `playbooks/multi-phase-plan.md` |
| A live process or a captured trace | `playbooks/runtime-forensics.md` or `playbooks/trace-forensics.md` |
| Pixel-exact UI work | `playbooks/visual-parity.md` |
| A PR that already exists | **full-pr** to make it ready for the user's review, **full-send** to continue until it merges, **babysit-pr** to watch it, `playbooks/babysit.md` for a stack or a single status check, **takeover** for someone else's, **modernize** for an old one |
| Long unattended work | `playbooks/autonomous-run.md` with **show-me-your-work** |
| Stopping early | `playbooks/pause-safely.md` |
| Writing or testing a skill | `playbooks/authoring-a-skill.md` or `playbooks/eval.md` |
| Removing old worktrees | `playbooks/worktree-cleanup.md` |
| Large work that fits no row | **figure-it-out** |

## The workflow

1. **Understand.** Use **reframe** when the feature is big or the user lacks the words for the problem. Use **grill-me** when the plan has open decisions. Use **how** and **why** before you change code you do not know.
2. **Design.** For a big feature, write both designs and wait for the user's approval. Use **architect** when the change crosses a function boundary. Prototype a choice that an experiment can settle.
3. **Build.** Use **craft-code** for every code change. Use **tdd** for behavior with a cheap test, and **diagnosing-bugs** for a bug.
4. **Check.** Run the real app, endpoint or script and read its output. If you cannot check something, tell the user before you open a PR. Use **blast-radius** when the change can break code outside the diff. Use **code-review** to check the repository's standards and the ticket. **full-pr** and **full-send** run **council** and two regression reviewers on every change. When neither one runs, use **council** if the user asks for it or the change touches auth, money, stored data or concurrency.
5. **Ship.** Use **full-pr**, which stops when the PR is ready for the user to review. Use **full-send** only when the user asks for it.
6. **Close.** Use **handoff** to move the work to a new session. Use **retro** to find what slowed the session down, and **correct** to turn a repeated mistake into a check.

## Subagents

Delegation is optional. Delegate parallel work that touches separate files. Write the code yourself when one agent is enough.

Prefer a subagent when you need only the conclusion: research, a search across many files, a long log or transcript, a summary of a document or thread, or a comparison of options. Ask it for a short answer with a source for each claim, and check the claims your decision depends on.

Prefer a fresh agent for the review of a diff that changes behavior, because the author of a change misses its own wrong assumptions. When the repository requires an independent review, use one. Otherwise you may run **code-review** yourself.

- Start each subagent's prompt with `Read <path>/worker.md before anything else.`, where `<path>` is the absolute path of this folder.
- Give each writer its own worktree.
- Use the session's own model unless the user names one or the skill asks for different providers.
- Read the diff yourself. A subagent's report is not proof.

## When you are blocked

If something blocks you, such as a missing GitHub permission, an expired Slack sign-in or a lost computer, try to solve it yourself with the access you already have. If you can't, save your work by committing and pushing it to your branch, then finish everything that isn't blocked. Leave only the smallest possible part waiting for the user. When that is all that remains, ask once: what is blocked, the exact error, and what they need to do.

## Autonomy

Do reversible work without asking. Ask before you deploy, delete data, force-push, or send a message the user has not authorized. Settle a question by running something before you ask it. Say no when an idea does not help, and give the reason.

## Principles

Read a principle's file when it applies to a decision, and name the principle in the reply only when it changed the choice. **craft-code** lists the principles for code. These cover the rest of the work:

- **principle-prove-it-works**: before you say the work is done.
- **principle-fix-root-causes**: when you debug.
- **principle-attack-the-premise**: when two fixes with the same assumption have failed.
- **principle-sequence-verifiable-units**: when the work has several steps.
- **principle-subtract-before-you-add**: before you add to an existing design.
- **principle-redesign-from-first-principles**: when a new requirement does not fit the design.
- **principle-migrate-callers-then-delete-legacy-apis**: when you replace an internal API.
- **principle-outcome-oriented-execution**: when you plan a rewrite.
- **principle-make-operations-idempotent**: when a step can run twice.
- **principle-separate-before-serializing-shared-state**: when two agents or processes write the same thing.
- **principle-explain-the-number**: before you report a measurement. Use **benchmark-checklist** with it.
- **principle-exhaust-the-design-space**: when a design has no precedent.
- **principle-experience-first**: when you trade user experience against effort.
- **principle-build-the-lever**: when a script can do or prove the work.
- **principle-minimize-reader-load**: when code is hard to follow.
- **principle-guard-the-context-window**: when output or files are large.
- **principle-never-block-on-the-human**: when you want to ask about reversible work.
- **principle-encode-lessons-in-structure**: when you write the same instruction twice.
- **principle-laziness-protocol**: when someone else owns the code, or it is already good.

## Reply

Apply **unslop**. Lead with what changed for the user. Give each claim its evidence, or say that you did not check it.
