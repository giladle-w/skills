---
name: engineering-errors-as-values
description: "Apply when a Go function can fail. Errors are domain values that callers branch on, adapters translate them at the boundary, and each layer wraps them with context."
disable-model-invocation: true
---

# Errors as Values

An error is part of the function's contract, so it gets a type and a name just like the return value.

- **Domain errors live in `domain`.** Use sentinels (`ErrInsufficientFunds`) or typed errors that carry data. Callers branch with `errors.Is` and `errors.As`.
- **Adapters translate.** An adapter maps driver errors such as `sql.ErrNoRows` to domain errors such as `ErrOrderNotFound`, so technology errors never leak inward.
- **Wrap with context at each boundary.** `fmt.Errorf("charge order %s: %w", id, err)`. Read top to bottom, the chain tells the whole story.
- **Handle an error once.** Either wrap and return it, or log it and recover. Doing both logs the same failure twice.
- **The core returns errors.** Panics are reserved for programmer bugs that are impossible by construction.
- **`context.Context` is for the shell.** It is the first parameter of every app or adapter function that does I/O. Pure core functions take no `ctx`.
- **Libraries.** Wrap with `rotisserie/eris` (`eris.Wrap(err, "charge order")`) to get a stack trace, and log it in the shell with `eris.ToJSON(err, true)`. Branch only with stdlib `errors.Is` and `errors.As`. `eris.Is` predates `errors.Join` and misses errors inside a joined error, while stdlib `errors.Is` finds them through an eris wrap.

The test: read any error message the system produces. If it doesn't say which operation failed and why, a layer returned the error without wrapping it.
