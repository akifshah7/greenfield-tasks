# 11. minixargs

An xargs-style command runner with parallel jobs.

- **Language:** Go
- **Group:** Command line tools
- **Compare with:** xargs
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Run a command once per input line.
3. Batching and -n.
4. Null-separated input, quoting rules.
5. Parallel runs with -P.
6. Placeholders with -I, exit codes.
7. Bug round: no new features. Use it on real inputs, compare with xargs, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Output kept in order, prompts, dry run.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
