---
name: crafting-code
description: "The golden path for changing Go code that has to stay cheap to change: a hexagonal pure core, precise types, O(1) data structures, an acyclic import graph, SOLID and the test pyramid. Use when implementing a Go feature, or refactoring a Go PR or component to make it mergeable."
---

# Crafting Go code

Write Go the way a Haskell programmer would if Go were the only language they had. The heart of it is a **pure core**: total functions over precise types. Around it sits a thin **imperative shell** of adapters that does all the I/O. The reader is a human who skims: every name reads true at a glance, every package changes for one reason, and every change lands in one place.

Each principle below is a leaf at `../craft-<name>/SKILL.md`, relative to this file. Read the leaf in full before you apply its principle. In your reply, name each principle that shaped a decision and the choice it changed. Cite only leaves you read this session.

## Modes

Infer the mode from the request and the repo, without asking. Then open the mode's file and copy its steps into the todo list. State the mode and its target in the first line of your reply.

- **Feature** ([FEATURE.md](FEATURE.md)): building a new feature or flow.
- **Refactor** ([REFACTOR.md](REFACTOR.md)): reshaping an existing PR or component so it follows these principles and can be merged, with its behavior unchanged.

Choose Refactor when the request asks to reshape, clean up or make mergeable code that already exists. Choose Feature when it asks for new behavior. The branch picks only the refactor target: the package the request names, else the current branch's open PR (`gh pr view` succeeds), else the branch's diff against its base.

## Commit and push

- **One verified unit is one commit.** Before each commit, `gofmt -l .` prints nothing and `go vet ./...` passes. A unit is the smallest step that ends with its own tests passing: the domain types compile, the core passes its unit tests, an adapter passes its component test. The commit message says what the code can do now.
- **Push when the unit's own tests pass.** Push right away so CI runs the full suite while you start the next unit. Never wait idle on a slow local suite.
- **CI decides when the work is done.** A failing CI run gets a follow-up commit. A pushed commit is never amended or force-pushed. To bring a branch up to date, merge the base branch into it rather than rebasing.

## Principles

**Design**

- **Ubiquitous Language.** Naming domain types, packages or use cases, or when two features share a concept. The business's words, with one model per bounded context translated at its edges.
- **Model the Domain.** Stateful logic, heavy branching, or a shape assumption repeated across files. Encode the domain in a structure instead of conditionals.
- **Type System Discipline.** Any type or signature. Make illegal states unrepresentable, brand primitives, parse at boundaries.
- **Precise Types.** Declaring a Go type. Unexported fields behind a parse constructor, sealed-interface sum types, useful-or-impossible zero values.
- **Nil Discipline.** A value can be absent, a call can fail, or you're about to write `== nil`. Use comma-ok, `(T, error)`, value-type optionals and nilaway; no `Option`/`Result` libraries.
- **Intention-Revealing Names.** Naming anything, or deciding whether to split or inline a function. The signature predicts the body, with one level of abstraction per function.
- **Tell, Don't Ask.** A function that reads another value's fields to decide something, or chains calls through objects. Put the decision on the data, and talk only to direct collaborators.
- **Foundational Thinking** (pstack's `principle-foundational-thinking`, not a `craft-*` leaf). Choosing core types and data structures before logic. Get the data shape right, trace every access pattern, and match each structure to its dominant reads.

**Architecture**

- **Functional Core.** Business logic. Pure functions from values to values, with effects pushed out to the shell.
- **Hexagonal Ports.** A feature that touches I/O, a framework or another feature. The core owns the ports, adapters implement them, `cmd/` wires them.
- **Acyclic Dependencies.** Adding an import or placing new code. The import graph is a DAG pointing toward stability, enforced by `depguard`.
- **SOLID.** Shaping packages, interfaces and variants. Each letter mapped to its Go construct.
- **Boundary Discipline.** Validation, error handling or framework adapters. Guards at the edge, trusted types inside.
- **Errors as Values.** A function that can fail. Domain errors, translated by adapters, wrapped at each boundary.

**Runtime**

- **Measure Before Optimizing.** Trading readability for speed, or reporting a speedup. Require a benchmark and a profile.
- **Fast Libraries.** Choosing a library for logging, JSON, hashing or compression. Use zerolog, go-json, xxhash or klauspost, chosen by benchmarks on the production architecture.
- **Zero Allocation.** A hot path that a profile has named. Reach 0 allocs/op with `sync.Pool`, `atomic.Pointer` snapshots and append-style APIs, then lock it in with `AllocsPerRun`.
- **Stability Patterns.** An adapter calling over the network. Deadlines, safe retries, circuit breakers and bulkheads.
- **Concurrency by Ownership.** A `go` statement, channel or mutex. Every goroutine has an owner and a stop, and fan-out uses errgroup.
- **Observability in the Shell.** Logs, metrics or traces. Use zerolog and dd-trace-go in the shell only. The core returns events.

**Verification**

- **Test Pyramid.** Planning or writing tests. One question per layer, and each case tested once at the cheapest layer.
- **Test Behavior, Not Implementation.** Writing, changing or keeping a test. Assert what callers can observe.
- **Walking Skeleton.** Starting a feature or flow. Run end to end first, then grow outside-in.
- **Property-Based Tests.** A pure function with an invariant, or a parser of untrusted input. Properties over generated inputs, plus fuzzing.
- **Characterization Tests.** Changing code that lacks trusted tests. Pin today's behavior, refactor under green, then change behavior.
- **Prove It Works.** Before declaring done. Check the real artifact, not a proxy.

## Upstream copies

The `craft-*` leaves that have an `UPSTREAM.md` are copies of poteto's `principle-*` leaves. Your copy is the source of truth. `UPSTREAM.md` is a snapshot of poteto's version at the time it was copied. Run `scripts/sync-upstream.sh` to see which leaves he has changed or deleted since then. After merging the changes you want into your copies, run it with `--accept` to move the snapshots forward.
