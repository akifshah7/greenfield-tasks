# 05. minicode

A native code editor with tabs.

- **Language:** Rust
- **Group:** Desktop apps
- **Compare with:** Notepad++
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Open, edit and save a file.
3. Tabs and a file tree.
4. Syntax colouring for three languages.
5. Find in file and in folder.
6. Undo history, multiple cursors.
7. Bug round: no new features. Use it on real inputs, compare with Notepad++, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Very large files, line endings and encodings.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
