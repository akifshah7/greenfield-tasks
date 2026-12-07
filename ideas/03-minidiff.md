# 03. minidiff

A diff and patch pair for text files.

- **Language:** Go
- **Group:** Command line tools
- **Compare with:** diff and patch
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Line diff of two files in normal format.
3. Unified and context formats.
4. Whole folders, new and removed files.
5. Apply a patch, reverse a patch.
6. Fuzzy patching and reject files.
7. Bug round: no new features. Use it on real inputs, compare with diff and patch, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Ignore-space options, colour, word diff.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
