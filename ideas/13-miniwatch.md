# 13. miniwatch

A tool that reruns a command when files change.

- **Language:** Rust
- **Group:** Command line tools
- **Compare with:** entr
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Poll a list of files and rerun.
3. Native file change events.
4. Debounce and restart of running jobs.
5. Globs and ignore rules.
6. Clear screen, exit code display, timing.
7. Bug round: no new features. Use it on real inputs, compare with entr, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Folders that appear later, several commands.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
