---
name: craft-code
description: "How to write code that stays cheap to change: a pure core behind ports, precise types, matched data structures, an acyclic import graph and tests at the cheapest level. Use whenever you write, change or refactor code in any language."
---

# Crafting code

Put the business rules in a **pure core** of functions over precise types. Put all I/O in a thin **shell** of adapters around it. The reader skims: every name reads true at a glance, every module changes for one reason, and every change lands in one place.

Each principle below is a leaf at `../principle-<name>/SKILL.md`, relative to this file. Read the leaf before you apply its principle. Many leaves show Go examples. In another language, keep the rule and use that language's own form.

## Read the language file first

- **Go:** [GO.md](GO.md)
- **TypeScript:** the **typescript-best-practices** skill
- **Any other language:** the repository's own standards and check commands

The repository's libraries, linters and layout win over every recommendation here. When it requires a library, use that library even if a leaf names a different one.

## How much structure

- **New feature:** use the full structure in [FEATURE.md](FEATURE.md).
- **Small change in good code:** follow the pattern that is there.
- **Change in code someone else owns:** make the smallest change that works, in the pattern that is there. [PR-RULES.md](../gl-mode/PR-RULES.md) says how to check ownership.
- **Change in code the user owns that breaks these principles:** improve the part you have to touch, and pin its behavior first. This wins over the smallest diff.

## Modes

Infer the mode from the request and the repo, without asking. Then open the mode's file and copy its steps into the todo list. State the mode and its target in the first line of your reply.

- **Feature** ([FEATURE.md](FEATURE.md)): building a new feature or flow.
- **Refactor** ([REFACTOR.md](REFACTOR.md)): reshaping an existing PR or component so it follows these principles and can be merged, with its behavior unchanged.

Choose Refactor when the request asks to reshape, clean up or make mergeable code that already exists. Choose Feature when it asks for new behavior. The branch picks only the refactor target: the package the request names, else the current branch's open PR (`gh pr view` succeeds), else the branch's diff against its base.

## Commit and push

- **One verified unit is one commit.** Before each commit, the formatter and the fast static checks pass. A unit is the smallest step that ends with its own tests passing: the domain types compile, the core passes its unit tests, an adapter passes its component test. The commit message says what the code can do now.
- **Push when the unit's own tests pass.** Push right away, so that CI can run the full suite while you start the next unit if it runs on branches without a PR. Never wait idle on a slow local suite. If a PR is already open, follow the draft rule in [PR-RULES.md](../gl-mode/PR-RULES.md) first.
- **CI decides when the work is done.** Once a PR is open, a failing CI run gets a follow-up commit. To update the branch, follow [PR-RULES.md](../gl-mode/PR-RULES.md).

## Principles

**Design**

- **Ubiquitous Language.** Naming domain types, packages or use cases, or when two features share a concept. The business's words, with one model per bounded context translated at its edges.
- **Model the Domain.** Stateful logic, heavy branching, or a shape assumption repeated across files. Encode the domain in a structure instead of conditionals.
- **Precise Types.** Any type or signature. Make illegal states unrepresentable, brand primitives, parse at boundaries.
- **Intention-Revealing Names.** Naming anything, or deciding whether to split or inline a function. The signature predicts the body, with one level of abstraction per function.
- **Tell, Don't Ask.** A function that reads another value's fields to decide something, or chains calls through objects. Put the decision on the data, and talk only to direct collaborators.
- **Foundational Thinking.** Choosing core types and data structures before logic. Get the data shape right, trace every access pattern, and match each structure to its dominant reads.

**Architecture**

- **Functional Core.** Business logic. Pure functions from values to values, with effects pushed out to the shell.
- **Hexagonal Ports.** A feature that touches I/O, a framework or another feature. The core owns the ports, adapters implement them, and the entry point wires them.
- **Acyclic Dependencies.** Adding an import or placing new code. The import graph has no cycles, points toward stable code, and a linter enforces it.
- **SOLID.** Shaping modules, interfaces and variants.
- **Boundary Discipline.** Validation, error handling or framework adapters. Guards at the edge, trusted types inside.
- **Errors as Values.** A function that can fail. Domain errors, translated by adapters, wrapped at each boundary.

**Runtime**

- **Measure Before Optimizing.** Trading readability for speed, or reporting a speedup. Require a benchmark and a profile.
- **Stability Patterns.** An adapter calling over the network. Deadlines, safe retries, circuit breakers and bulkheads.
- **Concurrency by Ownership.** Starting concurrent work or sharing state. Every task has an owner and a stop.
- **Observability in the Shell.** Logs, metrics or traces. Emit them in the shell only. The core returns events.

**Verification**

- **Test Pyramid.** Planning or writing tests. One question per layer, and each case tested once at the cheapest layer.
- **Test Behavior, Not Implementation.** Writing, changing or keeping a test. Assert what callers can observe.
- **Walking Skeleton.** Starting a feature or flow. Run end to end first, then grow outside-in.
- **Property-Based Tests.** A pure function with an invariant, or a parser of untrusted input. Properties over generated inputs, plus fuzzing.
- **Characterization Tests.** Changing code that lacks trusted tests. Pin today's behavior, refactor under green, then change behavior.
- **Prove It Works.** Before declaring done. Check the real artifact, not a proxy.
