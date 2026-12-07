# 14. miniterm

A native terminal emulator.

- **Language:** C
- **Group:** Desktop apps
- **Compare with:** xterm
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the C toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Window that runs a shell and shows output.
3. Cursor movement and colours.
4. Scrollback and selection.
5. Alternate screen, full-screen programs.
6. Resize, Unicode, wide characters.
7. Bug round: no new features. Use it on real inputs, compare with xterm, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Tabs, font settings, speed on heavy output.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
