---
name: engineering-tell-dont-ask
description: "Apply when a function reaches into another value's fields to decide something, or chains calls through several objects. Ask the value that holds the data for the answer, and talk only to direct collaborators (Law of Demeter)."
disable-model-invocation: true
---

# Tell, Don't Ask

A decision lives with the data it reads. A caller asks a value for an answer. It never pulls the value's fields out to decide outside it.

- **Move the rule to the data.** `if order.Status == Paid && order.Total > limit` in a caller becomes `order.NeedsReview(limit)`, a pure method on `Order`.
- **Talk to direct collaborators only.** A function calls methods on its parameters, its receiver's fields and values it created itself. Chains like `a.Customer().Address().City()` couple the caller to three types. Instead, ask `a` for what you need (`a.ShippingCity()`), or pass the city in directly.
- **Pure stays pure.** In the functional core, "tell" means returning the decision as a value (`order.Settle(now) (Order, []Event)`), never mutating behind the caller's back.
- **Plain data is exempt.** Records whose only job is to carry data across a port (DTOs, events, config) expose their fields openly. The rule binds values that carry behavior.

The test: change a field's representation inside a type. If code outside its package has to change, a decision lives in the wrong place.
