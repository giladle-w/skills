---
name: engineering-right-data-structure
description: "Apply when introducing a collection or writing a loop that searches one. Choose the structure by how the data will be read, build it once when the data arrives, and aim for O(1) reads."
disable-model-invocation: true
---

# Right Data Structure

Choose a structure by how its data will be read. Build it once, at the moment the data arrives.

- **Index once, query many.** Build the `map[K]V` at the boundary or in the constructor, not inside the loop that searches it. A nested loop over two collections means a map is missing.
- **Match the structure to the read:**

  | Read pattern          | Structure                                       |
  | --------------------- | ----------------------------------------------- |
  | by key                | `map[K]V`                                       |
  | membership            | `map[K]struct{}`                                |
  | by key *and* in order | slice of values plus `map[K]int` index          |
  | FIFO / bounded buffer | ring buffer or buffered channel                 |
  | min/max / priority    | `container/heap`                                |
  | count by key          | `map[K]int`                                     |
  | range / prefix        | sorted slice with `slices.BinarySearch`, or a tree |

- **Preallocate.** When the size is known, use `make([]T, 0, n)` and `make(map[K]V, n)`.
- **Know the cost.** Be able to state the complexity of every function. O(1) is the target, one O(n) pass is acceptable, and anything above that needs a reason in the PR description. Optimizing beyond the structure choice follows **engineering-measure-before-optimizing**.
- **Libraries.** For a bounded cache by key, use `hashicorp/golang-lru/v2` (`lru.New[K, V](n)`), or `expirable.NewLRU[K, V](n, nil, ttl)` when entries expire. Both are typed and O(1). Leave out `patrickmn/go-cache`: it stores `interface{}` and has no size bound. Use stdlib `slices` and `maps`, not `golang.org/x/exp`: the `exptostd` linter enforces this.

The test: for each collection, say in one word how it gets read. If the structure doesn't answer that read in O(1), change the structure.
