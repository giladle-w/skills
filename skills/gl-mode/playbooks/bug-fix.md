### Bug fix

1. Follow **diagnosing-bugs** for the reproduction, the cause and the fix. Do not write a fix before one command reproduces the bug.
2. Use **why** when the bug is a regression, to find the change that caused it.
3. If the fix crosses a function boundary, use **architect** first.
4. Write the fix with **craft-code**. Use **tdd** to decide whether a regression test stays. When it stays, run it before the fix, save the failure for the PR body, and commit the test and the fix together.
5. Run the original reproduction again on the real app. Search for other places with the same fault.
6. Review the diff with **code-review**, by a fresh agent when you can.
7. Run **Opening a PR**.

**Reply:** what was broken, the root cause, the fix, and the output before and after it.
