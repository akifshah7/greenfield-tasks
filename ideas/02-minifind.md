# 02. minifind

A find-style file finder.

- **Language:** Rust
- **Group:** Command line tools
- **Compare with:** find
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Walk a folder and print paths.
3. Name and path tests with globs.
4. Type, size and time tests.
5. Combining tests with and, or, not and brackets.
6. Actions: print formats, delete, run a command per file.
7. Bug round: no new features. Use it on real inputs, compare with find, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Depth limits, symlink rules, sorting.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
