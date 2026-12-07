# 06. minimd

A native Markdown editor with live preview drawn by its own renderer.

- **Language:** Go
- **Group:** Desktop apps
- **Compare with:** Typora
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Go toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Editor pane and a parsed preview.
3. Headings, lists, emphasis, links.
4. Code blocks and tables.
5. Images and scroll sync.
6. Export to PDF.
7. Bug round: no new features. Use it on real inputs, compare with Typora, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Outline panel, themes, spell-check hooks.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
