---
name: engineering-property-based-tests
description: "Apply when a pure function has an invariant, or code parses untrusted input. State the invariant as a property that holds for every generated input, and fuzz every parser. One property replaces dozens of table rows."
disable-model-invocation: true
---

# Property-Based Tests

A table row checks one example. A property checks a law over every input the generator produces, and the generator finds the edge cases you didn't think of. This is QuickCheck, done in Go.

- **Look for these laws:**
  - **Round-trip.** `Parse(Format(x)) == x`.
  - **Idempotence.** `Normalize(Normalize(x)) == Normalize(x)`.
  - **Invariant preserved.** The total balance is unchanged after any transfer.
  - **Oracle.** The fast version agrees with the obvious slow version.
  - **Metamorphic.** Sorting a permuted input gives the same result.
- **Generate domain values.** Use `pgregory.net/rapid` with generators that build valid domain types through their constructors. Failing cases shrink to a minimal counterexample automatically.
- **Fuzz every parser.** Each `Parse*` function at a boundary gets a `FuzzParseX(f *testing.F)` that seeds `f.Add` with the table rows and asserts the function never panics and accepts only what it can format back. Run `go test -fuzz=FuzzParseX -fuzztime=30s` locally.
- **Keep the crashers.** Go saves each failing input under `testdata/fuzz/`. Commit them, so they run as plain regression rows on every `go test` at no fuzzing cost.
- **Properties complement tables.** Keep a table row for each named business rule a reader should see. Use properties for laws over the whole input space.

The test: for each pure function, can you state one sentence that is true for every input? If you can, it is a property. Write it.
