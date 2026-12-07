# 27. minigit

A small version control tool that reads real git repositories.

- **Language:** C
- **Group:** Data and storage
- **Compare with:** git
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. init, add, commit with real object files.
3. log and status.
4. Branches and checkout.
5. diff of the work tree.
6. merge with conflicts.
7. Bug round: no new features. Use it on real inputs, compare with git, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Pack files, tags, reading a repo made by git.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
