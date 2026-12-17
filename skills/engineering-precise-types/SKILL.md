---
name: engineering-precise-types
description: "Apply when declaring a Go type or signature. The Go forms of type-system discipline: unexported fields behind a parse constructor, sealed-interface sum types, zero values that are useful or impossible, and absence shown in the signature."
disable-model-invocation: true
---

# Precise Types

The compiler is the first test suite, so give it something to check. These are the Go forms of **engineering-type-system-discipline**.

- **Brand primitives.** `type OrderID string`, `type Cents int64`.
- **One way in.** Keep the field unexported (`type Email struct{ value string }`) so `ParseEmail(raw string) (Email, error)` is the only way to build one. Code that holds an `Email` never validates it again.
- **Sum types as sealed interfaces.** Use `type Payment interface{ isPayment() }`, with one struct per variant that carries only that variant's fields. Switch over it exhaustively, and enforce that with the `exhaustive` and `gochecksumtype` linters.
- **Make the zero value useful or impossible.** Either `var x T` works correctly, or the type has unexported fields and a constructor.
- **Show absence and failure in the signature.** Use comma-ok `(T, bool)` for "maybe" and `(T, error)` for "might fail". A pointer means shared identity, never "optional" (**engineering-nil-discipline**).
- **Named options instead of bool flags.** `Render(doc, Compact)` reads true; `Render(doc, true)` hides its meaning.
- **Libraries.** Brand IDs over `google/uuid` (`type OrderID struct{ id uuid.UUID }`), never `satori/go.uuid`, which is abandoned. Use `shopspring/decimal` for fractional money and rates, and integer `Cents` only when every amount is whole. Parse phone numbers with `nyaruka/phonenumbers` into a branded E.164 type at the boundary.

The test: try to build an invalid value from outside the package. If it compiles, the type is not precise yet.
