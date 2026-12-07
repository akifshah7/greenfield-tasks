# 32. minisched

A job scheduler daemon with a control client.

- **Language:** Rust
- **Group:** Servers and daemons
- **Compare with:** systemd timers
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Job definitions and next run times.
3. Run jobs and capture output.
4. Overlap rules and timeouts.
5. A control client: list, run now, disable.
6. Dependencies between jobs.
7. Bug round: no new features. Use it on real inputs, compare with systemd timers, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Missed runs after downtime, time zones.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
