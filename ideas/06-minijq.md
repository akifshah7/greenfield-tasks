# 06. minijq

A jq-style JSON query tool.

- **Language:** Rust
- **Group:** Command line tools
- **Compare with:** jq
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Parse JSON and pretty print.
3. Paths, indexes and slices.
4. Pipes, filters, select and map.
5. Building objects and arrays, string functions.
6. Reduce, group, sort, unique.
7. Bug round: no new features. Use it on real inputs, compare with jq, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Raw and compact output, arguments, streaming input.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
