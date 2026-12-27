---
name: principle-observability-in-shell
description: "Apply when adding logs, metrics or traces. Emit them only in the shell, with a structured, zero-allocation logger and tracing. The pure core returns events and errors and never logs."
disable-model-invocation: true
---

# Observability in the Shell

The core reports what happened by returning it. The shell decides what to record. That keeps the core pure, and keeps telemetry in one layer you can change without touching business rules.

- **The core never logs.** Domain code returns errors and `[]Event`, and the use case or adapter that receives them records them. The `domain-pure` rule in **principle-acyclic-dependencies** already blocks `log` and `log/slog`. Add `github.com/rs/zerolog` and your tracing package to that list.
- **Structured, injected loggers.** Adapters and use cases take a `zerolog.Logger` through their constructors, never the global `log.Logger`. Derive a child logger with `.With().Str("order_id", id).Logger()` once, in the constructor, not on every call. Use stable keys (`order_id`, `duration_ms`) and no string formatting in messages.
- **Log an error once, where it is handled.** This mirrors "handle once" in **principle-errors-as-values**. The wrapped chain carries the context, so intermediate layers stay silent.
- **RED metrics at every port.** Record rate, errors and duration per use case and per outbound dependency, with labels drawn from a fixed set: never IDs, never user input.
- **Trace across boundaries.** Start a span in each inbound adapter and each outbound call, and propagate it through `ctx`. Pure functions need no span, because their caller's span already covers them.
- **No secrets or PII.** Log domain IDs, not names, emails or tokens. Make a branded type implement `zerolog.LogObjectMarshaler` to redact itself.
- **Libraries.** The repository's logger wins. The zerolog examples here map to typed zap fields when it uses zap. When no logger is chosen, log with `rs/zerolog`, which measured 0 allocs and 3× faster than slog (see **principle-fast-libraries**). Never add `logrus`. Trace with `dd-trace-go/v2` (`tracer.StartSpanFromContext(ctx, "use_case.name")`, then `defer span.Finish(tracer.WithError(err))`). When `orchestrion` instruments the build, HTTP, SQL, gRPC and Redis calls already get spans, so add spans by hand only around use cases. Emit metrics through the client the service already exports, either `datadog-go` statsd or `prometheus/client_golang`, and never both.

The test: run `go list -deps ./internal/*/domain` and look for logging or telemetry packages. If any appear, telemetry has leaked into the core.
