### Refactoring

The structure changes and the behavior does not.

1. If the cleanup finds a bug or a missing feature, put it in its own commit or PR.
2. Follow **craft-code** in Refactor mode. It pins the behavior first, then reshapes the code in verified steps.
3. When you replace an internal API, migrate every caller and delete the old API in the same PR.
4. Compare the old and new behavior on the real app. A passing build is not proof.
5. Keep the change only if the code is easier to read. Otherwise revert it.
6. Review the diff with **code-review**, by a fresh agent when you can.
7. Run **Opening a PR**.

**Reply:** what moved, the tests that pinned the behavior, the comparison, and what you reverted.
