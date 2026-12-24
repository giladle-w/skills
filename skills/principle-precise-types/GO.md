# Precise types in Go

- **Brand primitives.** `type OrderID string`, `type Cents int64`.
- **One way in.** Keep the field unexported (`type Email struct{ value string }`) so `ParseEmail(raw string) (Email, error)` is the only way to build one.
- **Sum types as sealed interfaces.** Use `type Payment interface{ isPayment() }`, with one struct per variant. Switch over it exhaustively, and enforce that with the `exhaustive` and `gochecksumtype` linters.
- **Make the zero value useful or impossible.** Either `var x T` works correctly, or the type has unexported fields and a constructor.
- **Absence and failure.** Use comma-ok `(T, bool)` for "maybe" and `(T, error)` for "might fail". A pointer means shared identity, never "optional" (**principle-nil-discipline**).
- **Libraries, unless the repository already chose others.** Brand IDs over `google/uuid`. Use `shopspring/decimal` for fractional money and rates, and integer `Cents` only when every amount is whole. Parse phone numbers with `nyaruka/phonenumbers` into a branded E.164 type at the boundary.
