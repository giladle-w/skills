# Refactor mode

Reshape an existing PR, or one component (a package or feature directory), until it follows the principles and is mergeable. Behavior stays the same unless a step below changes it on purpose. "Mergeable" means CI passes on the head, the change adds no lint issues compared with the base branch, the branch has no conflicts with the base, and the PR body explains the reshaping.

Copy these steps into the todo list first.

1. **Fix the scope.** For a PR, list the files it touches (`gh pr diff --name-only` for the current branch) and its base branch (`gh pr view --json baseRefName`). For a component, list its package paths. Then write down the **behavior contract**: every entry point a caller can observe, such as exported functions, HTTP or RPC routes, CLI commands, consumed and produced messages, and stored data shapes. Done when the scope lists which files are in and which are out, and every entry point in the contract is named.
2. **Pin the contract.** Make sure every entry point in the contract has a passing test that records what it does today. Reuse the PR's own tests where they pin behavior, and add characterization tests where they don't. When **tdd** says a test is too expensive, save the output of a script or a real run before the change, and compare it after the change instead. Uses *characterization-tests* and *test-behavior-not-implementation*. Done when every entry point in the contract has a passing pin or a saved baseline, and the pins are committed on their own.
3. **Diagnose.** Read the code in scope against every principle in the router's index. Write one finding per violation, made of a location, the principle it breaks and the target shape. Label each finding:
   - **must-fix:** the code is in scope and breaks a principle.
   - **follow-up:** the problem was already there and sits outside the scope. Record it in the PR body and leave the code as it is.

   Done when every file in scope has been checked against every principle, and every finding names a leaf you read.
4. **Reshape in verified units.** Close the must-fix findings in this order, because each layer rests on the one before:
   1. Delete dead code.
   2. Precise types, and nil discipline in Go.
   3. Extract the pure core from the shell.
   4. Fix ports and import direction, and enforce the direction with the repository's linter.
   5. Data structures.
   6. Errors, stability patterns and observability.
   7. Names.

   Each unit is one commit that changes structure only, with every pin green. Uses the leaf behind each finding. Done when every must-fix finding is closed and every pin from step 2 still passes unchanged.
5. **Rebalance the tests.** Rewrite each characterization pin as a test at the cheapest layer of the pyramid that can observe it, add properties and fuzzing where the reshaped core has laws or parsers, and delete pins that now duplicate real tests. Uses *test-pyramid* and *property-based-tests*. Apply the keep rules in **tdd**. Done when every entry point in the contract has a test at the cheapest level or a saved baseline, and no characterization pin duplicates one.
6. **Fix behavior separately.** If step 3 found real bugs, fix each one in its own commit that flips its pinned assertion on purpose and says so in the commit message. Done when every behavior change is its own commit, or there are none.
7. **Prove it.** Run the language file's checks and the real program through every entry point in the contract. Uses *prove-it-works*. Done when every entry point behaves as its pin records, and the reply quotes the outputs.
8. **Make it mergeable.** Update the branch per [PR-RULES.md](../gl-mode/PR-RULES.md). Then run the repo's own linter and compare the new issues against the base. Update the PR body, inside the repository's template, with:
   - each principle applied, and what it changed;
   - the follow-ups from step 3;
   - the evidence from step 7.

   Done when CI passes on the head, the PR adds no lint issues compared with the base, and the body is updated.

   When there is no PR yet, stop after step 7 and return to the playbook, which reviews the diff and opens the PR. If no playbook is running, use **code-review** and then **full-pr**.
