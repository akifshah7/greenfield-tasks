# 11. minidiffview

A native side-by-side file and folder compare app.

- **Language:** Rust
- **Group:** Desktop apps
- **Compare with:** Meld
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Two files side by side with changes marked.
3. Its own diff engine.
4. Move changes left and right, save.
5. Folder compare.
6. Three-way merge.
7. Bug round: no new features. Use it on real inputs, compare with Meld, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Ignore rules, word-level changes, big files.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
