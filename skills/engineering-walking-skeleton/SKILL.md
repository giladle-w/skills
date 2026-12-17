---
name: engineering-walking-skeleton
description: "Apply when starting a feature or a new flow. First build the thinnest slice that runs end to end through every layer of the hexagon, driven by one failing E2E test. Then grow the inside outside-in, with each layer's failing test coming from the layer above."
disable-model-invocation: true
---

# Walking Skeleton

Before any real logic exists, the feature runs end to end. The skeleton proves the wiring, the build and the test harness while they are still cheap to change. Everything after it is filling in.

- **Write the E2E test first.** One test drives the real binary through the flow's public interface and asserts the user-visible result. It fails because nothing exists yet.
- **Wire every layer, thinly.** `cmd/` wires a real adapter to an `app` use case, which calls a `domain` function that returns the simplest hard-coded answer. Make the E2E test pass with that. Commit and push: CI now runs the flow.
- **Grow outside-in.** Each layer gets its failing test from the layer above it:
  1. The E2E test asks for a flow.
  2. A behavioral test pins the use-case rule that the flow needs.
  3. Unit tests pin each pure function that the rule needs.
  4. The implementation turns them green, innermost first.
- **One skeleton per feature.** Every later flow starts as its own failing E2E test on the existing skeleton, then grows outside-in the same way.
- **Replace hard-coding, never wiring.** Once the skeleton passes, the wiring stays fixed. Later commits change only what is behind each port.

The test: after the first commit, can CI run the flow from the binary's front door? If not, you have built a layer, not a skeleton.
