# 01. minigrep

A grep-style text search tool.

- **Language:** Rust
- **Group:** Command line tools
- **Compare with:** grep
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Core search: one file, -n, -i, exit codes.
3. Inputs and output modes: several files, stdin, -c, -v, -l.
4. Patterns: classes, anchors, alternation, groups, -F.
5. Searching folders: -r, skip binary and hidden files, include and exclude.
6. Context and colour: -A -B -C, -o, -m, --color.
7. Bug round: no new features. Use it on real inputs, compare with grep, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Ignore rules and extras: .gitignore, config file, -w, -x, -e.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
