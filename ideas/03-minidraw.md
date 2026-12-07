# 03. minidraw

A native vector drawing app.

- **Language:** Rust
- **Group:** Desktop apps
- **Compare with:** Inkscape
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Canvas with rectangles, ellipses and lines.
3. Select, move, resize, rotate.
4. Paths with curves.
5. Fill, stroke, order, grouping.
6. Save and open SVG, undo and redo.
7. Bug round: no new features. Use it on real inputs, compare with Inkscape, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Text objects, align and distribute, export PNG.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
