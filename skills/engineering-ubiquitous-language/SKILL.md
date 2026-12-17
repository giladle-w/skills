---
name: engineering-ubiquitous-language
description: "Apply when naming domain types, packages or use cases, or when two features share a concept. Code uses the business's own words, and each bounded context owns its model and translates at its edges."
disable-model-invocation: true
---

# Ubiquitous Language

The words a domain expert uses for the feature are the words in the code. Each feature is a bounded context: inside it, every term has exactly one meaning.

- **Name in the business's words.** If the business says "settle an invoice", the code has `invoice.Settle`, not `PaymentProcessor.UpdateStatus`. When the code and the business use different words for the same thing, rename the code.
- **One term, one meaning per context.** A "customer" in `billing` and a "customer" in `shipping` are different types with different fields, each in its own `domain` package. Neither imports the other's.
- **Translate at the context edge.** When `shipping` needs billing data, an adapter maps billing's model to shipping's own type at the port. There is no shared god-model package that every feature imports.
- **Technology words stay in adapters.** Words like `Row`, `DTO`, `Payload` and `Handler` name adapter types only. A domain package that uses them has leaked.

The test: read a domain package's exported names aloud to someone from the business. If they would ask what a word means, it is not their language yet.
