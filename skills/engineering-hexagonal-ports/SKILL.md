---
name: engineering-hexagonal-ports
description: "Apply when a feature touches I/O, a framework or another feature. The core declares the ports it needs, adapters implement them at the edge, and only main wires concrete adapters to ports."
disable-model-invocation: true
---

# Hexagonal Ports

Business logic sits at the center and knows nothing about the technology around it. Technology plugs in at ports the core owns.

```
cmd/<binary>                              wiring: build adapters, inject into app
internal/<feature>/adapter/<tech>         postgres, http, kafka: implement ports
internal/<feature>/app                    use cases; declares the ports it needs
internal/<feature>/domain                 types + pure rules, stdlib only
```

- **The core owns the ports.** `app` declares each interface it consumes, with 1 to 3 methods. Accept interfaces, return structs.
- **Adapters translate both ways.** An adapter parses raw input into domain types on the way in and maps domain values to the wire format on the way out. Technology types never cross into `app` or `domain`.
- **Each technology is named in exactly one adapter.** `database/sql`, `net/http` and SDK clients are imported only under `adapter/`.
- **`cmd/` is the only composition root.** It is the one place that constructs a concrete adapter and hands it to a use case.
- **Libraries.** `gorm` models, `pgx` rows, protobuf messages, `connect`/`grpc` requests and `gin.Context` are all adapter types. Each adapter maps them to domain types and back, so none of them appears in an `app` or `domain` signature.

The test: swap Postgres for an in-memory map. If anything outside `adapter/` and `cmd/` has to change, a technology type has leaked inward.
