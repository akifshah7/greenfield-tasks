# 13. minifiles

A native two-pane file manager.

- **Language:** Rust
- **Group:** Desktop apps
- **Compare with:** Total Commander
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. List a folder, move around.
3. Two panes, copy and move with progress.
4. Delete, rename, new folder.
5. Preview pane for text and images.
6. Sorting, filters, search in folder.
7. Bug round: no new features. Use it on real inputs, compare with Total Commander, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Archives opened as folders, bulk rename.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
