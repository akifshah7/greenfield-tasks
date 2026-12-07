# 05. miniawk

An awk-style text processing language.

- **Language:** Go
- **Group:** Command line tools
- **Compare with:** awk
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Print fields with a separator.
3. Patterns, BEGIN and END blocks.
4. Variables, arithmetic, string functions.
5. Arrays and loops.
6. printf, output to files and pipes.
7. Bug round: no new features. Use it on real inputs, compare with awk, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. User functions, getline, several input files.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
