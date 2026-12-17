---
name: engineering-functional-core
description: "Apply when writing business logic. Keep it in pure functions that take values and return values, and push time, randomness, I/O and mutation out to a thin imperative shell."
disable-model-invocation: true
---

# Functional Core

The core decides and the shell acts. Every core function is total: each input maps to an output or an error value, with no hidden reads and no writes.

- **Effects become parameters.** The core takes `now time.Time`, `id OrderID` and `seed uint64` as arguments. The shell calls `time.Now()`, generates the ID and reads the seed.
- **Hot paths may mutate locally.** A profiled hot path may reuse pooled memory behind a pure signature, following **engineering-zero-allocation**.
- **Values in, values out.** Use value receivers and return new values. Slices and maps alias in Go, so a constructor `slices.Clone`s or `maps.Clone`s whatever it keeps, and a getter clones whatever it hands out.
- **Read views are values.** When a rule needs existing state, such as the active loans per member, the shell loads that state and passes it in as a value (a `map` or a struct snapshot). An interface in a domain signature is an effect in disguise.
- **Decide inside the transaction.** For an atomic check-then-write, the port takes the decision itself: `Update(ctx, id, func(State) (State, []Event, error)) error`. The adapter loads the state, runs the pure function under its lock or transaction, and stores the result. The rule stays pure and the write stays atomic.
- **Decisions are data.** When the core must cause an effect, it returns a description of the effect (`[]Event`, `Command`) and the shell carries it out.
- **Command-query separation.** A function either answers a question or changes the world, never both.
- **Package state is constant.** A package-level `var` holds only immutable values such as sentinel errors and lookup tables. State is set up in `main`, never in `init()`.
- **Readable beats clever.** A plain `for` loop that builds a result beats a chain of generic `Map`/`Filter` helpers. Use generics for containers and algorithms, and concrete types for the domain.

The test: call the function twice with the same arguments, with no setup. If the two results can differ, an effect is hiding inside it. Lift that effect into a parameter.
