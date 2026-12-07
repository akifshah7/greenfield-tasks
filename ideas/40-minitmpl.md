# 40. minitmpl

A text template engine.

- **Language:** Python
- **Group:** Languages and interpreters
- **Compare with:** Jinja
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Variables in text.
3. If and for blocks.
4. Filters.
5. Includes and inheritance.
6. Whitespace control, escaping.
7. Bug round: no new features. Use it on real inputs, compare with Jinja, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Compile templates to Python code, error locations.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
