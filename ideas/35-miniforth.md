# 35. miniforth

A Forth system.

- **Language:** C
- **Group:** Languages and interpreters
- **Compare with:** gforth
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Stack and arithmetic words.
3. Defining new words.
4. Control flow.
5. Memory, variables, strings.
6. Compile to threaded code.
7. Bug round: no new features. Use it on real inputs, compare with gforth, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Files, see and debug words.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
