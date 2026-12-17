---
name: engineering-nil-discipline
description: "Apply when a value can be absent, a function can fail, or code is about to write `if x == nil`. Use Go's own Option and Result (comma-ok and `(T, error)`), zero values that work and value-type optionals, so nil never reaches code that doesn't expect it."
disable-model-invocation: true
---

# Nil Discipline

Go already has Maybe and Either: comma-ok `(T, bool)` and `(T, error)`. The compiler makes the caller receive both results, and every Go reader recognizes them on sight. Lean on these, not on imported `Option`/`Result` types. The goal is that nil can't reach code that doesn't expect it, so `== nil` appears only where errors are checked and where data enters the system, never as a defensive habit.

- **Absence returns comma-ok.** `func (c Catalog) Find(id BookID) (Book, bool)` returns a value, not a `*Book` that might be nil. It has the same shape as a map lookup or a type assertion.
- **Failure returns `(T, error)`.** When `err` is nil, `T` is valid. Never write `return nil, nil`: return a sentinel such as `ErrBookNotFound`. Never return nil after checking `err != nil`. The `nilnil`, `nilerr` and `nilnesserr` linters enforce both rules. Don't add a generic `Result[T]` or `samber/mo`: without `?` or pattern matching they add closures and get in the way of `errors.Is`.
- **An optional field is a value, never `*T`.** Copy the shape of `sql.Null[T]`: a small `Option[T]` struct in `domain` with `Some`, `None`, `Get() (T, bool)` and `IsZero()`, so that `json:",omitzero"` leaves it out. Measured: 2 ns and 0 allocs, against 17 ns and 1 alloc for `*string`. Use `sql.Null[T]` in the database adapter and map it to the domain type. When absence has a business meaning (unassigned versus assigned), make it a sum type instead (**engineering-precise-types**).
- **Zero values that work.** Nil slices and nil maps are safe for `len`, `range` and lookups. Return a nil slice for "none", and never treat nil and empty as different. A type that writes to a map builds the map in its constructor. A zero `Store{}` that panics on `Add` is a bug. Follow `sync.Mutex`, `bytes.Buffer` and `strings.Builder`.
- **Check for nil once, at the boundary.** JSON, proto and SQL pointers are checked in the adapter that parses them, and only values go inward (**engineering-boundary-discipline**). In adapters, read proto fields through the nil-safe `GetX()` getters. Past the constructor, a pointer means shared identity and is never nil, so code doesn't check it again.
- **Never return a typed nil as an interface.** `var r *pgRepo; return r` gives a `Repo` that is `!= nil` (measured: the caller's nil check returns `false`). Return a literal `nil` together with an error.
- **Prove it with tools.** Run `go run go.uber.org/nilaway/cmd/nilaway@latest -include-pkgs=<module> ./...` in CI, next to the three linters above. On a package with six planted nil bugs:
  - `go vet` caught none.
  - The linters caught `return nil, nil` and the swallowed error.
  - nilaway caught the dereferences of an unguarded map of pointers and of a result whose error was discarded.
  - Nothing caught the typed nil or the write to a nil map in a zero value, so those two rules rely on review.

The test: grep the core for `== nil` outside error checks, and for `*T` fields that mean "optional". Every hit is a type that should have said absence out loud.
