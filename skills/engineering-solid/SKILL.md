---
name: engineering-solid
description: "Apply when shaping packages, interfaces and variants. Map each SOLID principle onto its Go construct, so extending the code means adding code, not editing callers."
disable-model-invocation: true
---

# SOLID

Each letter has a concrete form in Go. Check all five on every new package or interface.

- **S, single responsibility.** A package has one reason to change, and a function does one job. If a package's name needs an "and", split it.
- **O, open/closed.** Choose by whether the set of variants is closed or open. A closed set in the domain (payment states) is a sum type: a sealed interface with an exhaustive switch, so adding a variant breaks the build at every switch. An open set (storage backends) is a port, and you extend it by adding an adapter without touching any caller.
- **L, Liskov substitution.** Every adapter of a port, the in-memory fake included, passes that port's shared contract suite. An adapter that needs a caller to special-case it breaks substitution.
- **I, interface segregation.** The consumer defines the interface with only the methods it calls. Many 1-method interfaces beat one 10-method interface.
- **D, dependency inversion.** `app` depends on the ports it declares, and only `cmd/` names a concrete adapter.

The test: add a new adapter or a new variant. If you also had to edit a caller that has nothing to do with the change, find the letter that was broken.
