# 09. minimake

A make-style build runner.

- **Language:** C
- **Group:** Command line tools
- **Compare with:** make
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Rules, targets and file times.
3. Variables and automatic variables.
4. Pattern rules and implicit rules.
5. Phony targets, includes, conditionals.
6. Parallel jobs with -j.
7. Bug round: no new features. Use it on real inputs, compare with make, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Functions, dry run, keep going.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
