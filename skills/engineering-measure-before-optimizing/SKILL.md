---
name: engineering-measure-before-optimizing
description: "Apply when tempted to make code faster at any cost to readability, or when reporting a speedup. Choosing the right structure is design. Any optimization beyond it needs a benchmark that shows the gain and a profile that shows where the time goes."
disable-model-invocation: true
---

# Measure Before Optimizing

Picking a map over a slice for keyed reads is design, done up front at no cost. Any change beyond that which trades readability for speed must earn it with numbers (Pike's rules 1 and 2, and Knuth).

- **Benchmark the claim.** Write `func BenchmarkX(b *testing.B)` with a `for b.Loop()` body and realistic input sizes. Run `go test -bench=X -benchmem -count=10` before and after the change, and compare the two with `benchstat`. A gain that `benchstat` doesn't mark significant is noise.
- **Profile before guessing.** Use `-cpuprofile` and `-memprofile`, then `go tool pprof`. Optimize the top frame, not the function you suspected. `go build -gcflags=-m` shows which values escape to the heap.
- **Constants win when n is small.** For a small fixed set (an enum table, a handful of config entries), a slice or a `switch` can beat a map. Keep whichever reads clearer, unless a benchmark says otherwise.
- **Allocations are the usual Go cost.** Once a profile names a hot path, drive it to `0 allocs/op` following **engineering-zero-allocation**.
- **Keep the benchmark.** Commit it next to the code, so a regression shows up in the next run.

The test: for every optimization in the diff, point at the `benchstat` line that justifies it. If there is none, revert to the clearer version.
