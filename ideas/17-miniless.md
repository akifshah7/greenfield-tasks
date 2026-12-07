# 17. miniless

A pager for long text.

- **Language:** C
- **Group:** Terminal apps
- **Compare with:** less
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Show a file one screen at a time.
3. Scrolling and jumping.
4. Search with highlights.
5. Piped input and very long lines.
6. Follow mode for growing files.
7. Bug round: no new features. Use it on real inputs, compare with less, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Marks, several files, colour codes.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
