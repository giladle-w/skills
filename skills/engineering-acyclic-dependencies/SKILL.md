---
name: engineering-acyclic-dependencies
description: "Apply when adding an import between packages or deciding where new code lives. Imports form a DAG that points toward stability, so a change lands in one package instead of rippling."
disable-model-invocation: true
---

# Acyclic Dependencies

The import graph is a DAG, and it points inward: `cmd → adapter → app → domain`. Go already rejects import cycles. This rule also forbids the edges Go allows but that point the wrong way.

- **Depend toward stability.** A package imports only packages that change less often than it does. `domain` is the most stable package and imports only the standard library.
- **Features talk through ports.** Feature A reaches feature B only through a port that A declares. It never imports B's `domain` or `app`.
- **Locality is the goal.** A behavior change touches the domain plus at most one adapter. When a change ripples across packages, a seam is in the wrong place. Move the seam rather than editing every caller.
- **Encode the rule.** Have the linter enforce the direction instead of a reviewer. This `depguard` config has been verified on golangci-lint v2.16. It needs two domain rules, because in strict mode an `allow: [$gostd]` silently ignores a `deny` in the same rule. It also lists `app/*.go` separately, because `app/**/*.go` does not match files directly in `app/`:

  ```yaml
  depguard:
    rules:
      domain-stdlib-only:
        list-mode: strict
        files: ["**/internal/*/domain/*.go", "!$test"]
        allow: [$gostd]
      domain-pure:
        files: ["**/internal/*/domain/*.go", "!$test"]
        deny:
          - { pkg: log, desc: "the shell logs" }
          - { pkg: log/slog, desc: "the shell logs" }
          - { pkg: os, desc: "no I/O in the core" }
          - { pkg: net, desc: "no I/O in the core" }
          - { pkg: math/rand, desc: "randomness is a parameter" }
          - { pkg: context, desc: "pure functions take no ctx" }
      app-no-adapters:
        files: ["**/internal/*/app/*.go", "**/internal/*/app/**/*.go", "!$test"]
        deny:
          - { pkg: <module>/internal/<feature>/adapter, desc: "only cmd wires adapters" }
          - { pkg: net/http, desc: "technology lives in adapters" }
          - { pkg: encoding/json, desc: "technology lives in adapters" }
  ```

  Prove the rules fire by adding one forbidden import, running `golangci-lint run`, and reading the `depguard` error. When the repo already has a `depguard` block, add these rules to it.

The test: run `go list -deps ./internal/<feature>/domain`. If anything outside the standard library shows up, an edge points the wrong way.
