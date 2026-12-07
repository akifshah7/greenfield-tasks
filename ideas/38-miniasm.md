# 38. miniasm

An assembler and emulator for a small 16-bit machine.

- **Language:** Rust
- **Group:** Languages and interpreters
- **Compare with:** a teaching CPU
- **Rule:** written from scratch; no library that already does the main job.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Assemble simple instructions.
3. Labels and jumps.
4. The emulator: registers, memory, run.
5. Stack, calls, interrupts.
6. A step debugger in the terminal.
7. Bug round: no new features. Use it on real inputs, compare with a teaching CPU, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Macros, includes, memory-mapped screen.
10. Clean-up and 1.0: tidy code that has grown messy, complete --help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
