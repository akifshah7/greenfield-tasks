# 01. minisheet

A native spreadsheet with its own formula engine.

- **Language:** Rust
- **Group:** Desktop apps
- **Compare with:** LibreOffice Calc
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Grid, formula bar and a script mode for checks.
3. Functions, ranges and Excel-style errors.
4. Save, open, CSV import and export.
5. Insert and delete rows and columns, copy and paste.
6. Undo and redo, selection, column resize.
7. Bug round: no new features. Use it on real inputs, compare with LibreOffice Calc, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Number formats, sorting, freeze panes.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
