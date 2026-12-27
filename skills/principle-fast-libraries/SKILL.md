---
name: principle-fast-libraries
description: "Apply when choosing a library for logging, JSON, hashing or compression, or when a profile shows the standard library on a hot path. Prefer the fastest library measured on the production architecture, keep it behind one adapter, and prove that its output matches."
disable-model-invocation: true
---

# Fast Libraries

For a few jobs the standard library is far from the fastest option, and a faster library with the same API costs almost no readability. Default to the fast library for these jobs when the repository has not chosen one. Its existing choice wins, such as zap for logging. Choose by benchmarks run on the architecture you deploy to, not by reputation: on arm64, `sonic` marshalled slower than `encoding/json`, and `simdjson-go` refused to run at all.

| Job | Use | Measured vs. stdlib (Go 1.26, arm64) | Caveat |
| --- | --- | --- | --- |
| Logging | `rs/zerolog` | 153 ns, 0 allocs; slog `LogAttrs` 443 ns, zap 373 ns / 1 alloc | One logger per service. slog-over-zap (`zapslog`) is slower than both: never bridge on a hot path. |
| JSON encode/decode | `goccy/go-json` | marshal 2.2× faster, unmarshal 3.3× faster | Drop-in API, and its output matched stdlib byte for byte, including HTML, U+2028 and float edge cases |
| JSON on amd64 | `bytedance/sonic` | not measured here (arm64 host) | Its fast path needs amd64. Benchmark it on the deployment architecture before choosing it over `go-json`. |
| A few fields from a large payload | `tidwall/gjson` | skips the full decode | Adapter only. The fields it extracts still go through the domain's `Parse*` constructors. |
| GB-scale JSON on amd64 | `minio/simdjson-go` | not measured here (arm64 host) | Needs AVX2. Guard with `simdjson.SupportedCPU()` and fall back. |
| Non-crypto hashing | `cespare/xxhash/v2` | 21× faster than `hash/fnv`, 0 allocs | For in-process maps, stdlib `hash/maphash` is enough |
| gzip / zstd | `klauspost/compress` | gzip 5.8× faster | Drop-in packages: `klauspost/compress/gzip`, `.../zstd` |

- **Measure on the target.** Re-run the benchmark under the production `GOARCH` (CI or a Linux amd64 box) before you adopt a library whose speed depends on the CPU. Record the numbers in the PR.
- **One adapter owns the library.** Only the package that wraps the library imports it, so swapping it later is a one-file change (**principle-hexagonal-ports**). The domain never imports a speed library.
- **Prove the output matches.** When you replace a stdlib codec, add a golden test showing that the new library's output is identical, or that it decodes to the same domain value, for your real payloads and the edge cases (HTML, Unicode separators, large floats, nil).
- **The standard library is already fast for these.** Builtin maps (Swiss tables since Go 1.24), `slices.Sort` (pdqsort), `strconv`, `strings.Builder` and `bytes.Buffer`. Keep stdlib here.

The test: for every speed library in `go.mod`, point at the benchmark that chose it on the production architecture. If no such benchmark exists, it was chosen by reputation.
