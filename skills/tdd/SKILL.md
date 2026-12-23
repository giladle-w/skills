---
name: tdd
description: "Test-first development, and the rules for which tests to keep. Use when the user asks for TDD, a failing test or a regression test, when a bug or behavior has a cheap test target, or when deciding whether a test belongs in a PR."
---

# Test-driven development

Write a failing test, write the code that passes it, and repeat. Keep the test only if it is worth running on every build.

If the repository has a `GLOSSARY.md`, use its words in test names.

## Decide whether to write a test

- **Cheap test path.** Work test-first.
- **Expensive test path.** Do not add a test that needs a large new setup, fragile mocks, production-only state or slow infrastructure. Prove the change with a script, a request, a browser run or a log check, and say why there is no test.
- **Unclear reproduction.** Use **diagnosing-bugs** to get one command that fails, then come back.

## Pick the seam

A seam is the public boundary where you observe behavior without reading internals. Test only at seams.

List the seams before you write the first test, with one line on what each catches and misses. Pick the highest-value ones and continue. Ask the user only when the choice changes the public interface.

## The loop

1. Write one test for one behavior at one seam.
2. Run it. Confirm that it fails for the reason you expect.
3. Write only enough code to pass it.
4. Run it again. Then start the next behavior.

Do not write all the tests first. Tests written in bulk check imagined behavior. Refactor after the test passes, with **craft-code**, and not in the middle of the loop.

## What a good test is

A good test reads like a specification, such as "user can check out with a valid cart". It calls the public interface and survives a refactor. See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for when to mock.

Avoid these:

- **Tied to the implementation.** It mocks internal code, tests private functions or counts calls.
- **Repeats the code.** It computes the expected value the way the code does. Use a known literal or a worked example.
- **False mock.** A mock returns something the real dependency never returns. Copy the mock's behavior from a recorded response, the documentation or a contract test.
- **Changed to pass.** An assertion was weakened to match wrong code.

## Decide which tests stay

Keep a test when all of these are true:

- It fails when a behavior that users or callers rely on breaks.
- No cheaper test already covers that behavior.
- It gives the same result on every run, and its run time is worth the bug it catches.

Delete every other test before review, including the ones you wrote only to prove the change. Put their output in the PR body as proof. There is no coverage target. **principle-test-pyramid** says which level each case belongs to.

## Report

Name the test or command that failed before the change and the failure it gave. Name what passes now. Say which tests you kept and which you deleted.
