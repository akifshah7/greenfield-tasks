# 29. minidns

A DNS server and resolver.

- **Language:** Rust
- **Group:** Servers and daemons
- **Compare with:** BIND and dig
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the Rust toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Parse and build DNS packets.
3. Answer from a zone file.
4. Recursive lookups against local test servers on the loopback address.
5. Caching with TTLs.
6. TCP fallback and big answers.
7. Bug round: no new features. Use it on real inputs, compare with BIND and dig, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Wildcards, CNAME chains, negative caching.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
