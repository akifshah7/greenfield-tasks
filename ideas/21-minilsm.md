# 21. minilsm

An LSM-tree storage engine.

- **Language:** Rust
- **Group:** Data and storage engines
- **Compare with:** LevelDB
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Memtable and write-ahead log.
3. Sorted table files.
4. Levels and compaction.
5. Bloom filters and a block cache.
6. Snapshots and iterators.
7. Bug round: no new features. Use it on real inputs, compare with LevelDB, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Compression, recovery after a kill at any point.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
