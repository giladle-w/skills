---
name: engineering-zero-allocation
description: "Apply when a profile shows a hot path, or a benchmark reports allocs/op. Drive the hot path to 0 allocs/op by reusing memory through `sync.Pool`, reading shared state through `sync/atomic` snapshots, and using append-style APIs, then lock the result in with a test."
disable-model-invocation: true
---

# Zero Allocation

In Go, the cost of a hot path is mostly heap allocations and the GC work they cause. Once **engineering-measure-before-optimizing** names a hot path, the target is `0 allocs/op`, and a test keeps it there.

## Local mutation, pure interface

A zero-allocation function may mutate pooled or scratch memory inside its body. From the outside it stays pure: the same input gives the same output, and no reused buffer escapes its contract. This is Haskell's `ST` monad done in Go. Everything outside the hot path keeps following **engineering-functional-core**.

## The `sync` toolbox

- **`sync.Pool` for short-lived scratch.** Use it for buffers, encoders and scratch slices that are created and dropped on every call.
  - Store pointers: pool a `*bytes.Buffer` or a `*[]byte`, never a bare `[]byte`. Putting a slice into the pool boxes it into `any`, which costs 1 alloc/op (`staticcheck` reports this as SA6002).
  - `Reset()` the object, or truncate it with `*p = (*p)[:0]`, before every reuse.
  - Never touch an object after `Put`.
  - Drop oversized objects instead of putting them back: if `buf.Cap()` exceeds the normal size, let the GC take it.
  - A pool is not a cache, because the GC may empty it at any time.
  - Wrap each pool in a small typed helper (`getBuffer() *bytes.Buffer`, `putBuffer(*bytes.Buffer)`) so the type assertion lives in one place.
- **`atomic.Pointer[T]` for read-mostly shared state.** Readers call `Load()`, which costs no lock and no allocation. A writer builds a new immutable value and calls `Store()`. That is copy-on-write: a functional update with one atomic swap.
- **`atomic.Int64` and its typed siblings for counters.** They avoid a mutex and the boxing that the older `atomic.AddInt64(&x, …)` style invites. The zero value is ready to use.
- **`sync.OnceValue` / `sync.OnceValues` for lazy constants.** Compile a regexp or build a lookup table once, then return the same immutable value to every caller.
- **`sync.Mutex` as a struct field.** A mutex held by value costs nothing to allocate. Use `RWMutex` only when a profile shows contention from readers. Use `sync.Map` only in its two documented cases (keys written once and read many times, or goroutines working on disjoint key sets). Its `Store` boxes keys and values into `any`.

## Allocation-free idioms

- **Append-style APIs.** `strconv.AppendInt(buf, n, 10)` instead of `fmt.Sprintf`. Use `buf = buf[:0]` to reuse a slice, and a fixed-size array (`var scratch [32]byte`) as stack scratch space.
- **Map lookups by `[]byte` key.** `m[string(b)]` does not allocate, because the compiler optimizes the conversion away. Converting the same bytes to a `string` you keep does allocate.
- **Keep values on the stack.** Return small structs by value, pass concrete types instead of interfaces in hot loops, and avoid closures that capture variables that then escape. `go build -gcflags=-m=2` explains every escape.
- **No `any` on the hot path.** Each value passed as `any` (`fmt` args, `slog.Any`, `sync.Map`) can box. Use typed calls such as zerolog's `.Int()` and `.Str()`.

## Lock it in

- **Fast libraries first.** When the hot path is logging, JSON, hashing or compression, swap in the measured-fast library from **engineering-fast-libraries** before tuning by hand.
- **`-benchmem` proves it.** The benchmark reports `0 B/op  0 allocs/op` before the change counts as done.
- **A test guards it.** `testing.AllocsPerRun(100, f)` must return 0. It runs on every `go test`, so a regression fails the build, not a dashboard.

Measured on Go 1.26 / arm64: a pooled `*bytes.Buffer` ran at 12 ns and 0 allocs, against 31 ns and 1 alloc for a new buffer. `strconv.AppendInt` ran at 7 ns and 0 allocs, against 49 ns and 1 alloc for `fmt.Sprintf`. An `atomic.Pointer` snapshot read took 2.6 ns with 0 allocs. A bare `[]byte` in a pool cost 1 alloc/op, while a `*[]byte` cost 0.

The test: the hot path's benchmark shows `0 allocs/op`, and an `AllocsPerRun` test fails when someone adds one back.
