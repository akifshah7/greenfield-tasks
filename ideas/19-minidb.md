# 19. minidb

A small SQL database engine.

- **Language:** Rust
- **Group:** Data and storage engines
- **Compare with:** SQLite
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Create, insert, update, delete, select.
3. Data kept on disk, safe after a crash.
4. Indexes, joins, grouping, query plans.
5. Transactions and several processes at once.
6. A full-screen terminal interface.
7. Bug round: no new features. Use it on real inputs, compare with SQLite, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Compaction and old file formats.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
