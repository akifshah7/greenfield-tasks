# 38. miniml

A small typed functional language with type inference.

- **Language:** Rust
- **Group:** Languages and compilers
- **Compare with:** OCaml (tiny subset)
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Parser and evaluator for expressions.
3. Functions and let.
4. Type inference.
5. Data types and pattern matching.
6. Modules and a standard library.
7. Bug round: no new features. Use it on real inputs, compare with OCaml (tiny subset), fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Compile to bytecode, good type errors.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
