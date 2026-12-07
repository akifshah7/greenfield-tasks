# 43. minishell

A Unix shell.

- **Language:** C
- **Group:** Systems
- **Compare with:** bash
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the C toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Run commands with arguments.
3. Pipes and redirection.
4. Variables, quoting, expansion.
5. Job control and signals.
6. if, while, for, functions.
7. Bug round: no new features. Use it on real inputs, compare with bash, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. History, line editing, globbing.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
