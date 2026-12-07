# 12. minihexdump

A hexdump and reverse-hexdump tool.

- **Language:** C
- **Group:** Command line tools
- **Compare with:** xxd
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Hex and ASCII dump.
3. Offsets, lengths, column widths.
4. Reverse a dump back to bytes.
5. Binary and plain styles.
6. Patch bytes in place.
7. Bug round: no new features. Use it on real inputs, compare with xxd, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Colour, C include output, diff of two files.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
