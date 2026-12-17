---
name: engineering-test-pyramid
description: "Apply when planning or writing tests for a feature. Each layer of the pyramid answers one question, and each case is tested once at the cheapest layer that can observe it, so coverage reaches 99% without wasted CPU."
disable-model-invocation: true
---

# Test Pyramid

Each layer of the pyramid answers one question that no cheaper layer can answer. A case is tested once, at the cheapest layer that can observe it. That one rule is how coverage reaches 99% without burning CPU.

| Layer      | Question it answers                                   | Scope                                     | Count          |
| ---------- | ----------------------------------------------------- | ----------------------------------------- | -------------- |
| E2E        | Does the whole flow work for a user?                  | real binary, real deps                    | 1 per flow     |
| Contract   | Does every adapter honor its port, fakes included?    | one shared suite per port                 | 1 suite × N adapters |
| Component  | Does this adapter work against its real technology?   | one adapter + real dep (container/httptest) | per adapter    |
| Behavioral | Does the use case do what the business asked?         | `app` with in-memory fakes                | per use case rule |
| Unit       | Is every edge of every pure function right?           | `domain` functions                        | most tests     |

## Unit

- **Table-driven over the pure core**, with one row per edge: zero, one, many, boundary, just past the boundary, invalid input, and each variant of every sum type.
- **No fakes needed.** Pure functions take values, so the test builds values. When a unit test needs a fake, the function under test is not pure: pass the data in as a value (see *read views are values* in **engineering-functional-core**).
- **Name the row by the rule**: `"expired one second after deadline"`, not `"test3"`.
- **Laws become properties, and parsers get fuzzed**, following **engineering-property-based-tests**.

## Behavioral

- **One case per outcome, not per cause.** A behavioral test proves the orchestration: a refused command records nothing, and an accepted one stores and emits. One refusal covers every reason a refusal can happen. The individual reasons are unit rows.
- **Given / When / Then in Ginkgo.** Write behavioral specs with `ginkgo/v2` and `gomega`. `Describe` names the use case, `When` names the given, and `It` names the observable outcome. Build `app` with in-memory fakes of its ports in `BeforeEach`, call the use case, and assert on what is observable: the return value, the state you can read back through a port, and the events emitted.
- **One suite per package.** A `suite_test.go` holds `func TestApp(t *testing.T) { RegisterFailHandler(Fail); RunSpecs(t, "App") }`. Assert errors with `Expect(err).To(MatchError(domain.ErrX))`, which checks with `errors.Is`. Use `DescribeTable` with one `Entry` per outcome.
- **Unit tests stay plain `testing`.** Ginkgo is for the behavioral layer only. Table-driven unit tests over the pure core keep `go test` subtests, with `testify/require` for preconditions and `cmp.Diff` from `google/go-cmp` for comparing structs.
- **Fakes, not mocks.** A fake is a working in-memory adapter, such as a map-backed repository. Assert on outcomes, never on which methods were called.
- **Never fake what you don't own.** Wrap third-party clients in your own adapter, and fake that adapter.

## Component

- **One adapter against its real dependency**: Postgres in a test container, an HTTP client against `httptest.Server`, a consumer against a real broker.
- **Redis in-process.** Use `alicebob/miniredis/v2` for Redis component tests: it is real Redis protocol with no container.
- **Real Postgres, not substitutes.** `DATA-DOG/go-sqlmock` pins SQL strings, which is implementation, not behavior. SQLite behaves differently from Postgres. Neither one counts as a component test of a Postgres adapter.
- **Start the dependency once per package** in `TestMain`, and isolate tests with a transaction or a schema per test.

## Contract

- **One suite per port** lives in `internal/<feature>/app/porttest`, as an exported function like `RunOrderRepoContract(t *testing.T, newRepo func(t *testing.T) app.OrderRepo)`.
- **Every adapter runs it**, the in-memory fake included. That proves the fakes behind the behavioral tests are honest (the L in **engineering-solid**).
- **External APIs you consume** get a consumer-side contract that pins the request and response shapes you rely on.

## E2E

- **The first E2E test is the walking skeleton's.** Write it before the logic, following **engineering-walking-skeleton**.
- **One test per user-visible flow**: the happy path, plus the one failure the user must see. Leave edge cases to unit tests.
- **Drive the real binary** through its public interface (HTTP, CLI or queue) with real dependencies.
- **Never trust a cached E2E result.** A test that builds the binary itself goes stale when the binary's source changes, because `go test` cannot see that dependency. Run E2E tests with `-count=1`.

## Keeping it cheap

- **Gate the expensive layers.** Unit and behavioral tests run on every `go test ./...`. Component, contract and E2E tests skip under `testing.Short()`, or sit behind a `//go:build integration` tag.
- **Run in parallel.** Call `t.Parallel()` in every plain test and subtest that shares no state. Run Ginkgo suites in parallel with `go run github.com/onsi/ginkgo/v2/ginkgo -p ./...`, which uses the Ginkgo version pinned in `go.mod`.
- **Measure coverage across packages, test helpers excluded**: `go test -coverpkg=$(go list ./internal/... | grep -v porttest | paste -sd, -) -coverprofile=cover.out ./...`, then `go tool cover -func=cover.out`. The last 1% belongs to lines that are unreachable by construction, such as the `panic` after an exhaustive switch over a sealed sum type. Every other uncovered line is a missing test. When a line is uncovered, add a unit row if it is core and a behavioral case if it is app. Reach for a higher layer only when nothing cheaper can reach the line.
- **Always run with the race detector**: `go test -race`.

The test: pick any edge case and find where it is tested. If it is tested at more than one layer, or at a layer above unit, move it down.
