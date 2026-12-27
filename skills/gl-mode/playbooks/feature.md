### Feature

1. If the feature is big and the user has not approved a design, run `playbooks/big-feature.md` first.
2. Trace the code the feature touches. Use **how** if you do not know it.
3. Use **architect** when the feature crosses a function boundary. Use **arena** when the design is large or contested.
4. Split the work only where the files do not overlap. Work that shares files goes to one owner.
5. Build with **craft-code** in Feature mode, one verified unit per commit.
6. Run the feature the way a user would. An inconclusive result is not a pass.
7. Review the diff with **code-review**, by a fresh agent when you can.
8. Run **Opening a PR**.

**Reply:** what the user can do now, the design you chose and why, the proof, and open decisions.
