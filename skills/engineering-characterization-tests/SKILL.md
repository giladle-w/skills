---
name: engineering-characterization-tests
description: "Apply before changing existing code that has no tests, or tests you don't trust. Pin what the code does today, bugs included, then refactor under that net and change behavior in a separate commit."
disable-model-invocation: true
---

# Characterization Tests

Legacy code is code without tests (Feathers). Before you change it, record what it actually does, not what it should do, so the refactor has a safety net.

- **Pin the current output.** Call the code through its existing entry point with representative inputs and assert today's results. For large outputs, compare against a golden file in `testdata/*.golden`, regenerated with an `-update` flag.
- **Bugs get pinned too.** When the current behavior looks wrong, pin it anyway and name the case after the oddity (`"returns zero for negative quantity"`). The fix comes later, in its own commit that flips this exact assertion.
- **Find a seam to test through.** When the code can't be called in a test (a hard-wired DB, global state, `time.Now()`), make the smallest edit that opens a seam: extract a function, or inject a parameter. That edit is the only change made without a net.
- **Refactor under green, then change behavior.** Restructure toward the hexagon while every characterization test stays green. Behavior changes come after that, in separate commits, each flipping a pinned assertion on purpose.
- **Promote or delete.** Once the code is reshaped, rewrite the characterization tests into proper unit and behavioral tests at the right layer of the pyramid, and drop the golden files that duplicate them.

The test: revert your refactor commit alone. If no test notices anything, the refactor really was behavior-preserving. If no test exists that could have noticed, the net was missing.
