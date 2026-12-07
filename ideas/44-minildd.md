# 44. minildd

A reader for ELF files: headers, symbols, dependencies.

- **Language:** Rust
- **Group:** Systems
- **Compare with:** readelf and nm
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. File header.
3. Section and program headers.
4. Symbol tables.
5. Dynamic section and needed libraries.
6. Relocations, string dumps.
7. Bug round: no new features. Use it on real inputs, compare with readelf and nm, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Disassembly of a small instruction subset.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
