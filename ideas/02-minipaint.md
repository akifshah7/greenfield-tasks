# 02. minipaint

A native pixel paint program.

- **Language:** C++
- **Group:** Desktop apps
- **Compare with:** MS Paint
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the C++ toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Canvas, pencil and colours.
3. Lines, rectangles, ellipses, fill.
4. Save and open PNG written by hand.
5. Selection, move, copy and paste.
6. Undo and redo, zoom.
7. Bug round: no new features. Use it on real inputs, compare with MS Paint, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Layers and a script mode that draws with no window.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
