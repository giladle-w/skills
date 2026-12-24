---
name: principle-precise-types
description: "Apply when designing types or a function signature in any statically typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries, handle every variant, and derive types from the schema that owns them."
disable-model-invocation: true
---

# Precise Types

Make the compiler reject impossible states, mixed-up primitives and unhandled variants.

- **Brand primitives.** Two arguments that share a primitive type but mean different things get different types. Validate once, when the value is created.
- **One way in.** A parse function is the only way to build a validated type. Code that holds the type never validates it again.
- **Parse external data at the boundary.** JSON, RPC payloads, CLI arguments, config, environment variables and database rows are untyped until a parse function returns the typed model.
- **Model variants as a sum type.** Each variant carries only its own fields. Handle every variant, and let the compiler or a linter report a missing one.
- **Show absence and failure in the signature.** A caller can see that a value may be missing or that a call may fail.
- **Named options instead of bool flags.** `Render(doc, Compact)` reads true. `Render(doc, true)` hides its meaning.
- **Derive types from the schema that owns the shape.** Do not write a second copy by hand.

For Go, read [GO.md](GO.md). For TypeScript, use the **typescript-best-practices** skill.

The test: try to build an invalid value from outside the module. If it compiles, the type is not precise yet.
