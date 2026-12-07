# 39. miniregex

A regular expression engine with a test tool.

- **Language:** Rust
- **Group:** Languages and interpreters
- **Compare with:** grep -E
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Literals, dot, star with backtracking.
3. Classes, anchors, alternation, groups.
4. Compile to an NFA, no blow-up.
5. Captures.
6. Lazy operators, counted repeats.
7. Bug round: no new features. Use it on real inputs, compare with grep -E, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. A DFA fast path, Unicode classes.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
