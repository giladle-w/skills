---
name: engineering-concurrency-by-ownership
description: "Apply when writing a `go` statement, a channel or a mutex. Every goroutine has an owner that waits for it and a way to stop. Share memory by communicating, keep the pure core free of goroutines, and fan out through errgroup."
disable-model-invocation: true
---

# Concurrency by Ownership

A goroutine is a resource like a file handle. Someone opens it, someone closes it, and both are visible in the code (Hoare's CSP, and the Go proverbs).

- **The core is sequential.** Pure functions never start goroutines. Concurrency belongs to the shell or to a use case that orchestrates calls through ports.
- **Owner and stop for every `go`.** The function that starts a goroutine also waits for it, and cancels it through `ctx`. Nothing outlives the function that started it unless something else explicitly takes over that ownership.
- **Fan out with `errgroup`.** Use `errgroup.WithContext` for parallel work and `SetLimit` to bound it. The first error cancels the rest, and `Wait` returns it.
- **The sender owns the channel.** Only the sender closes a channel. Receivers range over it until it closes or `ctx` is done. Pick a buffer size on purpose: 0 or 1, or a bound that you can explain.
- **Confine before you lock.** Give each piece of mutable state to exactly one goroutine where you can. When a mutex is unavoidable, it sits next to the fields it guards in an unexported struct, and lock and unlock happen in one method.
- **Make races and leaks fail the build.** Every test runs with `-race`. `goleak.VerifyTestMain` in `TestMain` fails any package that leaks a goroutine.
- **Libraries.** Prefer `errgroup.SetLimit` to `panjf2000/ants` pools. Use `ants` only for a long-lived worker pool whose owner releases it on shutdown.

The test: for every `go` statement in the diff, point at the line that waits for it and the line that stops it. If you can't point at both, the goroutine leaks.
