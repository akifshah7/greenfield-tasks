# 10. minisort

sort, uniq, cut, join and paste in one binary.

- **Language:** C
- **Group:** Command line tools
- **Compare with:** coreutils
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. sort by line.
3. Keys, numeric and reverse sort.
4. uniq with counts.
5. cut and paste.
6. join on a field.
7. Bug round: no new features. Use it on real inputs, compare with coreutils, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Files bigger than memory, stable sort, locale-free order.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
