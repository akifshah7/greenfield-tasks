# 33. minisync

A two-way folder sync daemon, tested between two instances on one machine.

- **Language:** Rust
- **Group:** Servers and daemons
- **Compare with:** Syncthing (tiny subset)
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Scan a folder into an index.
3. Send whole files to a peer.
4. Block-level deltas.
5. Two-way sync and conflicts.
6. Watching for changes.
7. Bug round: no new features. Use it on real inputs, compare with Syncthing (tiny subset), fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Resume after disconnect, ignore rules.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
