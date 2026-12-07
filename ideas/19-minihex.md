# 19. minihex

A terminal hex editor.

- **Language:** Rust
- **Group:** Terminal apps
- **Compare with:** hexedit
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. View a file in hex and ASCII.
3. Move, jump to offset.
4. Overwrite bytes, save.
5. Insert and delete bytes.
6. Search for bytes and text, undo.
7. Bug round: no new features. Use it on real inputs, compare with hexedit, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Very large files without loading them whole.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
