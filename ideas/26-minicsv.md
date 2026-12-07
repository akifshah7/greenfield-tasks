# 26. minicsv

A CSV toolkit: select, filter, sort, join, stats.

- **Language:** Rust
- **Group:** Data and storage
- **Compare with:** xsv
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Parse CSV with quotes and print a table.
3. Select and reorder columns.
4. Filter rows by expression.
5. Sort and deduplicate.
6. Join two files.
7. Bug round: no new features. Use it on real inputs, compare with xsv, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Stats, sampling, files bigger than memory.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
