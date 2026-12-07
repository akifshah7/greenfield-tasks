# 18. minifm

A two-pane terminal file manager.

- **Language:** Rust
- **Group:** Terminal apps
- **Compare with:** Midnight Commander
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. List a folder and move around.
3. Two panes, copy and move.
4. Delete with confirmation, rename, new folder.
5. Preview pane for text files.
6. Sorting, hidden files, filters.
7. Bug round: no new features. Use it on real inputs, compare with Midnight Commander, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Bulk select, progress for big copies.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
