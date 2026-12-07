# 15. minisynth

A native software synthesizer with a piano roll.

- **Language:** C++
- **Group:** Desktop apps
- **Compare with:** a simple tracker
- **Rule:** written from scratch; no library that already does the main job.
- **Offline:** the whole build happens with no internet. Install the C++ toolchain, the fixed set of libraries and the reference tool beforehand. Anything that talks over a network is tested on the loopback address only.

## Milestones

One chat per milestone, 8 to 10 prompts each.

1. Plan and architecture: no features yet. Agree what it does and does not do, the layout of the code, how it is tested. Write DESIGN.md, a FEATURES.md checklist and an empty skeleton with one passing test.
2. Sine wave to a WAV file.
3. Oscillators and envelopes.
4. A note sequencer.
5. Piano roll window.
6. Filters and effects.
7. Bug round: no new features. Use it on real inputs, compare with a simple tracker, fix what differs.
8. Speed: measure it on big inputs, find the slow parts, make them faster. Keep sample data small.
9. Several tracks, save and open songs, live playback.
10. Clean-up and 1.0: tidy code that has grown messy, complete the help and README, close or drop what is left on FEATURES.md, set the version to 1.0.0.
