# 48. minichess

A chess engine that speaks UCI, with a terminal board.

- **Language:** Rust
- **Group:** Games and simulation
- **Compare with:** Stockfish at low depth
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Board and move generation.
3. Legal moves, check, mate, draws.
4. Search with alpha-beta.
5. Evaluation.
6. UCI protocol and time control.
7. Bug round: no new features. Use it on real inputs, compare with Stockfish at low depth, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Transposition table, perft tests.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
