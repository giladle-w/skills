---
name: engineering-intention-revealing-names
description: "Apply when naming a function, type or package, or deciding whether to split or inline a function. The name states the contract at a glance, and each function stays at one level of abstraction."
disable-model-invocation: true
---

# Intention-Revealing Names

A reader who sees only the call site should know what a function returns or does without opening it.

- **Name by role.** Use verbs for commands (`ChargeCard`), nouns for queries (`OverdueInvoices`) and `Is`/`Has` for predicates (`IsExpired`).
- **The package is part of the name.** Read it at the call site: `invoice.Overdue(list, now)`, not `invoice.GetOverdueInvoices`.
- **Use the domain's words.** Take them from **engineering-ubiquitous-language**.
- **One level of abstraction per function.** The body reads as a short list of steps at one level, and each step is a call whose name explains it (the step-down rule).
- **Split and merge by depth.** Pull out a block when it needs a name to be understood. Inline a helper when its name says less than its body, or when it has one caller and hides nothing. Aim for deep functions: a small signature over a lot of behavior.
- **Names replace comments.** When a line seems to need a comment, rename, extract or retype until it doesn't.

The test: cover the body and read only the signature. If you can't predict what the body does, rename the function or reshape its signature.
