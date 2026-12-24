# Go

Write Go the way a Haskell programmer would if Go were the only language they had.

## Checks

- Before each commit, `gofmt -l .` prints nothing and `go vet ./...` passes on the packages you changed.
- Before you finish, run `go test -race` on the changed packages, and `staticcheck` or `golangci-lint` as the repository configures them.
- Enforce the import direction with `depguard`.

If the repository documents its own test and lint commands, use those.

## Layout for a new feature

`cmd/` wires adapters into `internal/<feature>/app`, which calls `internal/<feature>/domain`. Follow the repository's layout when it has one.

## Go-only principles

- **Nil Discipline.** A value can be absent, a call can fail, or you're about to write `== nil`. Use comma-ok, `(T, error)`, value-type optionals and nilaway; no `Option`/`Result` libraries.
- **Fast Libraries.** Choosing a library for logging, JSON, hashing or compression. Use the library the repository already uses. The leaf's picks are for a choice that is still open.
- **Zero Allocation.** A hot path that a profile has named. Reach 0 allocs/op with `sync.Pool`, `atomic.Pointer` snapshots and append-style APIs, then lock it in with `AllocsPerRun`.

## Go forms of the shared principles

- **Precise Types:** [GO.md](../principle-precise-types/GO.md).
- **Concurrency by Ownership:** fan out with `errgroup`, and stop goroutines through `ctx`.
- **Errors as Values:** branch with `errors.Is` and `errors.As`.
- **Observability in the Shell:** use the repository's logger. When it requires zap, use typed zap fields and a constant message.
