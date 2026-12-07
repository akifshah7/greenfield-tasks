# 28. minibackup

A deduplicating backup tool.

- **Language:** Go
- **Group:** Data and storage
- **Compare with:** restic
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Back up a folder into a store.
3. Restore.
4. Content-defined chunks and deduplication.
5. Snapshots, list and diff.
6. Prune and verify.
7. Bug round: no new features. Use it on real inputs, compare with restic, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Encryption, exclude rules, resume after a kill.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
