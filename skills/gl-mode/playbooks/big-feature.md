### Big feature

A feature is big when any of these is true: it is too large for one PR, or it adds a service, a table or a public API. A small change that you split only because it has several owners is not big. When you are not sure, ask the user.

Do not write product code before the user approves the design. A throwaway prototype that answers a design question is fine.

1. **Reframe it.** Use **reframe** on the user's description. Use **how** first if you do not know the code it touches.
2. **Write the High Level Design.** Keep it to one page:
   - the problem and who has it, in the reframed words
   - what the user can do when it ships, and what is out of scope
   - the parts, what each one owns, and a diagram of how data moves between them
   - the options you rejected, with the reason
   - the risks, and how each one will be checked
   - the PRs in landing order
3. **Write the Low Level Design.** Use **architect** for the shape, then cover:
   - the types, function signatures and module boundaries
   - the stored data and API contracts, with the migration and rollout order
   - what happens on each failure
   - how each behavior will be proven, and anything that cannot be checked
4. **Show both designs to the user and wait.** Put the decisions you need from them first, each with your recommendation.
5. **Build it.** After approval, continue with `playbooks/feature.md` for each PR. If the build shows that the design is wrong, stop and show the user what changes.

**Reply:** the two designs, the decisions you need, and what cannot be checked.
