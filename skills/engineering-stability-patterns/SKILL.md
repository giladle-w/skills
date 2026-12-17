---
name: engineering-stability-patterns
description: "Apply when an adapter calls anything over a network or another process. Every outbound call gets a deadline, bounded retries with backoff for idempotent work only, a circuit breaker and a concurrency limit. All of it lives in the adapter, never the core."
disable-model-invocation: true
---

# Stability Patterns

Every integration point will eventually hang, fail or slow down (Nygard, *Release It!*). The adapter decides how that failure looks to the core, so the core sees a fast, typed error instead of a stuck goroutine.

- **A deadline on every call.** Propagate `ctx` with a deadline into every outbound call. Never use `http.DefaultClient`, which has no timeout: build an `http.Client` with `Timeout` set, and set connect and read timeouts on database and broker clients.
- **Retry only what is safe to repeat.** Retry a call only if it is idempotent, or if it carries an idempotency key the server deduplicates on. Bound the retries by count and by the `ctx` deadline, using exponential backoff with jitter. Never retry a 4xx or a domain error.
- **Circuit breaker per dependency.** After repeated failures, fail fast for a cool-down period instead of piling up calls (`sony/gobreaker`). An open breaker maps to a domain error such as `ErrPaymentsUnavailable`.
- **Bulkhead per dependency.** Cap concurrent calls to each dependency with a semaphore (`golang.org/x/sync/semaphore`) or a buffered channel, so one slow dependency can't use up every goroutine.
- **Fail fast at the edge.** Reject work you can't finish, such as a request whose deadline has already passed or a breaker that is open, before doing anything expensive.
- **Prove it in the component test.** Point the adapter at an `httptest.Server` that hangs, then one that returns 503, then one that flaps between the two. Assert that the adapter returns the right domain error within its deadline.
- **Libraries.** Retry with `cenkalti/backoff/v4`: `backoff.Retry(op, backoff.WithContext(backoff.WithMaxRetries(backoff.NewExponentialBackOff(), n), ctx))`. Return `backoff.Permanent(err)` for errors that must not be retried. Use `RetryWithData` when the call returns a value.

The test: make the dependency hang forever. If the caller doesn't get a typed error back within the deadline, a pattern is missing.
